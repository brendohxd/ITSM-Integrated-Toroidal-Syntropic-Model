"""Matched GRAGAS-style cluster mocks with free structural nuisance parameters."""

import argparse
import hashlib
import importlib.util
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import cumulative_simpson, quad
from scipy.optimize import minimize
from scipy.special import roots_legendre


ROOT = Path(__file__).resolve().parents[4]
PARENT = "Theory/Gates/STAT-001/GRAGAS_EQUILIBRIUM_V1_2026-12-12"
PINS = {
    f"{PARENT}/audit.py": "4c55871889b10679b1f9a43ce964d44053ca09113e1340e5c9d3612e5fb6c59a",
    f"{PARENT}/results/receipt.json": "4857ba9fc6cd71cac67392e81f7d5672418fbeac103ba08c5440b23b414f777f",
}
G = 4.30091e-9
C = 299792.458
M200 = 2.57e15
TRUTH = np.array([2.57, 1.54, 0.82, -0.33, 0.95])
LIMIT = 3 * TRUTH[0]
Z = 0.348
SEED = 20261218
BROAD = [(0.6, 3), (0.6, 2.1), (0.7, 0.9), (-0.35, 0.35), (0.6, 1)]
TIGHT = [(0.6, 3), (0.6, 2.1), (0.75, 0.85), (-0.35, -0.25), (0.92, 0.97)]
COARSE_GRID = (768, 32, 4097)
FINE_GRID = (1536, 56, 8193)


def tracer(radius, scale):
    x = radius / scale
    return 1 / (x * (1 + x)**2)


def anisotropy(radius, scale, inner, outer):
    return inner + (outer - inner) * radius / (radius + scale / 2)


def jeans_factor(radius, scale, inner, outer):
    return radius**(2 * inner) * (radius + scale / 2)**(2 * (outer - inner))


def amplitude(radius, scale):
    return G * M200 * (radius / TRUTH[0])**3 * ((radius + scale) / radius)**2


class Projector:
    def __init__(self, count, order, radial_points):
        self.projected = LIMIT / (1 + np.exp(-np.linspace(-16, 16, count)))
        nodes, weights = roots_legendre(order)
        radius = self.projected[:, None]
        depth = np.sqrt((LIMIT - radius) * (LIMIT + radius))
        self.radius = radius * np.cosh(np.arcsinh(depth / radius) * (nodes + 1) / 2)
        self.ratio_squared = (radius / self.radius)**2
        self.weights = self.radius * weights
        self.radial_grid = np.geomspace(1e-7, 1e6, radial_points)

    def table(self, theta, physical_variance=False):
        virial, scale, tracer_scale, inner, outer = theta
        grid = self.radial_grid
        denominator = tracer(grid, tracer_scale) * jeans_factor(grid, scale, inner, outer)
        kernel = denominator / (grid + scale)**2
        # Integrate from large radius inward to avoid subtracting two cumulative totals.
        reversed_grid = -grid[::-1]
        integral = cumulative_simpson(kernel[::-1], x=reversed_grid, initial=0)[::-1]
        local_variance = np.interp(self.radius, grid, integral / denominator)
        local_variance *= (1 - anisotropy(self.radius, scale, inner, outer) * self.ratio_squared)
        grav = amplitude(virial, scale) / (C * (self.radius + scale))
        local_variance *= amplitude(virial, scale)
        probability = self.weights * tracer(self.radius, tracer_scale)
        probability /= probability.sum(axis=1, keepdims=True)
        mean = (probability * grav).sum(axis=1)
        variance = (probability * local_variance).sum(axis=1)
        if physical_variance:
            variance = (probability * (local_variance * (1 + grav / C)**2
                                       + (grav - mean[:, None])**2)).sum(axis=1)
        return mean, variance

    def at(self, theta, projected, physical_variance=False):
        mean, var = self.table(theta, physical_variance)
        return np.interp(projected, self.projected, mean), np.interp(projected, self.projected, var)


