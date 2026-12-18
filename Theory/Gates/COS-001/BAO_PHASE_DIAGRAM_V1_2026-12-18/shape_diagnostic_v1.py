"""Check the phase fit's sensitivity to holding curvature terms fixed."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.special import ndtr, ndtri
from scipy.stats import qmc

from control_v1 import SEEDS, condition, design, fit, quantiles, read_data


def fixed_curvature(native, cov, redshift, curvature):
    count = len(redshift)
    dm, dh = np.split(native, 2)
    observed_x, observed_y = 1 / dm, 1 / (redshift * dh)
    jac = np.r_[-1 / dm**2, -1 / (redshift * dh**2)]
    factor, regression, whitening = condition(cov * np.outer(jac, jac), count)
    intervals = []
    for seed in SEEDS:
        u = qmc.Sobol(count, scramble=True, seed=seed).random_base2(16)
        differences = ndtri(ndtr(-6.) + u * (ndtr(6.) - ndtr(-6.))) @ factor.T
        x = observed_x + differences
        columns = design(x)
        adjusted_y = observed_y + differences @ regression.T - columns[..., 2:] @ curvature
        wy = adjusted_y @ whitening.T
        wx = whitening @ columns[..., :2]
        norm = wx.transpose(0, 2, 1) @ wx
        score = wx.transpose(0, 2, 1) @ wy[..., None]
        unit = np.broadcast_to(np.array([1., 0.])[None, :, None], score.shape)
        solution = np.linalg.solve(norm, np.concatenate((score, unit), axis=2))
        coeff = solution[:, :, 0]
        std = np.sqrt(solution[:, 0, 1])
        residual = wy - (wx @ coeff[..., None])[..., 0]
        log_weights = -(np.sum(residual**2, axis=1) + np.linalg.slogdet(norm)[1]) / 2
        intervals.append(quantiles(coeff[:, 0], std, log_weights)[0])
    assert np.max(np.ptp(intervals, axis=0)) < 0.005
    return np.mean(intervals, axis=0).tolist()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    raw = args.receipt.read_bytes()
    baseline = json.loads(raw)
    z, (native, cov), _ = read_data()
    coefficients = np.array(baseline["LCDM_curves"]["0.2957"]["coefficients"])
    coeff_scaled = coefficients / [1., .05, .05**2, .05**3]
    fixed = fixed_curvature(native, cov, z, coeff_scaled[2:])
    synthetic = native.copy()
    synthetic[6:] = 1 / (z * (design(1 / native[:6]) @ coeff_scaled))
    recovery = fit(synthetic, cov, z, "phase")
    low, _, high = recovery["c1_p16_median_p84"]
    assert low < coefficients[0] < high
    result = {"baseline_receipt_sha256": hashlib.sha256(raw).hexdigest(),
              "fixed_curvature_c1_p16_median_p84": fixed,
              "coefficients_fixed": coefficients[2:].tolist(),
              "synthetic_input_c1": coefficients[0],
              "synthetic_free_shape_recovery": recovery,
              "scope": "Added after baseline calculation. Uses GR curvature rather than fitting it.",
              "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
