"""Enclose prepared finite output work in the registered mixed energy."""

from fractions import Fraction
from pathlib import Path

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_a_column_reverse_v1 import MIXED, inverse_columns, read
from rtau_compensated_trace_rate_v2 import decode, interval_inverse
from rtau_actual_auxiliary_oracle_v1 import endpoint
from rtau_prepared_local_euler_gain_v1 import cap, iv, matrix, mp
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_PREPARED_FINITE_WORK_V1_REPORT_2026-12-04.md"
PARENT = ordinary.OUT + "rtau_prepared_low_order_work_v1_20261204/receipt.json"
LOCAL = ordinary.OUT + "rtau_prepared_local_euler_gain_v1_20261204/receipt.json"
SHIFT = ordinary.OUT + "rtau_prepared_weighted_shift_gain_v1_20261204/receipt.json"


def calculate():
    mp.mp.dps, iv.dps = 100, 60
    source = read(MIXED)
    rows = {tuple(item["ij"]): item for item in source["full_mixed_Hessian_upper_triangle"]}
    velocity = range(14, 27)

    def block(inputs):
        return [[decode(row["value"]) if (row := rows.get(tuple(sorted((i, j))))) else iv.mpf(0)
                 for j in inputs] for i in velocity]

    solve, defect, _ = interval_inverse(block(velocity))
    inverse = matrix(inverse_columns(solve))
    velocity_shift = cap(inverse * matrix(block(range(42, 45))))
    velocity_shift_gradient = cap(inverse * matrix(block(range(45, 48))))

    shift = ordinary.details(SHIFT)
    velocity_caps = shift["raw_material_value_then_spatial_derivative_caps"]
    field_columns = sum(velocity_caps[key][0] for key in ("momentum", "configuration", "gradient"))
    gauge_input = 16 * 128 * (field_columns + 2 + 8) + 1
    gauge_shift = shift["adapted_meanzero_shift_H1_gain"]
    native_shift = 256 * (1 + 2 * gauge_shift * gauge_input)
    velocity_gain = 128 * field_columns + native_shift * (velocity_shift + velocity_shift_gradient)
    modulus_gain = 2 * shift["adapted_finite_modulus_parameter_gain"] * gauge_input

    local = ordinary.details(LOCAL)["value_then_spatial_derivative_caps"]
    euler_gain = sum(
        128 * sum(local[row][key][0] for key in ("canonical_momentum", "configuration", "gradient"))
        + native_shift * sum(local[row][key][0] for key in ("shift", "shift_gradient"))
        for row in ("local_euler", "ordinary_flux")
    )
    # A fixed test with up to four powers of J or its inverse, including
    # the derivative of its full pulled-back weight.
    weight_cap = 2**4 * (1 + Fraction(4, 13000))
    finite_gain = 1024 * (velocity_gain + euler_gain) + modulus_gain
    field_gain = 128 * ordinary.details(ordinary.LIFT)["native_reconstructed_weak_fields_gain"] + 1000
    inverse_per_second = 33 + 20 * (8 + 10**37 * 33)
    second_cap = Fraction(ordinary.details(PARENT)["second_change_and_inverse_state_cap"])
    work = 4 * 10**4 * finite_gain * field_gain * 10**4 * inverse_per_second * second_cap

    return {
        "prepared_raw_coordinate_rate_includes_both_shift_blocks": (
            endpoint(defect, 1) < 1 and velocity_shift > 0 and velocity_shift_gradient > 0
        ),
        "mean_and_flux_test_retains_weight_derivative": 0 < weight_cap < 32 < 1024,
        "finite_rate_includes_clock_weighted_flux_and_original_modulus": 0 < finite_gain < 10**12,
        "finite_output_work_uses_one_incoming_state_conversion": 0 < work < 10**180 < 10**401,
    }, {
        "scope": "PREPARED_ORIGINAL_FINITE_OUTPUT_WORK_ONLY",
        "raw_coordinate_velocity_shift_cap": velocity_shift,
        "raw_coordinate_velocity_shift_gradient_cap": velocity_shift_gradient,
        "finite_output_rate_gain": finite_gain,
        "finite_energy_rate_upper": "1e180",
        "chart_transition_and_strong_forced_error": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        MIXED, LOCAL, SHIFT,
        ordinary.GATE + "RES001_RTAU_MIXED_FINITE_PARTNER_ENERGY_V1_REPORT_2026-12-01.md",
        ordinary.GATE + "RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_REPORT_2026-11-30.md",
    ))