def checks(parent, coarse, fine):
    radii = np.array([0.015, 0.1, 0.5, 1.6, 4.8, 7.4])
    prior_var, prior_mean, _, _ = parent.project(radii, TRUTH[1], *roots_legendre(128))
    gm = amplitude(*TRUTH[:2])
    reference = np.array([prior_mean * gm / C, prior_var * gm])
    inherited = float(np.max(abs(np.array(coarse.at(TRUTH, radii)) / reference - 1)))
    test = np.array([2.22, 1.05, 0.75, -0.24, 0.82])
    virial, scale, tracer_scale, inner, outer = test
    amp = amplitude(virial, scale)

    def exact_radius(r):
        factor = lambda s: tracer(s, tracer_scale) * jeans_factor(s, scale, inner, outer)
        integral = quad(lambda s: factor(s) / (s + scale)**2, r, np.inf, epsabs=1e-12)[0]
        return amp * integral / factor(r)

    exact = []
    for projected in radii:
        depth = np.sqrt(LIMIT**2 - projected**2)
        density = lambda z: tracer(np.hypot(z, projected), tracer_scale)
        denom = quad(density, 0, depth, epsabs=1e-10)[0]
        mean = quad(lambda z: density(z) * amp / (C * (np.hypot(z, projected) + scale)),
                    0, depth, epsabs=1e-10)[0] / denom
        def variance_kernel(z):
            radius = np.hypot(z, projected)
            angular = 1 - anisotropy(radius, scale, inner, outer) * (projected / radius)**2
            return density(z) * exact_radius(radius) * angular
        exact.append([mean, quad(variance_kernel, 0, depth, epsabs=1e-6)[0] / denom])
    independent = float(np.max(abs(np.array(coarse.at(test, radii)) / np.array(exact).T - 1)))
    refinement = float(np.max(abs(np.array(coarse.at(test, radii)) / fine.at(test, radii) - 1)))
    assert max(inherited, independent, refinement) < 2e-4, (inherited, independent, refinement)
    return {"inherited_max_relative": inherited, "independent_max_relative": independent,
            "refinement_max_relative": refinement}


def angular_aperture():
    distance = C / 70 * quad(lambda z: 1 / np.sqrt(0.3 * (1 + z)**3 + 0.7), 0, Z)[0] / (1 + Z)
    return distance * np.deg2rad(0.5 / 60)


def sample(rng, count, aperture, parent):
    radius_grid = np.linspace(0, LIMIT, 12001)
    x = radius_grid / TRUTH[2]
    cdf = np.log1p(x) - x / (1 + x)
    radius = np.interp(rng.random(count) * cdf[-1], cdf, radius_grid)
    projected = radius * np.sqrt(1 - rng.uniform(-1, 1, count)**2)
    phi = rng.uniform(0, 2 * np.pi, count)
    error = np.where((abs(projected * np.cos(phi)) <= aperture) &
                     (abs(projected * np.sin(phi)) <= aperture), 15., 100.)
    grid = np.geomspace(1e-7, LIMIT, 12001)
    gm = amplitude(*TRUTH[:2])
    velocity_variance = gm * parent.radial_variance(grid, TRUTH[1], *roots_legendre(64))
    local = np.interp(radius, grid, velocity_variance)
    local *= 1 - parent.beta(radius, TRUTH[1]) * (projected / radius)**2
    velocity = np.sqrt(local) * rng.normal(size=count)
    noise = error * rng.normal(size=count)
    shifted = (1 + velocity / C) * (1 + gm / (C**2 * (radius + TRUTH[1])))
    shifted = C * (shifted / shifted.mean() - 1) + noise
    unshifted = 1 + velocity / C
    unshifted = C * (unshifted / unshifted.mean() - 1) + noise
    variance = np.zeros(count)
    weights = np.full(count, 1 / count)
    return (projected, shifted, variance, error, weights), (projected, unshifted, variance, error, weights)


def population(projector, aperture):
    nodes, weights = roots_legendre(96)
    radius = (nodes + 1) * LIMIT / 2
    radial_weights = weights * radius**2 * tracer(radius, TRUTH[2])
    projected = (radius[:, None] * np.sqrt(1 - nodes**2)).flatten()
    member_weights = (radial_weights[:, None] * weights).flatten()
    member_weights /= member_weights.sum()
    square_fraction = np.clip(4 / np.pi * np.arcsin(np.minimum(1, aperture / projected)) - 1, 0, 1)
    samples = np.tile(projected, 2)
    errors = np.repeat([15., 100.], len(projected))
    weights = np.concatenate([member_weights * square_fraction, member_weights * (1 - square_fraction)])
    mean, shifted_variance = projector.at(TRUTH, samples, physical_variance=True)
    _, unshifted_variance = projector.at(TRUTH, samples)
    zero_point = mean @ weights
    scale = 1 + zero_point / C
    return ((samples, (mean - zero_point) / scale, shifted_variance / scale**2, errors, weights),
            (samples, np.zeros_like(mean), unshifted_variance, errors, weights))


def objective(projector, theta, data, grs):
    projected, measured_mean, measured_variance, error, weights = data
    mean, var = projector.at(theta, projected)
    var += error**2
    offset = 0.0
    if grs:
        virial, scale = theta[:2]
        precision = weights / var
        gm = amplitude(virial, scale)
        offset = np.clip(precision @ (measured_mean - mean) / precision.sum(),
                         -gm / (C * scale), -gm / (C * (scale + 5)))
    else:
        mean = np.zeros_like(mean)
    neg_log_likelihood = weights @ (np.log(2 * np.pi * var)
                                   + ((measured_mean - mean - offset)**2 + measured_variance) / var) / 2
    return neg_log_likelihood, offset


