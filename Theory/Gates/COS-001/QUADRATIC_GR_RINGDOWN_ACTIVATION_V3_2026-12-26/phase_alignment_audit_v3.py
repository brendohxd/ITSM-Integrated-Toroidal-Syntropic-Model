"""Check whether the resolution-direction findings survive a parent phase match."""

import argparse
import json
from pathlib import Path

import numpy as np

from control_v3 import CASES, GRID, HERE, offsets, parameters, read_level, trial


def match_parent(template, injection):
    t_ref, h22, h44, *rest = template
    t_inj, parent, *_ = injection
    grid = GRID[GRID >= 40]
    reference = np.interp(grid, t_ref, h22)
    observed = np.interp(grid, t_inj, parent)
    inner = np.vdot(reference, observed)
    rotation = inner / abs(inner)
    assert np.linalg.norm(observed - rotation * reference) <= np.linalg.norm(observed - reference) + 1e-15
    return (t_ref, rotation * h22, rotation**2 * h44, *rest), float(np.angle(rotation))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("additional_inputs", type=Path)
    parser.add_argument("inputs_4434", type=Path)
    args = parser.parse_args()
    pinned = json.loads((HERE / "inputs.json").read_bytes())
    from hashlib import sha256
    from control_v3 import PINS
    for name, info in pinned["additional_SXS_files"].items():
        assert sha256((args.additional_inputs / name).read_bytes()).hexdigest() == info["sha256"]
    for name, digest in PINS.items():
        assert sha256((args.inputs_4434 / name).read_bytes()).hexdigest() == digest
    rng = np.random.default_rng(443429)
    result = {}
    for label, (low, high, q, chi) in CASES.items():
        path = args.inputs_4434 if label == "4434" else args.additional_inputs / label
        low_data, high_data = read_level(path, low), read_level(path, high)
        case = {}
        for level, template, observed in ((low, low_data, high_data), (high, high_data, low_data)):
            aligned, phase = match_parent(template, observed)
            _, raw, _, _ = offsets(template, observed, parameters(q, chi))
            _, aligned_offsets, _, _ = offsets(aligned, observed, parameters(q, chi))
            np.testing.assert_allclose(raw["linear"], aligned_offsets["linear"], atol=1e-14)
            rates = trial(aligned, observed, parameters(q, chi), rng)
            case[str(level)] = {"parent_phase_applied_radians": phase, "aligned": rates}
        result[label] = case
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
