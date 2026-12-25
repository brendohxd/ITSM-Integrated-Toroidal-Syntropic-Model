"""Test the coupled TEOBPM-form waveform with template-only peak inputs."""

import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import qnm
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
from scipy.stats import ncx2

HERE = Path(__file__).resolve().parent
V3 = HERE.parent / "QUADRATIC_GR_RINGDOWN_ACTIVATION_V3_2026-12-26" / "control_v3.py"
assert hashlib.sha256(V3.read_bytes()).hexdigest() == "03587e7a4a96f4f0de81008d4c32c6e0c4e053301373246633c131a240eb41c8"
sys.path.insert(0, str(V3.parent))
from control_v3 import GRID, STARTS, CALIBRATION, TRIALS, activation, parameters, complex_noise, coupling, fit, read_level, score
from phase_alignment_audit_v3 import match_parent

CASES = {"2498": (3., 0.), "2500": (1., 0.25), "2516": (20., 0.)}


def phase_and_late_amplitude(q, chi):
    assert q == 1 or chi == 0
    d = (q - 1) / (q + 1)
    # Tables 2 and 3 and Eqs. 40–41, restricted to the two axes.
    log_c3 = (1.3768 - 0.7329 * chi - 1.0985 * chi**3 +
              d**2 * np.polynomial.polynomial.polyval(d, [79.793, -504.569, 1106.961, -1050.652, 368.799]))
    re = d * np.polynomial.polynomial.polyval(d, [0.20580, -1.92885, 0, 1.89233, 0, -0.89062])
    im = d * np.polynomial.polynomial.polyval(d, [0.19481, -1.61246, 1.88690, 0, -0.51136])
    return float(np.exp(log_c3)), float(abs(0.11559 * np.exp(0.7403j) + re + 1j * im))


def sampled_peak(time, waveform):
    window = np.flatnonzero((time >= -20) & (time <= 20))
    index = window[np.argmax(abs(waveform[window]))]
    assert index > window[0] and index < window[-1]
    curve = CubicSpline(time[index - 4:index + 5], waveform[index - 4:index + 5])
    result = minimize_scalar(lambda t: -abs(curve(t)), bounds=(time[index - 1], time[index + 1]),
                             method="bounded", options={"xatol": 1e-10})
    assert result.success
    point = curve(result.x)
    slope = -float(np.imag(curve(result.x, 1) / point))
    assert abs(np.real(curve(result.x, 1) / point)) < 1e-7 and slope > 0
    return float(result.x), complex(point), slope


def models(reference, q, chi):
    t, h22, h44, mass, spin, w22, w44 = reference
    peak, peak_wave, omega_peak = sampled_peak(t, h44)
    assert GRID[0] > peak
    late_grid = GRID[GRID >= 40]
    phase_44 = peak_wave / abs(peak_wave)
    alpha_21 = w44.imag - qnm.modes_cache(-2, 4, 4, 1)(a=spin)[0].imag / mass
    assert alpha_21 > 0
    nu = q / (1 + q)**2
    c3phi, late_amp_nu = phase_and_late_amplitude(q, chi)
    late_amp = nu * late_amp_nu
    c1phi = (w44.real - omega_peak) * (1 + c3phi) / (alpha_21 * c3phi)
    parent_amp = fit(np.exp(-1j * w22 * (late_grid - 40)), np.interp(late_grid, t, h22))
    linear_amp = fit(np.exp(-1j * w44 * (late_grid - 40)), np.interp(late_grid, t, h44))
    activation_inputs = parameters(q, chi)

    def quadratic(grid):
        return coupling(spin) * parent_amp**2 * np.exp(-2j * w22 * (grid - 40))

    def activated(grid):
        return quadratic(grid) * activation((grid - peak) / mass, activation_inputs)

    def linear_shape(t_since_peak, amp_peak):
        a1 = late_amp - amp_peak
        amplitude = amp_peak + a1 * np.tanh(alpha_21 * t_since_peak / 2)
        phase = -c1phi * np.log((1 + c3phi * np.exp(-alpha_21 * t_since_peak)) / (1 + c3phi))
        return phase_44 * amplitude * np.exp(-1j * w44 * t_since_peak + 1j * phase)

    q0 = activated(peak) / phase_44
    discriminant = abs(peak_wave)**2 - q0.imag**2
    if discriminant < 0:
        return None, {"failure": "no real peak-amplitude solution", "discriminant": float(discriminant)}
    a0 = float(-q0.real + np.sqrt(discriminant))
    if a0 <= 0:
        return None, {"failure": "nonpositive linear peak branch", "A0": a0}
    np.testing.assert_allclose(abs(linear_shape(0.0, a0) + activated(peak)), abs(peak_wave), atol=1e-13)
    step = 1e-4
    ratio = linear_shape(step, a0) / linear_shape(-step, a0)
    np.testing.assert_allclose(-np.angle(ratio) / (2 * step), omega_peak, atol=1e-9)
    far = 50.0 / alpha_21
    np.testing.assert_allclose(abs(linear_shape(far, a0) / np.exp(-1j * w44 * far)), late_amp)
    linear_stationary = linear_amp * np.exp(-1j * w44 * (GRID - 40))
    return {
        "linear_stationary": linear_stationary,
        "quadratic_stationary": linear_stationary + quadratic(GRID),
        "activated_on_stationary": linear_stationary + activated(GRID),
        "linear_dynamic": linear_shape(GRID - peak, abs(peak_wave)),
        "coupled_dynamic": linear_shape(GRID - peak, a0) + activated(GRID),
    }, {"peak_M": peak, "peak_amplitude": abs(peak_wave), "peak_omega_M": omega_peak,
        "A0": a0, "peak_discriminant": float(discriminant), "linear_late_amplitude": late_amp,
        "overtone_damping_gap_M": float(alpha_21)}