def fit(projector, data, grs, bounds):
    lower, upper = np.array(bounds).T
    width = upper - lower
    def error(unit):
        return objective(projector, lower + unit * width, data, grs)[0]

    starts = [(TRUTH - lower) / width, np.full(len(bounds), 0.5)]
    fits = [minimize(error, start, method="L-BFGS-B", jac="2-point",
                     bounds=[(0., 1.)] * len(bounds),
                     options={"ftol": 1e-11, "gtol": 2e-7, "maxiter": 250}) for start in starts]
    best = min(fits, key=lambda run: run.fun)
    theta = lower + best.x * width
    target, offset = objective(projector, theta, data, grs)
    assert target <= error(starts[0]) + 1e-10
    return {"parameters": theta.tolist(), "offset_km_s": float(offset),
            "negative_mean_log_likelihood": float(target),
            "optimizer_success": bool(best.success), "optimizer_message": str(best.message),
            "distance_to_bound": float(np.min(np.minimum(best.x, 1 - best.x))),
            "restart_likelihood_gap_per_member": float(abs(fits[0].fun - fits[1].fun))}


def suite(projector, shifted, unshifted):
    return {
        "grs_broad_on": fit(projector, shifted, True, BROAD),
        "null_broad_on": fit(projector, shifted, False, BROAD),
        "null_tight_on": fit(projector, shifted, False, TIGHT),
        "null_broad_off": fit(projector, unshifted, False, BROAD),
        "null_tight_off": fit(projector, unshifted, False, TIGHT),
        "grs_broad_off": fit(projector, unshifted, True, BROAD),
        "null_at_truth_on": float(objective(projector, TRUTH, shifted, False)[0]),
        "null_at_truth_off": float(objective(projector, TRUTH, unshifted, False)[0]),
    }


def contrasts(row, count):
    mass = {k: (row[k]["parameters"][0] / TRUTH[0])**3 for k in row if isinstance(row[k], dict)}
    ll = {k: -count * row[k]["negative_mean_log_likelihood"] for k in mass}
    return {
        "matched_broad_omission_mass_percent": 100 * (mass["null_broad_on"] / mass["grs_broad_on"] - 1),
        "tight_vs_inclusive_mass_percent": 100 * (mass["null_tight_on"] / mass["grs_broad_on"] - 1),
        "paired_tight_injection_mass_percent": 100 * (mass["null_tight_on"] / mass["null_tight_off"] - 1),
        "paired_broad_injection_mass_percent": 100 * (mass["null_broad_on"] / mass["null_broad_off"] - 1),
        "tight_null_shift_from_truth_percent": 100 * (mass["null_tight_on"] - 1),
        "fit_on_gain_over_truth": ll["grs_broad_on"] + count * row["null_at_truth_on"],
        "fit_on_gain_over_fit": ll["grs_broad_on"] - ll["null_broad_on"],
        "fit_off_gain_over_truth": ll["grs_broad_off"] + count * row["null_at_truth_off"],
        "fit_off_gain_over_fit": ll["grs_broad_off"] - ll["null_broad_off"],
    }


def aggregate(rows):
    return {key: {"mean": float(np.mean(values)), "sem": float(np.std(values, ddof=1) / np.sqrt(len(rows))),
                  "positive": int(np.count_nonzero(np.array(values) > 0))}
            for key in rows[0] for values in [[row[key] for row in rows]]}


def mock_task(job):
    data, refine = job
    row = suite(Projector(*COARSE_GRID), *data)
    refined = suite(Projector(*FINE_GRID), *data) if refine else None
    return row, refined


def population_task():
    fine = Projector(*FINE_GRID)
    return suite(fine, *population(fine, angular_aperture()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()
    for name, digest in PINS.items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    spec = importlib.util.spec_from_file_location("gragas_parent", ROOT / PARENT / "audit.py")
    parent = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(parent)
    rng = np.random.default_rng(SEED)
    coarse, fine = Projector(*COARSE_GRID), Projector(*FINE_GRID)
    check = checks(parent, coarse, fine)
    aperture = angular_aperture()
    print(f"Projection checks: {check}", flush=True)
    batches = {}
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        expected_job = pool.submit(population_task)
        for count in (1000, 5000):
            results, statistics = [], []
            jobs = [(sample(rng, count, aperture, parent), mock == 0) for mock in range(24)]
            for index, (row, refined_row) in enumerate(pool.map(mock_task, jobs)):
                results.append(row)
                statistics.append(contrasts(row, count))
                if refined_row is not None:
                    refined = contrasts(refined_row, count)
                if (index + 1) % 8 == 0:
                    print(f"{count} members: {index + 1}/24 paired catalogues fitted", flush=True)
            batches[count] = {"summary": aggregate(statistics), "mock_results": results,
                              "first_mock_refined_contrast_change": {k: refined[k] - statistics[0][k] for k in refined}}
        expected = expected_job.result()
    receipt = {"source_pins": PINS, "software": {"numpy": np.__version__, "scipy": scipy.__version__},
               "seed": SEED, "aperture_half_width_Mpc": aperture,
               "checks": check, "population": expected, "population_contrasts": contrasts(expected, 5000),
               "batches": batches, "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
