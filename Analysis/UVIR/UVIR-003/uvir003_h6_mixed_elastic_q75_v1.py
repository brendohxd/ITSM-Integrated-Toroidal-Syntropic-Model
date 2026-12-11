"""Replay the signed H6 mixed assembly at the registered second momentum."""

import argparse
import hashlib
import json
from pathlib import Path

import uvir003_h6_mixed_elastic_v1 as original


PINS = {
    "Analysis/UVIR/UVIR-003/uvir003_h6_mixed_elastic_v1.py":
        "6ad677ffe781063550a58b4ae5b100ccee65bfcdf2f461e269b6636da91eed9b",
    "Theory/Gates/UVIR-003/UVIR003_H6_MIXED_ELASTIC_Q75_V1_CONTRACT_2026-12-12.md":
        "6f295d6bc580c06051ac38cfa3a815609fb8cd0f1126d2d3943536a43cbaf49b",
}


def calculate():
    for name, digest in PINS.items():
        assert hashlib.sha256((original.ROOT / name).read_bytes()).hexdigest() == digest, name
    # Select the external momentum through the frozen implementation's input.
    original.RATIO = 75.0
    result = original.main_result()
    assert result["external_q_over_H"] == 75
    result["extension_pins"] = PINS
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--out", type=Path)
    action.add_argument("--replay", type=Path)
    args = parser.parse_args()
    result = calculate()
    body = (json.dumps(result, indent=2, sort_keys=True) + "\n").encode()
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=False)
        with args.out.open("xb") as stream:
            stream.write(body)
        args.out.with_suffix(".json.sha256").write_bytes(hashlib.sha256(body).hexdigest().encode() + b"\n")
    else:
        assert args.replay.read_bytes() == body
    print(result["status"], result["kinematics"], result.get("assembly", {}).get("total"))
