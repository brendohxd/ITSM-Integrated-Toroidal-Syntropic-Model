"""Apply the published quadratic activation without changing the linear null."""

import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.special import expit
from scipy.stats import ncx2

HERE = Path(__file__).resolve().parent
V2 = HERE.parent / "QUADRATIC_GR_RINGDOWN_NR_NULL_V2_2026-12-26" / "control_v2.py"
V2_SHA = "9d0f63e564316744fb71967e6203628899da27664a8bf59e6da5bcc73dd29a65"
assert hashlib.sha256(V2.read_bytes()).hexdigest() == V2_SHA
sys.path.insert(0, str(V2.parent))
from control_v2 import GRID, STARTS, CALIBRATION, TRIALS, complex_noise, coupling, fit, read_level, score, PINS

CASES = {
    "4434": (3, 4, 1., 0.),
    "2102": (3, 4, 1., 0.6),
    "2497": (2, 3, 2., 0.),
    "3984": (3, 4, 1.5, 0.),
}
SEED = 443428


def parameters(q, chi):
    # Only the two axes of Eq. 29 are used, so the mixed terms vanish.
    assert q == 1 or chi == 0
    delta = (q - 1) / (q + 1)
    eq = np.array([
        [1.3768, -0.7329, 0, -1.0985],
        [2.5384, 0, 0, -0.3910],
        [2.1502, -0.1829, 0, -2.3664],
        [-0.3087, -1.2489, -3.2186, -9.6944],
    ])
    ns = np.array([
        [79.793, -504.569, 1106.961, -1050.652, 368.799, 0],
        [0, -45.318, 170.387, -213.534, 88.155, 0],
        [-1.275, 1.553, 0, 0, 0, 0],
        [0, -309.225, 1612.027, -3115.619, 2661.918, -844.850],
    ])
    _, midpoint, width, phase = eq @ chi**np.arange(4) + ns @ delta**np.arange(2, 8)
    return float(np.exp(midpoint)), float(np.exp(width)), float(phase)


def activation(t44, values):
    midpoint, width, phase = values
    s = (1 + np.tanh((t44 - midpoint) / width)) / 2
    result = s * np.exp(1j * phase * (1 - s))
    logistic = expit(2 * (t44 - midpoint) / width)
    independent = logistic * (np.cos(phase * (1 - logistic)) + 1j * np.sin(phase * (1 - logistic)))
    np.testing.assert_allclose(result, independent, rtol=1e-12, atol=1e-15)
    return result


def offsets(template, injected, values):
    tr, h22, h44, remnant_mass, spin, w22, w44 = template
    ti, _, h44i, *_ = injected
    use_peak = (tr >= -20) & (tr <= 20)
    peak = tr[use_peak][np.argmax(abs(h44[use_peak]))]
    assert abs(peak) < 20
    injected_wave = np.interp(GRID, ti, h44i)
    norm = np.linalg.norm(injected_wave)
    activated = activation((GRID - peak) / remnant_mass, values)
    limit = activation(np.array([values[0] - 30 * values[1],
                                 values[0], values[0] + 30 * values[1]]), values)
    np.testing.assert_allclose(limit, [0, np.exp(0.5j * values[2]) / 2, 1], atol=1e-14)
    arms = {"linear": [], "stationary_common": [], "activated_common": [],
            "stationary_local": [], "activated_local": []}
    filters = []
    for start in STARTS:
        mask = GRID >= start
        grid = GRID[mask]
        t = grid - start
        linear = np.exp(-1j * w44 * t)
        probe = np.exp(-1j * (2.1 * w22.real + 2j * w22.imag) * t)
        probe -= fit(linear, probe) * linear
        probe /= np.linalg.norm(probe)
        assert abs(np.vdot(probe, linear)) < 1e-12
        filters.append(np.pad(probe.conj(), (GRID.size - grid.size, 0)))
        arms["linear"].append(np.vdot(probe, injected_wave[mask]) / norm)
        for mode, fit_start in (("common", 40), ("local", start)):
            fit_grid = GRID[GRID >= fit_start]
            reference_parent = np.interp(fit_grid, tr, h22)
            amplitude = fit(np.exp(-1j * w22 * (fit_grid - fit_start)), reference_parent)
            stationary = coupling(spin) * amplitude**2 * np.exp(-2j * w22 * (grid - fit_start))
            for name, waveform in (("stationary", stationary),
                                   ("activated", stationary * activated[mask])):
                residual = injected_wave[mask] - waveform
                projected = np.vdot(probe, residual) / norm
                direct = residual - fit(linear, residual) * linear
                np.testing.assert_allclose(projected, np.vdot(probe, direct) / norm, atol=1e-13)
                arms[f"{name}_{mode}"].append(projected)
    np.testing.assert_allclose(arms["stationary_common"][2], arms["stationary_local"][2])
    np.testing.assert_allclose(arms["activated_common"][2], arms["activated_local"][2])
    return np.array(filters), {k: np.array(v) for k, v in arms.items()}, float(peak), activated


