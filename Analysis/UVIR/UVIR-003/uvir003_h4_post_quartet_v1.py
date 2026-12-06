"""Contrast inherited and newly sourced retarded response after the quartet."""

import argparse
import csv
import hashlib
import json
from pathlib import Path


OUTPUTS = Path(__file__).parent / "outputs"
PREFIX = "uvir003_source_observable_retarded_response"
PINS = {
    "sources.csv": "40ef66df566674b2cddfbb44870f1d55735bd79d3770e094b5c5956fa3d2641b",
    "summary.json": "022422409b8c63c0c36100683b37198c95f04f3ac093029732c72920e7494a55",
    "trace.csv": "bb690c7dee4d071fcb163468ed71210239daef7e9eba21f8221db7939740cd04",
}


def calculate():
    files = {name: OUTPUTS / f"{PREFIX}_{name}" for name in PINS}
    for name, path in files.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == PINS[name], path
    summary = json.loads(files["summary.json"].read_bytes())
    with files["trace.csv"].open(newline="") as stream:
        traces = list(csv.DictReader(stream))
    with files["sources.csv"].open(newline="") as stream:
        sources = list(csv.DictReader(stream))

    rows = []
    for case in summary["case_results"]:
        name = case["case"]
        start, end = case["quartet_start_index"], case["quartet_end_index"]
        trace = [r for r in traces if r["case"] == name]
        fresh = [r for r in sources if r["case"] == name and int(r["source_index"]) > end]
        observations = [int(r["observation_index"]) for r in trace]
        assert [int(r["source_index"]) for r in fresh] == list(range(end + 1, observations[-1] + 1))
        assert observations == list(range(observations[0], observations[-1] + 1))
        assert all(int(r["source_index"]) == observations[0] for r in trace) and observations[0] < start
        assert all((r["crosses_complex_quartet"] == "True") == (int(r["observation_index"]) >= start)
                   for r in trace)

        def maximum(lower, upper):
            return max(float(r["gain"]) for r in trace
                       if lower <= int(r["observation_index"]) <= upper)

        within = maximum(start, end)
        inherited = maximum(end + 1, observations[-1])
        fresh_max = max(float(r["maximum_gain"]) for r in fresh)
        assert inherited == case["maximum_gauge_projected_matter_response"]
        assert inherited > within > 0 and fresh_max < 0.076
        rows.append({
            "case": name,
            "before_quartet": maximum(observations[0], start - 1),
            "through_quartet": within,
            "post_quartet_inherited": inherited,
            "post_quartet_to_within_ratio": inherited / within,
            "post_quartet_fresh_maximum": fresh_max,
            "post_quartet_fresh_source_count": len(fresh),
        })
    assert len(rows) == summary["tested_case_count"] == 5
    return {
        "scope": "SAVED_GRID_LINEAR_RETAINED_MATTER_RESPONSE",
        "case_results": rows,
        "input_sha256": PINS,
        "infrared_control": "OPEN",
        "review_status": "DEFERRED",
        "physics_pass": False,
        "gate_effect": "NONE",
    }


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
    print(f"{len(result['case_results'])}/5 cases verified, physics_pass=false")
