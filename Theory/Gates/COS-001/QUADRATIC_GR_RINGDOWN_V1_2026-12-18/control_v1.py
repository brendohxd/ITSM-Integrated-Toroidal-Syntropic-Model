import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import qnm
import sxs
from scipy.stats import chi2, ncx2


PINS = {
    "Lev3-metadata.json": "0ccba6e19cc1e895800355ef5a90dd117da88d167d64826e6a352fe777fc153c",
    "Lev3-Strain_N2.h5": "9c720bf6facd37943458c972746c7df920cb5d6f47625131cbf23c60722f3ee7",
    "Lev3-Strain_N2.json": "1f8ad44a6bfb2fc3e788d440241a2a5da220c0320eea45cffd11bc5d8353e0c8",
    "Lev4-metadata.json": "4288ffcf7e51e6eb614012bbc4ff228d45ac9f1b72061a787b09a01b98c73142",
    "Lev4-Strain_N2.h5": "8a6ca5a110d8dd101e4bbd2c94350412d3ba5b4cd5925aec2746bd8b55ba9d40",
    "Lev4-Strain_N2.json": "cf346a0d07d4dd1bfb35bcdeea1afd66491a5123c8d9895588b2734e34319026",
}
STARTS = (20, 30, 40, 50)
COUNTS = 20_000
SEED = 44342026


def pair(value):
    return [float(value.real), float(value.imag)]


def coupling(spin):
    # Khera et al., Tables 2 and 3, (4,4) child, ++ and +- rows.
    magnitude_plus = [0.137, -0.00485, 0.0167, -0.2604, 0.8975, -1.617, 1.434, -0.5063]
    magnitude_mixed = [0.01651, 0.0004883, -9.269e-05, -0.02175, 0.08652, -0.1513, 0.1265, -0.04002]
    phase_plus = [-0.08375, 0.09052, 0.1573, -0.947, 3.078, -5.277, 4.554, -1.574]
    phase_mixed = [0.05858, -0.1377, -0.1421, 1.362, -6.616, 13.41, -12.76, 4.635]
    poly = np.polynomial.polynomial.polyval
    return (poly(spin, magnitude_plus) * np.exp(1j * poly(spin, phase_plus))
            + poly(spin, magnitude_mixed) * np.exp(1j * poly(spin, phase_mixed)))


def fit(basis, data):
    amplitude = np.vdot(basis, data) / np.vdot(basis, basis)
    independent = np.linalg.lstsq(basis[:, None], data, rcond=None)[0][0]
    np.testing.assert_allclose(amplitude, independent, rtol=1e-12, atol=1e-14)
    return amplitude


def read_level(inputs, level):
    prefix = f"Lev{level}-"
    metadata = json.loads((inputs / f"{prefix}metadata.json").read_bytes())
    description = json.loads((inputs / f"{prefix}Strain_N2.json").read_bytes())
    raw = inputs / f"{prefix}Strain_N2.h5"
    assert hashlib.md5(raw.read_bytes()).hexdigest() == description["validation"]["md5sum"]
    waveform = sxs.rpdmb.load(raw, transform_to_inertial=True, metadata=metadata)
    time = np.asarray(waveform.t)
    parent = np.asarray(waveform.data)[:, waveform.index(2, 2)]
    child = np.asarray(waveform.data)[:, waveform.index(4, 4)]
    assert len(time) == description["validation"]["n_times"]
    assert np.all(np.diff(time) > 0)
    time = time - time[np.argmax(abs(parent))]
    assert time[0] < 0 and time[-1] > 80
    h22_phase = np.unwrap(np.angle(parent[(time >= 20) & (time <= 50)]))
    assert h22_phase[-1] < h22_phase[0]
    mass = metadata["remnant_mass"]
    spin_vector = metadata["remnant_dimensionless_spin"]
    spin = spin_vector[2]
    assert 0 < mass < 1 and 0 < spin < 0.95 and np.linalg.norm(spin_vector[:2]) < 1e-3
    w22 = qnm.modes_cache(-2, 2, 2, 0)(a=spin)[0] / mass
    w44 = qnm.modes_cache(-2, 4, 4, 0)(a=spin)[0] / mass
    assert w22.real > 0 and w44.real > 0 and w22.imag < 0 and w44.imag < 0
    return time, parent, child, mass, spin, w22, w44


