"""Cross-check the published cylindrical and isolated MOND sentinel fits."""

import argparse
import csv
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import logsumexp, roots_legendre
from scipy.stats import qmc


ROOT = Path(__file__).resolve().parents[4]
PRIOR_PACKAGE = "Theory/Gates/STAT-001/SPARC_NDGR_CYLINDER_V1_2026-12-12"
LEDGER = "Theory/Gates/STAT-001/SPARC_NDGR_COHORT_V1_2026-12-12/results/coverage.csv"
PINS = {
    "Data/SPARC_data/CamB_rotmod.dat": "06afe3e156162cfa4ac1b04d1108f56c90f8702f9a915f8d3054e3df3bead8ca",
    "Data/SPARC_data/F583-1_rotmod.dat": "c29c53664306ab21285a967b4ea23e7b7574d9b4dfbe5decfd40364426819bd6",
    f"{PRIOR_PACKAGE}/audit.py": "b82a1c014e1acf573f4af05003ad0a9f42ad85bf497a6ee834342c04fc9b263c",
    f"{PRIOR_PACKAGE}/results/importance_receipt.json": "11ab1d6a7f823bb358f6a68acd4b33b0a411ff9db0a960e221cf089954730b15",
    LEDGER: "42efd75677d043d064db6663e8176bb9e527d4874b0c3359281889e475cd2bb0",
}
CASES = {"CamB": (9, 1.08, 36.12), "F583-1": (25, 0.57, 2.60)}
ARMS = ("signed_reject", "unsigned_reject", "signed_floor")
POWERS = (14, 16, 18)
SEEDS = (1723, 1931, 2903, 3181)
BOX_MASS = 0.875


def terms(prior, unit, radius, observed, error, gas, disc):
    mass_to_light, log_amplitude, log_length, ratio = unit.T[:, :, None]
    signed = gas + 10 * mass_to_light * disc
    length = radius[-1] * 10**log_length
    amplitude = observed[-1]**2 * 10**(6 * log_amplitude - 3)
    particular, growing, falling = prior.radial_response(radius, length, signed)
    signed_sq = signed + particular + amplitude * (growing + (ratio - 1) * falling)
    if np.any(gas < 0):
        offset = np.abs(gas) - gas
        offset_response, _, _ = prior.radial_response(radius, length, offset)
        unsigned_sq = signed_sq + offset + offset_response
    else:
        unsigned_sq = signed_sq
    constant = -np.sum(np.log(error * np.sqrt(2 * np.pi)))
    values = []
    for speed_squared, reject in ((signed_sq, True), (unsigned_sq, True), (signed_sq, False)):
        valid = np.all(speed_squared >= 0, axis=1)
        chi = np.sum(((np.sqrt(np.maximum(speed_squared, 0)) - observed) / error)**2, axis=1)
        likelihood = constant - chi / 2
        if reject:
            likelihood = np.where(valid, likelihood, -np.inf)
        values.append((likelihood, chi, valid))
    return values


def evaluate(prior, unit, data):
    batches = [terms(prior, chunk, *data) for chunk in np.array_split(unit, 32)]
    return [tuple(np.concatenate(field) for field in zip(*arm)) for arm in zip(*batches)]


def pilot_rectangle(unit, results):
    lower, upper = [], []
    for likelihood, _, _ in results:
        weights = np.exp(likelihood - logsumexp(likelihood))
        quantiles = []
        for axis in unit.T:
            ordered = np.argsort(axis)
            quantiles.append(np.interp([0.001, 0.999], np.cumsum(weights[ordered]), axis[ordered]))
        low, high = np.array(quantiles).T
        lower.append(low)
        upper.append(high)
    return np.maximum(0, np.min(lower, axis=0) - 0.02), np.minimum(1, np.max(upper, axis=0) + 0.02)


def posterior_row(log_likelihood, chi, valid, proposal, points):
    integrand = log_likelihood - np.log(proposal)
    normalizer = logsumexp(integrand)
    weights = np.exp(integrand - normalizer)
    return [float(normalizer - np.log(len(weights))), float(weights @ chi / points),
            float(1 / (weights @ weights)), float(weights @ ~valid)]


def pool(rows):
    rows = np.array(rows)
    evidence = logsumexp(rows[:, 0])
    weights = np.exp(rows[:, 0] - evidence)
    return np.array([evidence - np.log(len(rows)), *(weights @ rows[:, 1:])])


