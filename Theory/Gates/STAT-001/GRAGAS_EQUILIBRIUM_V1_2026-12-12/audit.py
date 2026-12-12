"""Trace the sign, projection and mass bias of an equilibrium redshift fixture."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize, minimize_scalar
from scipy.special import roots_legendre


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
G = 4.30091e-9  # Mpc (km/s)^2 per solar mass
C = 299792.458
R200, RS, RNU, M200 = 2.57, 1.54, 0.82, 2.57e15
LIMIT, ERROR = 3 * R200, 50.0
GM = G * M200 * ((R200 + RS) / R200)**2
BETA0, BETAINF = -0.33, 0.95
SEED = 20261212


def tracer(r):
    x = r / RNU
    return 1 / (x * (1 + x)**2)


def beta(r, scale):
    return BETA0 + (BETAINF - BETA0) * r / (r + scale / 2)


def integrating_factor(r, scale):
    return r**(2 * BETA0) * (r + scale / 2)**(2 * (BETAINF - BETA0))


def radial_variance(r, scale, nodes, weights):
    u = (nodes + 1) / 2
    s = r[..., None] / (1 - u)
    measure = weights * r[..., None] / (2 * (1 - u)**2)
    integrand = integrating_factor(s, scale) * tracer(s) / (s + scale)**2
    return np.sum(integrand * measure, axis=-1) / (tracer(r) * integrating_factor(r, scale))


def project(R, scale, nodes, weights):
    # z=R*sinh(t) removes the Abel endpoint and resolves the central cusp.
    depth = np.sqrt((LIMIT - R) * (LIMIT + R))
    tmax = np.arcsinh(depth / R)
    r = R[..., None] * np.cosh(tmax[..., None] * (nodes + 1) / 2)
    density = tracer(r)
    mass_density = 1 / (r * (r + scale)**3)
    probabilities = density * r * weights
    norm = probabilities.sum(axis=-1)
    radial = radial_variance(r, scale, nodes, weights)
    disp = radial * (1 - beta(r, scale) * (R[..., None] / r)**2)
    shift = 1 / (r + scale)
    mean = (probabilities * shift).sum(axis=-1) / norm
    redshift_scatter = (probabilities * (shift - mean[..., None])**2).sum(axis=-1) / norm
    mass_mean = (mass_density * r * weights * shift).sum(axis=-1) / (mass_density * r * weights).sum(axis=-1)
    return (probabilities * disp).sum(axis=-1) / norm, mean, redshift_scatter, mass_mean


def analytic_checks():
    nodes, weights = roots_legendre(96)
    r = np.array([0.05, 0.3, 1.1, 4.0])
    fast = radial_variance(r, RS, nodes, weights)
    slow = [quad(lambda x: integrating_factor(x, RS) * tracer(x) / (x + RS)**2,
                 value, np.inf, epsabs=1e-12)[0] /
            (tracer(value) * integrating_factor(value, RS)) for value in r]
    jeans_error = float(np.max(np.abs(fast / slow - 1)))
    ref = project(r, RS, *roots_legendre(160))
    projected = project(r, RS, nodes, weights)
    projection_error = float(np.max(np.abs(np.array(projected) / ref - 1)))
    def mean_by_depth(R):
        depth = np.sqrt(LIMIT**2 - R**2)
        kernel = lambda z: tracer(np.hypot(z, R))
        return quad(lambda z: kernel(z) / (np.hypot(z, R) + RS), 0, depth, epsabs=1e-11)[0] / quad(kernel, 0, depth, epsabs=1e-11)[0]

    projection_error = max(projection_error, float(np.max(abs(projected[1] / [mean_by_depth(R) for R in r] - 1))))
    assert jeans_error < 2e-7 and projection_error < 2e-5
    redshift = GM / C**2 / (r + RS)
    observed = (1 + 0.3) * (1 + redshift) * (1 + np.array([160., -85., 20., 300.]) / C)
    bcg = (1 + 0.3) * (1 + GM / C**2 / RS)
    assert np.all(C * ((1 + 0.3) * (1 + redshift) / bcg - 1) < 0)
    # Fit offsets can absorb a reference change, but the exact denominator
    # also rescales the centered velocities.
    member_velocity = C * (observed / observed.mean() - 1)
    bcg_velocity = C * (observed / bcg - 1)
    assert np.allclose(member_velocity, (bcg_velocity - bcg_velocity.mean()) * bcg / observed.mean(), atol=1e-9)
    return {"max_relative_jeans_difference": jeans_error, "max_relative_projection_difference": projection_error}


def draw_catalogues(rng, n):
    rgrid = np.linspace(0, LIMIT, 12001)
    x = rgrid / RNU
    cdf = np.log1p(x) - x / (1 + x)
    radius = np.interp(rng.uniform(size=(100, n)) * cdf[-1], cdf, rgrid)
    projected = radius * np.sqrt(1 - rng.uniform(-1, 1, size=radius.shape)**2)
    vgrid = np.geomspace(1e-6, LIMIT, 12001)
    vtable = radial_variance(vgrid, RS, *roots_legendre(64))
    radial = np.interp(radius, vgrid, vtable)
    sigma = np.sqrt(GM * radial * (1 - beta(radius, RS) * (projected / radius)**2))
    true_v = sigma * rng.normal(size=sigma.shape)
    measurement = ERROR * rng.normal(size=sigma.shape)
    unshifted = true_v + measurement
    shifted = true_v + GM / C / (radius + RS) * (1 + true_v / C) + measurement
    return projected, shifted, unshifted


def amplitude(radius, scale):
    return G * M200 * (radius / R200)**3 * ((radius + scale) / radius)**2


def tables():
    r = np.geomspace(1e-5, LIMIT * (1 - 1e-12), 480)
    scales = np.linspace(0.7, 2.6, 101)
    nodes, weights = roots_legendre(64)
    values = np.array([project(r, scale, nodes, weights) for scale in scales])
    return r, scales, values


def fit_one(projected, measured, grid, use_shift):
    rgrid, sgrid, values = grid
    at_r = np.array([[np.interp(projected, rgrid, row) for row in scale[:2]] for scale in values])
    def cost(parameters):
        radius, scale = parameters
        i = np.clip(np.searchsorted(sgrid, scale) - 1, 0, len(sgrid)-2)
        frac = (scale - sgrid[i]) / (sgrid[i+1] - sgrid[i])
        dispersion, shift = (1-frac)*at_r[i] + frac*at_r[i+1]
        amp = amplitude(radius, scale)
        var = ERROR**2 + amp * dispersion
        residual = measured - (amp / C * shift if use_shift else 0)
        offset = np.sum(residual / var) / np.sum(1 / var)
        return 0.5 * np.sum(np.log(2 * np.pi * var) + (residual - offset)**2 / var)

    bounds = ((1.9, 3.2), (0.75, 2.55))
    fit = minimize(cost, [R200, RS], method="Powell", bounds=bounds,
                   options={"ftol": 1e-13, "xtol": 1e-7})
    assert fit.success, fit.message
    on_bound = any(min(abs(value-low), abs(value-high)) < 1e-5
                   for value, (low, high) in zip(fit.x, bounds))
    return np.append(fit.x, [fit.fun, on_bound])


def population_controls(projected):
    quantiles = np.quantile(projected, np.linspace(0.0005, 0.9995, 1000))
    variance, tracer_shift, scatter, mass_shift = project(quantiles, RS, *roots_legendre(128))
    observation_variance = ERROR**2 + GM * variance + (GM / C)**2 * scatter
    true_mean = GM / C * tracer_shift
    result = {}
    for name, kernel in (("tracer_sign", tracer_shift), ("no_grs", np.zeros_like(tracer_shift)),
                         ("mass_correct_sign", mass_shift), ("printed_eq2_variant", -mass_shift)):
        def expected_cost(radius):
            amp = amplitude(radius, RS)
            var = ERROR**2 + amp * variance
            residual = true_mean - amp / C * kernel
            offset = np.sum(residual / var) / np.sum(1 / var)
            return 0.5 * np.mean(np.log(2 * np.pi * var) + (observation_variance + (residual - offset)**2) / var)
        fit = minimize_scalar(expected_cost, bounds=(2.4, 2.8), method="bounded",
                              options={"xatol": 1e-10})
        assert fit.success
        result[name] = {"mass_bias_fraction": (fit.x / R200)**3 - 1,
                        "expected_negative_loglike_per_galaxy": fit.fun}
    result["tracer_mean_profile_km_s_min_max"] = [float(true_mean.min()), float(true_mean.max())]
    result["tracer_mass_kernel_max_difference_km_s"] = float(np.max(abs(GM / C * (tracer_shift - mass_shift))))
    return result


def summarize(values):
    return {"mean": float(np.mean(values)), "mc_se": float(np.std(values, ddof=1) / np.sqrt(len(values)))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    for name, digest in json.loads((PACKAGE / "inputs.json").read_text()).items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    rng = np.random.default_rng(SEED)
    checks = analytic_checks()
    grid = tables()
    runs = {}
    for n in (1000, 5000):
        positions, on, off = draw_catalogues(rng, n)
        fits = {name: np.array([fit_one(r, v, grid, include) for r, v in zip(positions, data, strict=True)])
                for name, data, include in (("on_matched", on, True), ("on_omitted", on, False),
                                            ("off_matched", off, False))}
        mass = {name: (values[:, 0] / R200)**3 for name, values in fits.items()}
        runs[n] = {
            "mean_mass_bias_fraction": {name: summarize(values-1) for name, values in mass.items()},
            "mean_paired_omission_mass_fraction": summarize(mass["on_omitted"]-mass["on_matched"]),
            "mean_paired_injection_mass_fraction": summarize(mass["on_omitted"]-mass["off_matched"]),
            "mean_paired_delta_loglike_with_grs": summarize(fits["on_omitted"][:, 2]-fits["on_matched"][:, 2]),
            "mean_fitted_scale_mpc": {name: summarize(values[:, 1]) for name, values in fits.items()},
            "fits_at_bounds": {name: int(values[:, 3].sum()) for name, values in fits.items()},
        }
    population = population_controls(positions)
    assert abs(runs[5000]["mean_mass_bias_fraction"]["off_matched"]["mean"]) < 0.03
    assert population["no_grs"]["mass_bias_fraction"] > 0
    assert population["tracer_sign"]["expected_negative_loglike_per_galaxy"] < population["printed_eq2_variant"]["expected_negative_loglike_per_galaxy"]
    result = {"validation": "PASS_BOUNDED_EQUILIBRIUM_CONTROL", "controls": checks,
              "population_fixed_shape": population, "mocks_free_mass_and_scale": runs,
              "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "receipt.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
