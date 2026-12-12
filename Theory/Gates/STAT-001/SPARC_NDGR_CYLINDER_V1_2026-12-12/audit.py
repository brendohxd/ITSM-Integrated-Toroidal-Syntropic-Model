"""Reproduce one published cylindrical ND-GR likelihood and audit the solver."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import iv, kv, logsumexp
from scipy.stats import qmc


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
CAMB = "Data/SPARC_data/CamB_rotmod.dat"
SEEDS = (12, 41, 83, 173)
POWERS = (16, 18, 20)


def radial_response(radius, length, baryon):
    """Return the particular solution and both homogeneous basis functions."""
    x = 2 * np.sqrt(radius / length)
    slope = np.diff(baryon) / np.diff(radius)
    intercept = baryon[..., :-1] - slope * radius[:-1]
    quadratic = slope * length / 4
    growing = x * iv(1, x)
    falling = x * kv(1, x)
    # The substitution s = length*x²/4 absorbs the Green integral's 1/2.
    integral_i = intercept * np.diff(iv(0, x)) + quadratic * np.diff(x**2 * iv(2, x))
    integral_k = -intercept * np.diff(kv(0, x)) - quadratic * np.diff(x**2 * kv(2, x))
    response = growing[..., 1:] * np.cumsum(integral_k, axis=-1) - falling[..., 1:] * np.cumsum(integral_i, axis=-1)
    return np.concatenate((np.zeros_like(x[..., :1]), response), axis=-1), growing, falling


def validate_solver(radius, gas, disc):
    quadrature_error = 0.0
    ode_error = 0.0
    for length_factor, mass_to_light, amplitude, ratio in (
        (1, 0.1, 33, -0.9), (4, 1.3, 2, 0), (10, 9, 16, -0.3),
    ):
        length = length_factor * radius[-1]
        baryon = gas + mass_to_light * disc
        particular, growing, falling = radial_response(radius, length, baryon)
        quadrature = [0.0]
        for index in range(1, len(radius)):
            def integrand(s):
                x = 2 * np.sqrt(s / length)
                kernel = growing[index] * kv(1, x) - falling[index] * iv(1, x)
                return kernel * x * np.interp(s, radius, baryon) / (2 * s)

            quadrature.append(quad(integrand, radius[0], radius[index], points=radius[1:index], epsabs=1e-10)[0])
        quadrature_error = max(quadrature_error, float(np.max(np.abs(particular - quadrature))))
        # Integrate each smooth radial interval separately.
        initial_x = 2 * np.sqrt(radius[0] / length)
        state = [amplitude * (growing[0] + ratio * falling[0]),
                 2 * amplitude / length * (iv(0, initial_x) - ratio * kv(0, initial_x))]
        numerical = [state[0]]
        for left, right in zip(radius[:-1], radius[1:]):
            def derivative(r, u):
                return (u[1], (np.interp(r, radius, baryon) + u[0]) / (length * r))

            solution = solve_ivp(derivative, (left, right), state, method="DOP853", rtol=2e-12, atol=1e-12)
            assert solution.success
            state = solution.y[:, -1]
            numerical.append(state[0])
        actual = particular + amplitude * (growing + ratio * falling)
        ode_error = max(ode_error, float(np.max(np.abs(actual - numerical))))
    assert quadrature_error < 1e-8 and ode_error < 1e-7
    return quadrature_error, ode_error


def likelihood_batch(unit, radius, observed, error, gas, disc):
    mass_to_light, log_amplitude, log_length, ratio = unit.T
    baryon = gas + (10 * mass_to_light[:, None]) * disc
    length = radius[-1] * 10**log_length[:, None]
    amplitude = observed[-1]**2 * 10**(6 * log_amplitude[:, None] - 3)
    particular, growing, falling = radial_response(radius, length, baryon)
    speed_squared = baryon + particular + amplitude * (growing + (ratio[:, None] - 1) * falling)
    valid = np.all(speed_squared >= 0, axis=1)
    chi2 = np.sum(((np.sqrt(np.maximum(speed_squared, 0)) - observed) / error)**2, axis=1)
    log_norm = -np.sum(np.log(error * np.sqrt(2 * np.pi)))
    return np.where(valid, log_norm - chi2 / 2, -np.inf), chi2, valid


def summarize(log_likelihood, chi2, valid, points):
    total = logsumexp(log_likelihood)
    weights = np.exp(log_likelihood - total)
    return {"log_evidence": float(total - np.log(len(weights))),
            "chi2_per_point": float(weights @ chi2 / points),
            "weighted_ess": float(1 / (weights @ weights)),
            "in_support": float(np.mean(valid))}


def verify_inputs():
    pins = json.loads((PACKAGE / "inputs.json").read_text(encoding="utf-8"))
    for name, digest in pins.items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    verify_inputs()
    radius, observed, error, gas_raw, disc_raw, bulge = np.loadtxt(ROOT / CAMB, usecols=range(6)).T
    assert radius[0] > 0 and np.all(np.diff(radius) > 0) and np.all(error > 0) and not np.any(bulge)
    gas = gas_raw * np.abs(gas_raw)
    disc = disc_raw * np.abs(disc_raw)
    quadrature_error, ode_error = validate_solver(radius, gas, disc)
    runs = {power: [] for power in POWERS}
    for seed in SEEDS:
        unit = qmc.Sobol(d=4, scramble=True, seed=seed).random_base2(max(POWERS))
        outputs = [likelihood_batch(batch, radius, observed, error, gas, disc)
                   for batch in np.array_split(unit, 64)]
        loglike, chi2, valid = [np.concatenate(col) for col in zip(*outputs)]
        for power in POWERS:
            stop = 2**power
            runs[power].append(summarize(loglike[:stop], chi2[:stop], valid[:stop], len(radius)))
    keys = ("log_evidence", "chi2_per_point")
    reference = dict(zip(keys, (-26.9, 1.08)))
    finest = runs[POWERS[-1]]
    previous = runs[POWERS[-2]]
    def pooled(run):
        values = np.array([row["log_evidence"] for row in run])
        log_sum = logsumexp(values)
        return {"log_evidence": float(log_sum - np.log(len(run))),
                "chi2_per_point": float(np.exp(values - log_sum) @ [row["chi2_per_point"] for row in run])}
    estimate = pooled(finest)
    previous_estimate = pooled(previous)
    spread = {key: float(np.ptp([row[key] for row in finest])) for key in keys}
    change = {key: abs(estimate[key] - previous_estimate[key]) for key in keys}
    diff = {key: estimate[key] - reference[key] for key in keys}
    converged = all(max(spread[key], change[key]) < tol for key, tol in zip(keys, (0.15, 0.05)))
    matched = converged and all(abs(diff[key]) < tol for key, tol in zip(keys, (0.25, 0.10)))
    result = {"validation": "PASS_SOLVER",
              "integration_converged": converged, "published_sentinel_matched": matched,
              "max_adaptive_quadrature_error_km2_s2": quadrature_error,
              "max_ivp_error_km2_s2": ode_error, "replicates": runs, "estimate": estimate,
              "replicate_spread": spread, "last_level_change": change,
              "published_reference": reference, "difference": diff, "physics_pass": False,
              "gate_effect": "NONE", "Rule9_cleared": False}
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "receipt.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
