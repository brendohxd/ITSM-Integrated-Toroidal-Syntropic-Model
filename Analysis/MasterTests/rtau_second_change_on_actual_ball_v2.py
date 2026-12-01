"""Numerical majorants for the actual second R-tau periodic change."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_SECOND_CHANGE_ON_ACTUAL_BALL_V1_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_full_potential_on_actual_ball_audit_v1_20261201/receipt.json"
FIRST = OUT + "rtau_first_mixed_change_neighborhood_v1_20261201/receipt.json"
FAST = OUT + "rtau_uniform_fast_background_rate_v1_20261201/receipt.json"
WARD = OUT + "rtau_ordinary_ward_neighborhood_v1_20261201/receipt.json"
GRAPH = OUT + "rtau_reciprocal_graph_numerical_rate_v1_20261201/receipt.json"


def calculate():
    fast = json.loads((ROOT / FAST).read_bytes())["details"]
    first = json.loads((ROOT / FIRST).read_bytes())["details"]
    ward = json.loads((ROOT / WARD).read_bytes())["details"]
    radius = Q(1, 10**61)
    ordinary_symbol = 10**69
    cross_coeff = 10**21
    ordinary_local_reverse = 10**40
    fast_symbol, fast_inverse = 32, 32
    local_envelope = fast_inverse * (
        cross_coeff * (ordinary_symbol + 4) + ordinary_local_reverse
    )
    gradient_envelope = fast_inverse * (
        fast_symbol * 2 * cross_coeff * 10**60 + 100 * fast_symbol * cross_coeff
    )
    regular = 10**96
    rough = 10**34
    fields_h2 = 10**4
    fields_time_h1 = 10**8
    z_time_h1 = fast["auxiliary_time_rate_H1_upper"]
    time_from_actual_rates = 2 * 10**6 + 12 * 30000 + 21 + z_time_h1

    # Chain bounds for C0 + C1 D u and R D Z. The matrix norms count
    # the coefficient collection in the Frobenius sum norm.
    regular_first = 2 * regular / radius
    rough_first = 2 * rough / radius
    rough_second = 16 * rough / radius**2
    ks_space = 32 * (
        regular * (1 + 2 * fields_h2)
        + regular_first * (fields_h2 + 2 * fields_h2**2)
    )
    ks_time = 32 * fields_time_h1 * (
        regular + regular_first * (1 + 2 * fields_h2)
    )
    rough_h2 = 32 * (
        rough + rough_first * 2 * fields_h2 + rough_second * 2 * fields_h2**2
    )
    kr_space = 16 * rough_h2
    kr_time = 32 * (rough_first * fields_time_h1 + rough * z_time_h1)
    ks, kst, kr, krt = 10**171, 10**174, 10**172, 10**108

    # Universal dyadic band bounds for the existing 2/3 split.
    overlap_sqrt, coefficient_embed = 2, 2
    band_l2 = overlap_sqrt * coefficient_embed
    band_hminus1 = band_l2 * 3 * Q(8, 7)
    rate_norm = overlap_sqrt * 3 * 2 * 2
    middle = overlap_sqrt * 3 * 8 * 64
    high = 6 * 19 * 2
    spatial_tail = 1 + middle + high

    u_h2 = 2 * (2 * ks + band_l2 * kr)
    change = 10**174
    u_time = 4 * kst + 32 * krt
    u_weak = 2 * (16 * ks + 16 * kr)
    ordinary_h1 = 10**137
    ordinary_spatial = 32 * (ordinary_symbol + 2 * ordinary_symbol / radius * fields_h2 + 521)
    fast_h1 = 10**80
    second_spatial = (
        u_weak * (16 * ordinary_h1) + 16 * fast_h1 * u_h2
        + 16 * fast_h1 * (2 * ks + 4096 * kr)
    )
    energy_gain = 2 * 10**8

    return {
        "exact_reverse_rows_fit_regular_and_rough_analytic_envelopes": (
            local_envelope < regular and gradient_envelope < regular
            and fast_inverse * 10**28 < rough
            and Q(first["adapted_cross_matrix_operator_upper"]) == Q(1, 4)
        ),
        "actual_spatial_and_time_coefficients_use_available_background_orders": (
            time_from_actual_rates < fields_time_h1 and ks_space < ks
            and ks_time < kst and kr_space < kr and kr_time < krt
            and ordinary_spatial < ordinary_h1
        ),
        "fixed_band_split_controls_the_rate_and_retains_the_spatial_tail": (
            band_l2 <= 4 and band_hminus1 < 16 and rate_norm < 32 and spatial_tail < 4096
        ),
        "triangular_change_inverse_and_spatial_and_time_work_have_uniform_caps": (
            1 + u_h2 < change and u_time < 10**176 and second_spatial < 10**318
            and energy_gain * u_time < 10**185 and energy_gain * second_spatial < 10**327
            and Q(ward["ordinary_adapted_energy_norm_lower"]) == Q(1, 10**8)
            and Q(ward["ordinary_adapted_energy_norm_upper"]) == 10**8
        ),
    }, {
        "scope": "ACTUAL_ADAPTED_SECOND_PERIODIC_CHANGE_AND_ISOLATED_CONJUGATION_WORK",
        "change_and_inverse_mixed_norm_upper": "1e174",
        "time_term_mixed_norm_upper": "1e176",
        "isolated_spatial_remainder_mixed_norm_upper": "1e318",
        "time_term_relative_energy_rate_upper": "1e185",
        "spatial_remainder_relative_energy_rate_upper": "1e327",
        "other_mixed_generator_remainder_and_numerical_duration": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        FIRST, FAST, WARD, GRAPH,
        GATE + "RES001_RTAU_FREQUENCY_SPLIT_SECOND_CHANGE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_FIRST_MIXED_CHANGE_NEIGHBORHOOD_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_REPORT_2026-12-01.md",
    ))
