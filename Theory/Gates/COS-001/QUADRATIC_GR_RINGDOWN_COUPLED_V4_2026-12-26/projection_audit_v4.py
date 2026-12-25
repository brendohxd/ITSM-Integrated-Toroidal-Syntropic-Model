"""Measure what fraction of the waveform residual the four complex probes see."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from control_v4 import CASES, GRID, HERE, STARTS, fit, match_parent, models, read_level


def decompose(reference, injection, q, chi):
    aligned, _ = match_parent(reference, injection)
    waveforms, constraints = models(aligned, q, chi)
    if waveforms is None:
        return constraints
    target = np.interp(GRID, injection[0], injection[2])
    target_norm = np.linalg.norm(target)
    w22, w44 = aligned[-2:]
    basis = []
    for start in STARTS:
        elapsed = GRID[GRID >= start] - start
        linear = np.exp(-1j * w44 * elapsed)
        probe = np.exp(-1j * (2.1 * w22.real + 2j * w22.imag) * elapsed)
        probe -= fit(linear, probe) * linear
        probe /= np.linalg.norm(probe)
        basis.append(np.pad(probe, (len(GRID) - len(probe), 0)))
    matrix = np.stack(basis, axis=1)
    left, singular, _ = np.linalg.svd(matrix, full_matrices=False)
    assert singular[-1] > 0.05
    linear_subspace = np.exp(-1j * w44 * (GRID - GRID[0]))
    unit_linear = linear_subspace / np.linalg.norm(linear_subspace)
    np.testing.assert_allclose(left.conj().T @ unit_linear, 0, atol=1e-12)
    result = {}
    for label, template in waveforms.items():
        residual = target - template
        bank_projection = left @ (left.conj().T @ residual)
        linear_projection = unit_linear * np.vdot(unit_linear, residual)
        other = residual - bank_projection - linear_projection
        norms = np.array([np.linalg.norm(a) / target_norm for a in (bank_projection, linear_projection, other)])
        relative_norm = np.linalg.norm(residual) / target_norm
        np.testing.assert_allclose(norms @ norms, relative_norm**2, atol=1e-14)
        result[label] = {"relative_norm": float(relative_norm),
                         "bank_linear_other_norm": norms.tolist(),
                         "bank_fraction_of_residual_energy": float((norms[0] / relative_norm)**2)}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    args = parser.parse_args()
    pins = json.loads((HERE / "inputs.json").read_bytes())
    for name, record in pins["files"].items():
        assert hashlib.sha256((args.data / name).read_bytes()).hexdigest() == record["sha256"]
    result = {}
    saved = json.loads((HERE / "receipt.json").read_bytes())["cases"]
    for case, (q, chi) in CASES.items():
        a, b = pins["cases"][case]
        low, high = read_level(args.data / case, a), read_level(args.data / case, b)
        result[case] = {}
        for label, ref, injection in ((f"Lev{a}_template_Lev{b}_injection", low, high),
                                       (f"Lev{b}_template_Lev{a}_injection", high, low)):
            report = decompose(ref, injection, q, chi)
            for name, expected in saved[case][label]["waveform_norm_residual"].items():
                np.testing.assert_allclose(report[name]["relative_norm"], expected, atol=1e-14)
            result[case][label] = report
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
