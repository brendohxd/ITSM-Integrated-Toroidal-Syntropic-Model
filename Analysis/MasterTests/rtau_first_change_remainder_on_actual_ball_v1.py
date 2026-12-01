"""Exact majorants for the first periodic commutator on the mixed norm."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_FIRST_CHANGE_REMAINDER_ON_ACTUAL_BALL_V1_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_second_change_on_actual_ball_audit_v2_20261201/receipt.json"
FIRST = OUT + "rtau_first_mixed_change_neighborhood_v1_20261201/receipt.json"
SECOND = OUT + "rtau_second_change_on_actual_ball_v2_20261201/receipt.json"


def spatial_h2(envelope, radius, field_norm):
    return 32 * envelope * (1 + 4 * field_norm / radius + 32 * field_norm**2 / radius**2)


def calculate():
    first = json.loads((ROOT / FIRST).read_bytes())["details"]
    second = json.loads((ROOT / SECOND).read_bytes())["details"]
    cross = Q(first["first_change_coefficient_H2_upper"])
    first_time = Q(first["first_change_time_derivative_mixed_norm_upper"])
    first_inverse = first["first_change_mixed_inverse_upper"]
    second_inverse = Q(second["change_and_inverse_mixed_norm_upper"])
    energy_gain = 2 * 10**8

    radius = Q(1, 10**61)
    fields_h2 = 10**4
    product = 16
    fast_order_two, ordinary_order_one = 10**140, 10**206
    fast_order_one = 10**147
    fast_a = spatial_h2(32, radius, fields_h2)
    ordinary_b = spatial_h2(10**69, radius, fields_h2) + 32 * 521
    # DV/V and the fixed slot factors are bounded in the geometric
    # multiplier norm before applying the large A_f coefficient cap.
    fast_b = spatial_h2(4, radius, fields_h2) + 32 * 521 + product * 10**4 * fast_order_two
    diag_b = ordinary_order_one + fast_order_one
    cross_b = 2 * product * fast_order_two * cross
    full_b = 10**296
    f_term = product * cross * fast_order_two
    h_term = product * cross * full_b
    # The local reverse coefficient remains explicitly isolated.
    reverse_local = product * cross * (fast_order_two + diag_b)
    reverse_canonical = reverse_local + product * fast_order_two * (10**171 + 10**172)
    # F'' only has an ordinary output. H' is an H1 multiplier, so the
    # first primitive gains the full derivative for all fast outputs.
    principal_bounded = 64 * (f_term + h_term + reverse_local)
    smoothing_inverse_gap = 2 * Q(first["adapted_cross_matrix_operator_upper"]) * first_inverse
    reverse_commutator = 2 * product * reverse_canonical
    fixed_first = (
        first_inverse * (principal_bounded + reverse_commutator + first_time)
        + product * reverse_local * smoothing_inverse_gap
    )
    fixed_second = second_inverse**2 * fixed_first
    second_isolated = (
        Q(second["time_term_mixed_norm_upper"])
        + Q(second["isolated_spatial_remainder_mixed_norm_upper"])
    )
    source_amplification = Q(first["first_change_mixed_norm_upper"]) * first_inverse * second_inverse**2

    return {
        "ordinary_reciprocal_and_cross_symbol_fit_periodic_multiplier_caps": (
            fast_a < fast_order_two and ordinary_b < ordinary_order_one
            and fast_b < fast_order_one and diag_b + cross_b < full_b
        ),
        "ordinary_second_derivative_product_and_full_first_derivative_product_fit_caps": (
            f_term < 10**292 and h_term < 10**448 and reverse_local < 10**359
        ),
        "first_change_smoothing_inverse_and_bounded_rows_have_uniform_cap": (
            smoothing_inverse_gap <= 1 and fixed_first < 10**452
        ),
        "second_change_composes_known_work_and_keeps_unestimated_source_explicit": (
            fixed_second + second_isolated < 10**800
            and source_amplification <= 3 * 10**348
            and energy_gain * (fixed_second + second_isolated) < 10**809
        ),
    }, {
        "scope": "PRINCIPAL_PERIODIC_AND_REVERSE_MULTIPLIER_WORK_ON_FIXED_ADAPTED_COMPATIBLE_BALL",
        "first_change_bounded_remainder_upper": "1e452",
        "both_changes_known_remainder_upper": "1e800",
        "remaining_original_source_norm_amplification_upper": "3e348",
        "both_changes_known_relative_energy_rate_upper": "1e809",
        "transported_fast_domain": "H3_AFTER_FIRST_CHANGE_H2_SUFFICIENT_BEFORE_WITH_COMPENSATION",
        "original_reconstructed_source_norm_and_numerical_duration": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        FIRST, SECOND,
        GATE + "RES001_RTAU_PERIODIC_PRINCIPAL_COMPOSITION_V2_REPORT_2026-11-04.md",
        GATE + "RES001_RTAU_FIRST_MIXED_CHANGE_NEIGHBORHOOD_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_SECOND_CHANGE_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_FULL_MIXED_TANGENT_V1_REPORT_2026-11-30.md",
    ))
