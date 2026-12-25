"""Measure the four-start false-alarm rate on one SXS GR-only waveform."""

import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.stats import ncx2

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "QUADRATIC_GR_RINGDOWN_V1_2026-12-18" / "control_v1.py"
PARENT_SHA = "df0a64f4d51150137e86e1d0e24aa2d45457a86b68c41699db8e9176575c139a"
assert hashlib.sha256(PARENT.read_bytes()).hexdigest() == PARENT_SHA
sys.path.insert(0, str(PARENT.parent))
from control_v1 import PINS, STARTS, coupling, fit, read_level

STEP = 0.25
GRID = np.arange(20, 80 + STEP / 2, STEP)
CALIBRATION = 100_000
TRIALS = 50_000
SEED = 443426


def projections(template, injected):
    t_ref, h22, _, _, spin_ref, w22, w44 = template
    t_inj, _, h44, *_ = injected
    signal = np.interp(GRID, t_inj, h44)
    norm = np.linalg.norm(signal)
    filters = np.zeros((len(STARTS), GRID.size), dtype=complex)
    children = np.empty(len(STARTS), dtype=complex)
    for index, start in enumerate(STARTS):
        mask = GRID >= start
        elapsed = GRID[mask] - start
        linear = np.exp(-1j * w44 * elapsed)
        probe = np.exp(-1j * (2.1 * w22.real + 2j * w22.imag) * elapsed)
        probe -= fit(linear, probe) * linear
        probe /= np.linalg.norm(probe)
        assert abs(np.vdot(probe, linear)) < 1e-12
        filters[index, mask] = probe
        parent = np.interp(GRID[mask], t_ref, h22)
        parent_amplitude = fit(np.exp(-1j * w22 * elapsed), parent)
        child = coupling(spin_ref) * parent_amplitude**2 * np.exp(-2j * w22 * elapsed)
        children[index] = np.vdot(probe, child) / norm
        explicit_residual = signal[mask] - child
        explicit_residual -= fit(linear, explicit_residual) * linear
        np.testing.assert_allclose(
            np.vdot(probe, explicit_residual) / norm,
            np.vdot(probe, signal[mask]) / norm - children[index],
            atol=1e-12,
        )
    return filters, filters.conj() @ signal / norm, children


def complex_noise(rng, shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)


def score(noise, offsets, threshold):
    square = np.abs(noise + offsets)**2
    return np.mean(np.max(square, axis=1) > threshold), np.mean(square > threshold, axis=0)


def run_case(template, injected, rng):
    filters, target, child = projections(template, injected)
    # H z has complex covariance 2 H H*, with unit real-quadrature variance.
    rows = filters.conj()
    gram = rows @ rows.conj().T
    np.testing.assert_allclose(np.diag(gram), 1.0, atol=1e-13)
    lower = np.linalg.cholesky(gram)
    direct = complex_noise(rng, (8192, GRID.size)) @ rows.T
    empirical = direct.T @ direct.conj() / (2 * len(direct))
    np.testing.assert_allclose(empirical, gram, atol=0.045, rtol=0)
    noise = complex_noise(rng, (CALIBRATION, len(STARTS))) @ lower.T
    maxima = np.max(abs(noise)**2, axis=1)
    rank = int(np.ceil(0.99 * CALIBRATION))
    threshold = float(np.partition(maxima, rank - 1)[rank - 1])
    assert abs(np.mean(maxima > threshold) - 0.01) < 1e-12
    validation_noise = complex_noise(rng, (TRIALS, len(STARTS))) @ lower.T
    validation_rate, _ = score(validation_noise, 0.0, threshold)
    assert abs(validation_rate - 0.01) < 0.002
    coefficients = {"linear": 0.0, "stationary_child": 1.0, "ninety_percent_child": 0.9}
    results = {}
    for snr in (20, 50, 100):
        names = rng.permutation(list(coefficients))
        offsets = [snr * (target - coefficients[name] * child) for name in names]
        scores = [score(validation_noise, offset, threshold) for offset in offsets]
        decoded = {}
        for name, offset, (family, marginal) in zip(names, offsets, scores):
            analytic = ncx2.sf(threshold, 2, abs(offset)**2)
            error = 6 * np.sqrt(analytic * (1 - analytic) / TRIALS) + 6 / TRIALS
            assert np.all(abs(marginal - analytic) <= error)
            assert np.max(marginal) <= family <= np.sum(marginal) + 1e-12
            decoded[str(name)] = {
                "family_rate": float(family),
                "window_rates": marginal.tolist(),
                "analytic_window_rates": analytic.tolist(),
            }
        results[str(snr)] = decoded
    return {
        "threshold_squared_amplitude": threshold,
        "zero_residual_validation_rate": float(validation_rate),
        "projection_gram_real": gram.real.tolist(),
        "projection_gram_imaginary": gram.imag.tolist(),
        "target_projection_magnitude": abs(target).tolist(),
        "stationary_child_projection_magnitude": abs(child).tolist(),
        "family_comparisons": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    args = parser.parse_args()
    for name, digest in PINS.items():
        assert hashlib.sha256((args.inputs / name).read_bytes()).hexdigest() == digest, name
    rng = np.random.default_rng(SEED)
    lev3 = read_level(args.inputs, 3)
    lev4 = read_level(args.inputs, 4)
    result = {
        "data_record": "fewwr-yv572",
        "external_sha256": PINS,
        "parent_executable_sha256": PARENT_SHA,
        "starts_M": STARTS,
        "seed": SEED,
        "calibration_trials": CALIBRATION,
        "validation_trials": TRIALS,
        "Lev3_template_Lev4_injection": run_case(lev3, lev4, rng),
        "Lev4_template_Lev3_injection": run_case(lev4, lev3, rng),
        "physics_pass": False,
        "gate_effect": "NONE",
        "Rule9": "DEFERRED",
    }
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
