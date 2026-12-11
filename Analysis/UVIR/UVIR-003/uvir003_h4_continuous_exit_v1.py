"""Enclose the baseline H4 transfer for the recorded coefficient interpolant."""

import argparse
import hashlib
import json
import math
from pathlib import Path

from mpmath import iv
import numpy as np

import uvir003_source_observable_retarded_response as original


BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[2]
PINS = ROOT / "Theory/Gates/UVIR-003/UVIR003_H4_CONTINUOUS_EXIT_V1_INPUTS_2026-12-06.json"


def matrix(values):
    return iv.matrix([[iv.mpf(float(x)) for x in row] for row in values])


def row_sum_norm(values):
    return max(sum(abs(values[i, j]) for j in range(values.cols)).b for i in range(values.rows))


def frobenius(values):
    return iv.sqrt(sum(values[i, j]**2 for i in range(values.rows) for j in range(values.cols)))


def readout_norm(values):
    gram = values * values.T
    first, second = (sum(values[i, j]**2 for j in range(values.cols)) for i in range(2))
    return iv.sqrt((first + second + iv.sqrt((first - second)**2 + 4 * gram[0, 1]**2)) / 2)


def bounds(value):
    return [math.nextafter(float(value.a), -math.inf), math.nextafter(float(value.b), math.inf)]


def segment(a0, a1, c0, c1, duration, entering, order):
    """Taylor recurrence on the normalized cell [0,1] with a Cauchy remainder."""
    constant = duration * a0
    slope = duration * (a1 - a0)
    readout_slope = c1 - c0
    two_back = iv.eye(a0.rows)
    previous = constant
    endpoint = two_back + previous
    variation = frobenius((c0 * previous + readout_slope) * entering).b
    for index in range(2, order + 1):
        coefficient = (constant * previous + slope * two_back) / index
        variation += frobenius((c0 * coefficient + readout_slope * previous) * entering).b
        endpoint += coefficient
        two_back, previous = previous, coefficient
    variation += frobenius(readout_slope * previous * entering).b

    # Each disk gives a valid Cauchy bound. Use the tightest enclosure.
    constant_norm, slope_norm = row_sum_norm(constant), row_sum_norm(slope)
    def remainder(radius):
        cauchy = iv.exp(radius * constant_norm + radius**2 * slope_norm / 2)
        return (cauchy * radius**(-order - 1) / (1 - 1 / radius)).b

    tail = min(remainder(iv.mpf(radius)) for radius in (4, 8, 16, 32))
    tail_matrix = iv.matrix([[iv.mpf([-tail, tail])] * a0.cols for _ in range(a0.rows)])
    c_norm = max(frobenius(c0).b, frobenius(c1).b)
    tail_output = c_norm * frobenius(tail_matrix).b * frobenius(entering).b
    left_norm = readout_norm(c0 * entering).b
    upper = (left_norm + variation + tail_output).b
    enclosed_step = endpoint + tail_matrix
    propagated = enclosed_step * entering

    # Independent interior bound from the interpolation error of the endpoint chord.
    a_norm = max(frobenius(duration * a0).b, frobenius(duration * a1).b)
    second_derivative = (
        2 * frobenius(readout_slope).b * a_norm + c_norm * (frobenius(slope).b + a_norm**2)
    ) * iv.exp(a_norm) * frobenius(entering).b
    chord_bound = (max(left_norm, readout_norm(c1 * propagated).b) + second_derivative / 8).b
    return enclosed_step, upper, chord_bound, tail