def cylindrical(prior, data):
    points = len(data[0])
    pilot = qmc.Sobol(4, scramble=True, seed=1109).random_base2(15)
    pilot_rows = evaluate(prior, pilot, data)
    direct = prior.likelihood_batch(pilot[:256], *data)
    for inherited, current in zip(direct, pilot_rows[0]):
        np.testing.assert_allclose(inherited, current[:256], rtol=1e-12, atol=1e-12)
    lower, upper = pilot_rectangle(pilot, pilot_rows)
    width = upper - lower
    assert np.all(width > 0)
    summaries = {arm: {power: [] for power in POWERS} for arm in ARMS}
    mass_checks = []
    for seed in SEEDS:
        samples = qmc.Sobol(5, scramble=True, seed=seed).random_base2(max(POWERS))
        unit = samples[:, 1:].copy()
        selected = samples[:, 0] < BOX_MASS
        unit[selected] = lower + unit[selected] * width
        inside = np.all((unit >= lower) & (unit <= upper), axis=1)
        proposal = (1 - BOX_MASS) + inside * BOX_MASS / np.prod(width)
        mass_checks.append(float(np.mean(1 / proposal)))
        for name, (likelihood, chi, valid) in zip(ARMS, evaluate(prior, unit, data)):
            for power in POWERS:
                end = 2**power
                summaries[name][power].append(posterior_row(
                    likelihood[:end], chi[:end], valid[:end], proposal[:end], points
                ))
    assert np.max(np.abs(np.array(mass_checks) - 1)) < 0.01
    results = {}
    for name, estimates in summaries.items():
        fine = pool(estimates[POWERS[-1]])
        change = abs(fine - pool(estimates[POWERS[-2]]))[:2]
        spread = np.ptp(estimates[POWERS[-1]], axis=0)[:2]
        results[name] = {
            "log_evidence": fine[0], "chi2_per_point": fine[1],
            "posterior_invalid_mass": fine[3], "replicate_spread": spread.tolist(),
            "last_level_change": change.tolist(),
            "converged": bool(np.all(np.maximum(change, spread) < [0.15, 0.05])),
            "replicates": estimates,
        }
    return {"proposal_bounds": [lower.tolist(), upper.tolist()],
            "proposal_prior_mass_checks": mass_checks, "arms": results}


def mond(data):
    radius, observed, error, gas, disc = data
    a0 = 1.2e-10 * 3.085677581491367e19 / 1e6  # (km/s)^2 per kpc
    lo = max(0.0, float(np.max(-gas / disc)))
    assert lo < 10 and np.all(disc > 0)

    def chi(mass_to_light):
        baryon = np.maximum(gas + mass_to_light * disc, 0)
        y = np.sqrt(baryon / (radius * a0))
        predicted = np.sqrt(np.divide(baryon, -np.expm1(-y),
                                      out=np.zeros_like(baryon), where=y > 0))
        return np.sum(((predicted - observed) / error)**2)

    nodes, weights = roots_legendre(512)
    positions = lo + (nodes + 1) * (10 - lo) / 2
    chis = np.array([chi(x) for x in positions])
    shift = float(np.min(chis))
    integrals = np.array([quad(lambda x: np.exp(-(chi(x) - shift) / 2) * chi(x)**power,
                              lo, 10, epsabs=1e-10, epsrel=1e-10)[0] for power in (0, 1)])
    independent = (10 - lo) / 2 * np.array([
        weights @ (np.exp(-(chis - shift) / 2) * chis**power) for power in (0, 1)
    ])
    np.testing.assert_allclose(integrals, independent, rtol=1e-7, atol=1e-10)
    norm = -np.sum(np.log(error * np.sqrt(2 * np.pi)))
    return {"log_evidence": float(norm - shift / 2 + np.log(integrals[0] / 10)),
            "chi2_per_point": float(integrals[1] / integrals[0] / len(radius)),
            "positive_baryon_disc_lower_bound": lo,
            "quadrature_max_absolute_error": float(np.max(abs(integrals - independent)))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    for name, sha in PINS.items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == sha, name
    spec = importlib.util.spec_from_file_location("ndgr_audit", ROOT / PRIOR_PACKAGE / "audit.py")
    prior = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prior)
    with (ROOT / LEDGER).open(encoding="utf-8", newline="") as source:
        ledger = {row["galaxy"]: row for row in csv.DictReader(source)}
    assert len(ledger) == 175
    assert sum(row["cohort_status"] == "published_common_sample" for row in ledger.values()) == 143
    cases = {}
    for name, (points, published_cyl, published_mond) in CASES.items():
        row = ledger[name]
        assert row["cohort_status"] == "published_common_sample" and int(row["radial_points"]) == points
        radius, observed, error, gas, disc, bulge = np.loadtxt(
            ROOT / "Data/SPARC_data" / f"{name}_rotmod.dat", usecols=range(6)
        ).T
        assert len(radius) == points and np.all(np.diff(radius) > 0) and not np.any(bulge)
        assert np.all(error > 0)
        data = radius, observed, error, gas * abs(gas), disc * abs(disc)
        forward_errors = prior.validate_solver(radius, data[3], data[4])
        models = cylindrical(prior, data)
        isolated = mond(data)
        baseline = models["arms"]["signed_reject"]
        difference = baseline["chi2_per_point"] - published_cyl
        evidence_difference = baseline["log_evidence"] + 26.9 if name == "CamB" else None
        cases[name] = {
            "points": points, "negative_gas_entries": int(np.count_nonzero(gas < 0)),
            "forward_errors_km2_s2": list(forward_errors), "cylindrical": models, "MOND": isolated,
            "published_cyl_chi2_per_point": published_cyl, "published_MOND_chi2_per_point": published_mond,
            "cyl_chi2_difference": difference, "MOND_chi2_difference": isolated["chi2_per_point"] - published_mond,
            "cyl_log_evidence_difference": evidence_difference,
            "cyl_matches": bool(baseline["converged"] and abs(difference) < 0.10
                                and (evidence_difference is None or abs(evidence_difference) < 0.25)),
        }
        print(f"{name}: cylindrical {baseline['chi2_per_point']:.6f}, MOND {isolated['chi2_per_point']:.6f}",
              flush=True)
    result = {"pins": PINS, "software": {"numpy": np.__version__, "scipy": scipy.__version__},
              "cases": cases, "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