def trial(template, injected, values, rng):
    rows, arms, peak, activated = offsets(template, injected, values)
    gram = rows @ rows.conj().T
    np.testing.assert_allclose(np.diag(gram), 1, atol=1e-13)
    lower = np.linalg.cholesky(gram)
    calibration = complex_noise(rng, (CALIBRATION, len(STARTS))) @ lower.T
    maxima = np.max(abs(calibration)**2, axis=1)
    rank = int(np.ceil(0.99 * CALIBRATION))
    threshold = float(np.partition(maxima, rank - 1)[rank - 1])
    noise = complex_noise(rng, (TRIALS, len(STARTS))) @ lower.T
    baseline, _ = score(noise, 0, threshold)
    assert abs(baseline - 0.01) < 0.002
    results = {}
    for snr in (20, 50, 100):
        labels = rng.permutation(list(arms))
        shifts = [snr * arms[label] for label in labels]
        scored = [score(noise, shift, threshold) for shift in shifts]
        detail = {}
        for label, shift, (rate, marginal) in zip(labels, shifts, scored):
            analytic = ncx2.sf(threshold, 2, abs(shift)**2)
            envelope = 6 * np.sqrt(analytic * (1 - analytic) / TRIALS) + 6 / TRIALS
            assert np.all(abs(marginal - analytic) <= envelope)
            detail[str(label)] = {"family_rate": float(rate), "window_rates": marginal.tolist(),
                                  "analytic_window_rates": analytic.tolist()}
        results[str(snr)] = detail
    return {"family_threshold": threshold, "zero_residual_rate": float(baseline),
            "peak_44_relative_to_22_M": peak, "activation_at_starts": [
                float(abs(activated[np.flatnonzero(GRID == start)[0]])) for start in STARTS
            ], "results": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("additional_inputs", type=Path)
    parser.add_argument("inputs_4434", type=Path)
    args = parser.parse_args()
    pinned = json.loads((HERE / "inputs.json").read_bytes())
    for name, info in pinned["additional_SXS_files"].items():
        raw = (args.additional_inputs / name).read_bytes()
        assert len(raw) == info["bytes"] and hashlib.sha256(raw).hexdigest() == info["sha256"]
    for name, digest in PINS.items():
        assert hashlib.sha256((args.inputs_4434 / name).read_bytes()).hexdigest() == digest, name
    rng = np.random.default_rng(SEED)
    result = {}
    for label, (low, high, q, chi) in CASES.items():
        path = args.inputs_4434 if label == "4434" else args.additional_inputs / label
        for level in (low, high):
            m = json.loads((path / f"Lev{level}-metadata.json").read_bytes())
            masses = sorted([m["reference_mass1"], m["reference_mass2"]])
            np.testing.assert_allclose(masses[1] / masses[0], q, atol=1e-3)
            for body in (1, 2):
                np.testing.assert_allclose(m[f"reference_dimensionless_spin{body}"], [0, 0, chi], atol=1e-3)
        lev_low, lev_high = read_level(path, low), read_level(path, high)
        values = parameters(q, chi)
        result[label] = {"activation_parameters": values,
                         f"Lev{low}_template_Lev{high}_injection": trial(lev_low, lev_high, values, rng),
                         f"Lev{high}_template_Lev{low}_injection": trial(lev_high, lev_low, values, rng)}
    print(json.dumps({"seed": SEED, "cases": result, "physics_pass": False,
                      "gate_effect": "NONE", "Rule9": "DEFERRED"}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
