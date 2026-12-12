"""Improve quadrature resolution without changing the sentinel likelihood or priors."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.special import logsumexp
from scipy.stats import qmc

from audit import CAMB, ROOT, SEEDS, likelihood_batch, verify_inputs


BOX = np.array([0.05, 0.5, 1.0, 1.0])
BOX_MASS = 0.875
POWERS = (14, 16, 18)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    verify_inputs()
    radius, observed, error, gas, disc = np.loadtxt(ROOT / CAMB, usecols=range(5)).T
    data = radius, observed, error, gas * np.abs(gas), disc * np.abs(disc)
    estimates = {power: [] for power in POWERS}
    for seed in SEEDS:
        samples = qmc.Sobol(5, scramble=True, seed=seed + 1000).random_base2(max(POWERS))
        unit = samples[:, 1:]
        unit[samples[:, 0] < BOX_MASS] *= BOX
        inside = np.all(unit <= BOX, axis=1)
        proposal = (1 - BOX_MASS) + inside * BOX_MASS / np.prod(BOX)
        pieces = [likelihood_batch(part, *data) for part in np.array_split(unit, 16)]
        raw_loglike, chi2, _ = [np.concatenate(col) for col in zip(*pieces)]
        log_integrand = raw_loglike - np.log(proposal)
        for power in POWERS:
            stop = 2**power
            total = logsumexp(log_integrand[:stop])
            weights = np.exp(log_integrand[:stop] - total)
            estimates[power].append({
                "log_evidence": float(total - np.log(stop)),
                "chi2_per_point": float(weights @ chi2[:stop] / len(radius)),
                "ess": float(1 / (weights @ weights)),
                "posterior_mass_outside_box": float(np.sum(weights[~inside[:stop]])),
                "prior_mass_check": float(np.mean(1 / proposal[:stop])),
            })
    def pool(rows):
        log_evidence = np.array([row["log_evidence"] for row in rows])
        total = logsumexp(log_evidence)
        expected_chi2 = np.array([row["chi2_per_point"] for row in rows])
        return np.array([total - np.log(len(rows)), np.exp(log_evidence - total) @ expected_chi2])

    names = ("log_evidence", "chi2_per_point")
    final_rows = estimates[POWERS[-1]]
    estimate = pool(final_rows)
    change = np.abs(estimate - pool(estimates[POWERS[-2]]))
    spread = np.ptp([[row[key] for key in names] for row in final_rows], axis=0)
    reference = np.array([-26.9, 1.08])
    converged = bool(np.all(np.maximum(change, spread) < [0.15, 0.05]))
    matched = converged and bool(np.all(np.abs(estimate - reference) < [0.25, 0.10]))
    result = {"integration_converged": converged, "published_sentinel_matched": matched,
              "estimate": dict(zip(names, estimate)), "replicate_spread": dict(zip(names, spread)),
              "last_level_change": dict(zip(names, change)), "replicates": estimates,
              "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "importance_receipt.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
