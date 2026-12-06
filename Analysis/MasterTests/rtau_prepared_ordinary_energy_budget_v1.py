"""Compose one actual prepared ordinary work coefficient in the mixed energy."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_ORDINARY_ENERGY_BUDGET_V1_REPORT_2026-12-04.md"
PARENT = OUT + "rtau_prepared_mixed_inverse_gain_v1_20261204/receipt.json"
LIFT = OUT + "rtau_prepared_weak_lift_gain_v1_20261204/receipt.json"
SOURCE = OUT + "rtau_prepared_static_ordinary_work_v1_20261204/receipt.json"
FIRST = OUT + "rtau_first_mixed_change_neighborhood_v1_20261201/receipt.json"
SECOND = OUT + "rtau_second_change_on_actual_ball_v2_20261201/receipt.json"


def details(path):
    return json.loads((ROOT/path).read_bytes())["details"]


def calculate():
    field_gain = 128*details(LIFT)["native_reconstructed_weak_fields_gain"]+1000
    source_gain = 16*128*4*details(SOURCE)["raw_ordinary_static_source_gain"]*field_gain*10**4
    first = details(FIRST)
    second = Q(details(SECOND)["change_and_inverse_mixed_norm_upper"])
    inverse = Q(details(PARENT)["prepared_incoming_mixed_inverse_upper"])
    converted_work = 2*(10**4)*(2*10**4)*Q(first["first_change_mixed_norm_upper"])*source_gain
    work = converted_work*second*inverse
    # The inverse proof uses the second norm once. Verify its rounded linear bound.
    inverse_without_second = 33+20*(8+10**37*33)
    quadratic_cap = converted_work*(inverse/second)
    return {
        "prepared_static_ordinary_contribution_enclosed_in_common_energy": (
            10**429 < work < 10**430
        ),
        "inverse_bound_is_linear_in_the_second_change_cap_at_fixed_affine_gain": (
            inverse_without_second < inverse/second and second == 10**174
        ),
        "both_transfers_are_needed_and_isolated_threshold_is_quantified": (
            quadratic_cap < 10**82 and quadratic_cap*10**318 < 10**401 < work
        ),
    }, {
        "scope": "PREPARED_STATIC_MOMENTUM_SOURCE_IN_MIXED_ENERGY",
        "prepared_ordinary_momentum_work_upper": "1e430",
        "first_slab_sufficient_rate": "1e401",
        "sufficient_second_change_bound_for_this_term": "1e159",
        "common_domain_total_rate_and_chart_transition": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        LIFT, SOURCE, FIRST, SECOND,
        GATE + "RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_PREPARED_MIXED_INVERSE_GAIN_V1_REPORT_2026-12-04.md",
    ))