def calculate():
    frozen = json.loads(PINS.read_bytes())
    for name, digest in frozen["inputs"].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    out = BASE / "outputs"
    frw, rows = original.load_inputs(out / "uvir003_frw_background_summary.json",
                                     out / "uvir003_frw_background_trajectory.csv")
    reference = json.loads((out / "h4_exit_state_v1_20261206/receipt.json").read_bytes())["cases"][0]
    assert reference["case"] == "baseline"
    start = reference["exit_index"]
    assert [rows[start]["t"], rows[-1]["t"]] == frozen["interval"]
    params = original.background_parameters(frw, 1.0)
    params["zeta_align"] = 1.0
    symbolic = original.symbolic_propagators()
    series = original.build_generator_series(symbolic, params, rows, 0.01)
    projection = original.build_projection_series(symbolic, params, rows, series["comoving_momentum"])
    generators = series["exact_generators"][start:]
    readouts = projection["readouts"][start:]
    times = series["times"][start:]

    dim = generators[0].shape[0]
    assert dim == 6 and readouts[0].shape == (2, 6)
    subdivisions = 4
    grid = np.arange(subdivisions) / subdivisions
    refined_generators = [a + fraction * (b - a)
                          for a, b in zip(generators[:-1], generators[1:], strict=True)
                          for fraction in grid] + [generators[-1]]
    refined_times = np.array([a + fraction * (b - a) for a, b in zip(times[:-1], times[1:], strict=True)
                              for fraction in grid] + [times[-1]])
    midpoint_steps = original.interval_steps(refined_generators, refined_times, 32 // subdivisions)
    midpoint = np.eye(dim)
    midpoint_peak = 1.0
    maximum_midpoint_difference = iv.mpf(0)
    maximum_row_width = iv.mpf(0)
    maximum_tail = iv.mpf(0)
    upper = iv.mpf(0)
    chord_upper = iv.mpf(0)
    endpoint_peak_lower = iv.mpf(0)
    reference_basis = iv.eye(dim)
    relative_transfer = iv.eye(dim)
    order = 86
    iv.dps = 110
    for subindex, step in enumerate(midpoint_steps):
        index, part = divmod(subindex, subdivisions)
        first_readout, second_readout = matrix(readouts[index]), matrix(readouts[index + 1])
        first_rate, second_rate = matrix(generators[index]), matrix(generators[index + 1])
        c_increment = (second_readout - first_readout) / subdivisions
        a_increment = (second_rate - first_rate) / subdivisions
        first = first_readout + part * c_increment
        second = first_readout + (part + 1) * c_increment
        a0 = first_rate + part * a_increment
        a1 = first_rate + (part + 1) * a_increment
        duration = (iv.mpf(str(times[index + 1])) - iv.mpf(str(times[index]))) / subdivisions
        entering = reference_basis * relative_transfer
        enclosed_step, local_upper, local_chord_upper, tail = segment(
            a0, a1, first, second, duration, entering, order,
        )
        midpoint = step @ midpoint
        next_basis = matrix(midpoint)
        # The reference matrices are arbitrary exact binary64 constants here.
        # Their inverses are enclosed and the conjugation is an exact identity.
        relative_step = iv.inverse(next_basis) * enclosed_step * reference_basis
        relative_transfer = relative_step * relative_transfer
        propagated = next_basis * relative_transfer
        reference_basis = next_basis
        target = second * propagated
        endpoint_peak_lower = max(endpoint_peak_lower, readout_norm(target).a)
        upper = max(upper, local_upper)
        chord_upper = max(chord_upper, local_chord_upper)
        maximum_tail = max(maximum_tail, tail)
        maximum_row_width = max(maximum_row_width, max(item.delta.b for item in propagated))
        midpoint_target = (readouts[index] + (part + 1) / subdivisions * (readouts[index + 1] - readouts[index])) @ midpoint
        if part + 1 == subdivisions:
            midpoint_peak = max(midpoint_peak, float(np.linalg.norm(midpoint_target, ord=2)))
        maximum_midpoint_difference = max(
            maximum_midpoint_difference,
            frobenius(target - matrix(midpoint_target)).b,
        )
    assert abs(midpoint_peak - reference["fine"]["post_exit_unit_full_state_readout_gain_sampled"]) < 1e-10
    assert endpoint_peak_lower <= min(upper, chord_upper)
    assert maximum_row_width < iv.mpf("1e-12"), bounds(maximum_row_width)
    assert maximum_midpoint_difference < iv.mpf("1e-4")
    return {
        "scope": "CONDITIONAL_PIECEWISE_AFFINE_GENERATOR_AND_READOUT",
        "interval": frozen["interval"], "number_of_cells": len(midpoint_steps),
        "subdivisions_per_original_cell": subdivisions, "taylor_order": order,
        "frozen_input_manifest_sha256": hashlib.sha256(PINS.read_bytes()).hexdigest(),
        "continuous_operator_upper": bounds(min(upper, chord_upper))[1],
        "taylor_interior_upper": bounds(upper)[1],
        "endpoint_chord_interior_upper": bounds(chord_upper)[1],
        "sampled_peak_lower": bounds(endpoint_peak_lower)[0],
        "maximum_transfer_enclosure_entry_width": bounds(maximum_row_width)[1],
        "maximum_local_taylor_tail_row_sum_bound": bounds(maximum_tail)[1],
        "maximum_sampled_midpoint_readout_difference": bounds(maximum_midpoint_difference)[1],
        "midpoint_peak": midpoint_peak,
        "inherited_exit_norm_from_prior_midpoint_diagnostic": reference["fine"]["exit_state_gain"],
        "physical_coefficient_and_normalization_error": "NOT_ENCLOSED",
        "physical_incoming_amplitude": "NOT_IDENTIFIED",
        "review_status": "DEFERRED", "physics_pass": False, "gate_effect": "NONE",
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
    print(json.dumps(result, sort_keys=True))
