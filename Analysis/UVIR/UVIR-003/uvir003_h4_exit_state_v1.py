"""Resolve the saved infrared response by the normalized full state at quartet exit."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import numpy as np

import uvir003_source_observable_retarded_response as original


BASE = Path(__file__).resolve().parent
PINS = {
    "uvir003_source_observable_retarded_response.py": "92e3c641ab15a68d971f87e75fe719c1d25dbb82fe4c2675ad49cda5c9f42c3d",
    "outputs/uvir003_frw_background_summary.json": "155a6362db73e98e3a96add65bdf8175eee2f92c366f6d79add317c46a57c1b0",
    "outputs/uvir003_frw_background_trajectory.csv": "c2751cd32ca4be4924e74a5fbadffa8bf6d476856be660fa78dbd5af9f516232",
    "outputs/uvir003_source_observable_retarded_response_summary.json": "022422409b8c63c0c36100683b37198c95f04f3ac093029732c72920e7494a55",
}


def norm(matrix):
    return float(np.linalg.norm(matrix, ord=2))


def measure(steps, sources, readouts, source_index, exit_index, observation_index):
    exit_state = sources[source_index].copy()
    for step in steps[source_index:exit_index]:
        exit_state = step @ exit_state
    exit_readout = readouts[exit_index]
    np.testing.assert_allclose(exit_readout @ exit_readout.T, np.eye(2), atol=1e-12)
    projector = exit_readout.T @ exit_readout
    visible = projector @ exit_state
    hidden = exit_state - visible
    assert norm(exit_readout @ hidden) < 1e-12 * norm(exit_state)

    transfer = np.eye(exit_state.shape[0])
    max_readout_map = 0.0
    max_grid_gain = 0.0
    record = {}
    for index in range(exit_index, len(readouts)):
        readout_map = readouts[index] @ transfer
        full = readout_map @ exit_state
        max_readout_map = max(max_readout_map, norm(readout_map))
        max_grid_gain = max(max_grid_gain, norm(full))
        if index == observation_index:
            direct = sources[source_index].copy()
            for step in steps[source_index:index]:
                direct = step @ direct
            direct = readouts[index] @ direct
            kept = readout_map @ visible
            removed = readout_map @ hidden
            reference = norm(full)
            assert norm(full - direct) < 1e-12 * reference
            assert norm(full - kept - removed) < 1e-12 * reference
            record = {
                "reference_peak": reference,
                "visible_only_gain_at_reference_peak": norm(kept),
                "invisible_only_gain_at_reference_peak": norm(removed),
                "relative_readout_reset_error_at_reference_peak": norm(removed) / reference,
            }
        if index < len(steps):
            transfer = steps[index] @ transfer
    assert record
    return {
        **record,
        "exit_state_gain": norm(exit_state),
        "exit_readout_gain": norm(exit_readout @ exit_state),
        "post_exit_unit_full_state_readout_gain_sampled": max_readout_map,
        "post_exit_grid_peak": max_grid_gain,
    }


def evaluate(job):
    case, saved = job
    symbolic = original.symbolic_propagators()
    params = original.background_parameters(case["frw"], case["alignment"])
    params["zeta_align"] = case["alignment"]
    model = original.build_generator_series(symbolic, params, case["rows"], saved["initial_q_over_H"])
    projection = original.build_projection_series(symbolic, params, case["rows"], model["comoving_momentum"])
    flags = original.off_axis_quartet_flags(model["frozen_generators"], model["hubbles"])
    start, exit_index = np.flatnonzero(flags)[[0, -1]]
    assert (start, exit_index) == (saved["quartet_start_index"], saved["quartet_end_index"])
    peak = saved["maximum_response_record"]
    args = projection["sources"], projection["readouts"], peak["source_index"], int(exit_index), peak["observation_index"]
    assert peak["source_index"] < start and peak["observation_index"] > exit_index
    substeps = saved["effective_midpoint_substeps"]
    coarse, fine = [
        measure(original.interval_steps(model["exact_generators"], model["times"], resolution), *args)
        for resolution in (substeps // 2, substeps)
    ]
    expected = saved["maximum_gauge_projected_matter_response"]
    assert abs(fine["reference_peak"] / expected - 1) < 1e-10
    assert abs(fine["post_exit_grid_peak"] / expected - 1) < 1e-10
    assert fine["post_exit_grid_peak"] <= fine["exit_state_gain"] * fine["post_exit_unit_full_state_readout_gain_sampled"]
    changes = {key: abs(coarse[key] / value - 1) for key, value in fine.items()}
    assert max(changes.values()) < 5e-4, (case["name"], changes)
    return {"case": case["name"], "exit_index": int(exit_index), "fine": fine, "coarse_to_fine": changes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--out", type=Path)
    action.add_argument("--replay", type=Path)
    args = parser.parse_args()
    for path, expected in PINS.items():
        assert hashlib.sha256((BASE / path).read_bytes()).hexdigest() == expected, path
    outputs = BASE / "outputs"
    frw, rows = original.load_inputs(
        outputs / "uvir003_frw_background_summary.json",
        outputs / "uvir003_frw_background_trajectory.csv",
    )
    saved = json.loads((outputs / "uvir003_source_observable_retarded_response_summary.json").read_bytes())
    cases = original.variation_cases(frw, rows, False)
    by_name = {case["case"]: case for case in saved["case_results"]}
    assert len(cases) == len(by_name) == 5
    with ProcessPoolExecutor(max_workers=len(cases)) as pool:
        results = list(pool.map(evaluate, [(case, by_name[case["name"]]) for case in cases]))
    body = (json.dumps({
        "cases": results,
        "input_sha256": PINS,
        "scope": "SAMPLED_ORIGINAL_LINEAR_FULL_STATE_EXIT_TRANSFER",
        "infrared_control": "OPEN",
        "review_status": "DEFERRED",
        "physics_pass": False,
        "gate_effect": "NONE",
    }, indent=2, sort_keys=True) + "\n").encode()
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=False)
        with args.out.open("xb") as stream:
            stream.write(body)
        args.out.with_suffix(".json.sha256").write_bytes(hashlib.sha256(body).hexdigest().encode() + b"\n")
    else:
        assert args.replay.read_bytes() == body
    for result in results:
        print(result["case"], result["fine"])


if __name__ == "__main__":
    main()