def evaluate(template, injected, q, chi, rng):
    reference, rotation = match_parent(template, injected)
    templates, constraints = models(reference, q, chi)
    if templates is None:
        return {"constraints": constraints}
    target = np.interp(GRID, injected[0], injected[2])
    norm = np.linalg.norm(target)
    w22, w44 = reference[-2:]
    filters = []
    for start in STARTS:
        elapsed = GRID[GRID >= start] - start
        linear = np.exp(-1j * w44 * elapsed)
        probe = np.exp(-1j * (2.1 * w22.real + 2j * w22.imag) * elapsed)
        probe -= fit(linear, probe) * linear
        probe /= np.linalg.norm(probe)
        filters.append(np.pad(probe.conj(), (GRID.size - len(probe), 0)))
    rows = np.stack(filters)
    lower = np.linalg.cholesky(rows @ rows.conj().T)
    calibration = complex_noise(rng, (CALIBRATION, len(STARTS))) @ lower.T
    maxima = np.max(abs(calibration)**2, axis=1)
    rank = int(np.ceil(0.99 * CALIBRATION))
    threshold = float(np.partition(maxima, rank - 1)[rank - 1])
    noise = complex_noise(rng, (TRIALS, len(STARTS))) @ lower.T
    zero_rate, _ = score(noise, 0, threshold)
    assert abs(zero_rate - 0.01) < 0.002
    shifts = {name: rows @ (target - values) / norm for name, values in templates.items()}
    norms = {name: float(np.linalg.norm(target - values) / norm) for name, values in templates.items()}
    outcomes = {}
    for snr in (20, 50, 100):
        arms = rng.permutation(list(shifts))
        statistic = [score(noise, snr * shifts[name], threshold) for name in arms]
        outcomes[str(snr)] = {}
        for name, (rate, marginals) in zip(arms, statistic):
            exact = ncx2.sf(threshold, 2, abs(snr * shifts[name])**2)
            assert np.all(abs(marginals - exact) < 6 * np.sqrt(exact * (1 - exact) / TRIALS) + 6 / TRIALS)
            outcomes[str(snr)][str(name)] = {"family_rate": float(rate), "window_rates": marginals.tolist(),
                                            "analytic_window_rates": exact.tolist()}
    return {"constraints": constraints, "phase_rotation": rotation, "waveform_norm_residual": norms,
            "zero_residual_rate": float(zero_rate), "threshold": threshold, "outcomes": outcomes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    args = parser.parse_args()
    pins = json.loads((HERE / "inputs.json").read_bytes())
    for name, info in pins["files"].items():
        raw = (args.data / name).read_bytes()
        assert len(raw) == info["bytes"] and hashlib.sha256(raw).hexdigest() == info["sha256"]
    rng = np.random.default_rng(443430)
    result = {}
    for label, (q, chi) in CASES.items():
        low, high = pins["cases"][label]
        directory = args.data / label
        for level in (low, high):
            meta = json.loads((directory / f"Lev{level}-metadata.json").read_bytes())
            m1, m2 = sorted([meta["reference_mass1"], meta["reference_mass2"]])
            np.testing.assert_allclose(m2 / m1, q, rtol=3e-3)
            for i in (1, 2):
                np.testing.assert_allclose(meta[f"reference_dimensionless_spin{i}"], [0, 0, chi], atol=1e-3)
        lev_low, lev_high = read_level(directory, low), read_level(directory, high)
        result[label] = {f"Lev{low}_template_Lev{high}_injection": evaluate(lev_low, lev_high, q, chi, rng),
                         f"Lev{high}_template_Lev{low}_injection": evaluate(lev_high, lev_low, q, chi, rng)}
    print(json.dumps({"cases": result, "seed": 443430, "physics_pass": False,
                      "gate_effect": "NONE", "Rule9": "DEFERRED"}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