def window(loaded, start, step):
    time, h22, h44, mass, spin, w22, w44 = loaded
    grid = np.arange(start, 80 + step / 2, step)
    parent, child = np.interp(grid, time, h22), np.interp(grid, time, h44)
    elapsed = grid - start
    parent_basis = np.exp(-1j * w22 * elapsed)
    linear_basis = np.exp(-1j * w44 * elapsed)
    quadratic_basis = np.exp(-2j * w22 * elapsed)
    np.testing.assert_allclose(quadratic_basis, parent_basis**2, rtol=1e-13, atol=1e-14)
    parent_amplitude = fit(parent_basis, parent)
    fixed_child = coupling(spin) * parent_amplitude**2 * quadratic_basis
    linear_amplitude = fit(linear_basis, child - fixed_child)
    free_amplitudes = np.linalg.lstsq(
        np.column_stack((linear_basis, quadratic_basis)), child, rcond=None
    )[0]
    norm = np.linalg.norm(child)
    fixed_model = linear_amplitude * linear_basis + fixed_child
    mass_child = fixed_child / mass
    mass_model = fit(linear_basis, child - mass_child) * linear_basis + mass_child
    result = {
        "start_M": start, "step_M": step,
        "parent_relative_residual": float(np.linalg.norm(parent - parent_amplitude * parent_basis)
                                          / np.linalg.norm(parent)),
        "linear_relative_residual": float(np.linalg.norm(child - fit(linear_basis, child) * linear_basis) / norm),
        "fixed_quadratic_relative_residual": float(np.linalg.norm(child - fixed_model) / norm),
        "remnant_mass_strain_convention_relative_residual": float(np.linalg.norm(child - mass_model) / norm),
        "free_to_predicted_complex_ratio": pair(free_amplitudes[1] / fixed_child[0]),
        "fixed_child_to_linear_amplitude": float(abs(fixed_child[0] / linear_amplitude)),
    }
    return result, (elapsed, linear_basis, linear_amplitude, fixed_child, w22, child)


def false_alarm_test(model, rng):
    time, linear_basis, linear_amplitude, fixed_child, w22, _ = model
    probe = np.exp(-1j * (2.1 * w22.real + 2j * w22.imag) * time)
    probe -= fit(linear_basis, probe) * linear_basis
    probe /= np.linalg.norm(probe)
    assert abs(np.vdot(linear_basis, probe)) < 1e-12
    noise = rng.standard_normal((4096, len(time))) + 1j * rng.standard_normal((4096, len(time)))
    direct = np.einsum("ij,j->i", noise, probe.conj())
    variances = float(direct.real.var()), float(direct.imag.var())
    assert all(abs(value - 1) < 0.10 for value in variances)
    threshold = chi2.isf(0.01, 2)
    results = {}
    for snr in (20, 50, 100):
        scale = snr / np.linalg.norm(linear_amplitude * linear_basis)
        contamination = scale * np.vdot(probe, fixed_child)
        fractions = {"omitted": 1.0, "exact": 0.0, "ten_percent_left": 0.1}
        names = rng.permutation(list(fractions))
        labels = np.repeat(np.arange(len(names)), COUNTS)
        rng.shuffle(labels)
        means = np.array([contamination * fractions[name] for name in names])
        masked = means[labels] + rng.standard_normal(len(labels)) + 1j * rng.standard_normal(len(labels))
        detections = abs(masked)**2 > threshold
        rates = {}
        for index, name in enumerate(names):
            expected = float(ncx2.sf(threshold, 2, abs(means[index])**2))
            count = int(detections[labels == index].sum())
            rate = count / COUNTS
            assert abs(rate - expected) < 5 * np.sqrt(expected * (1 - expected) / COUNTS) + 5 / COUNTS
            rates[name] = {"exceedances": count, "rate": rate, "analytic_rate": expected}
        results[str(snr)] = rates
    return {"per_quadrature_variance": variances, "by_linear_snr": results}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("inputs", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    for name, digest in PINS.items():
        assert hashlib.sha256((args.inputs / name).read_bytes()).hexdigest() == digest, name
    rng = np.random.default_rng(SEED)
    levels = {level: read_level(args.inputs, level) for level in (3, 4)}
    fits, injections, resolution_floor = {}, {}, {}
    for level, loaded in levels.items():
        _, _, _, mass, spin, w22, w44 = loaded
        fits[str(level)] = {
            "remnant_mass_fraction": mass, "remnant_spin": spin,
            "w22_M": pair(w22), "w44_M": pair(w44), "coupling": pair(coupling(spin)),
            "windows": [window(loaded, start, step)[0] for start in STARTS for step in (0.25, 0.125)],
        }
    for start in STARTS:
        _, model3 = window(levels[3], start, 0.25)
        _, model4 = window(levels[4], start, 0.25)
        child3, child4 = model3[-1], model4[-1]
        resolution_floor[str(start)] = float(np.linalg.norm(child4 - child3) / np.linalg.norm(child4))
        injections[str(start)] = false_alarm_test(model4, rng)
    receipt = {"data_record": "fewwr-yv572", "external_sha256": PINS,
               "software": {"numpy": np.__version__, "sxs": sxs.__version__, "qnm": qnm.__version__},
               "seed": SEED, "draws_per_arm": COUNTS, "fits": fits,
               "relative_resolution_differences": resolution_floor,
               "synthetic_threshold_exceedances": injections,
               "physics_pass": False, "gate_effect": "NONE", "Rule9": "DEFERRED"}
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(json.dumps(receipt, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
