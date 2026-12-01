"""Outward fixed-chart residence obstruction for the actual R-tau flow."""

from fractions import Fraction as Q
from pathlib import Path
import json

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_FIXED_BALL_CLOCK_EXIT_V1_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_mixed_finite_partner_energy_audit_v1_20261201/receipt.json"
COMPAT = OUT + "rtau_finite_compatible_radius_v1_20261130/receipt.json"
FAST = OUT + "rtau_uniform_fast_background_rate_v1_20261201/receipt.json"


def calculate():
    compatible = json.loads((ROOT / COMPAT).read_bytes())["details"]
    fast = json.loads((ROOT / FAST).read_bytes())["details"]
    radius = Q(compatible["independent_compatible_kernel_radius"])
    movement = Q(fast["uniform_chart_to_full_strong_field_distance_upper"])
    clock_anchor = (Q(1, 5) - Q(1, 47000) - Q(1, 10**6)) / Q("1.01")
    proper = clock_anchor - 2 * Q("1e-129")
    slope = Q("1.001") * (Q(1, 29000) + Q(2, 31000)) + 2 * movement
    shift = 2 * fast["shift_H3_component_upper"]
    clock_rate = Q("0.99") * proper - shift * slope
    lower_rate = Q(1, 12)
    maximum_residence = 2 * radius / lower_rate
    target = Q(1, 20)
    return {
        "original_clock_and_fixed_coordinate_slope_bounds_hold_with_shift": (
            proper > Q(19, 100) and slope < Q(1, 10000) and shift == 1042
            and clock_rate > lower_rate
        ),
        "original_fixed_weighted_mean_rate_has_positive_margin": (
            lower_rate > 0 and Q("0.99") * proper > shift * slope
        ),
        "certified_mean_width_excludes_target_residence_in_this_fixed_ball": (
            maximum_residence == Q("2.4e-440") and lower_rate * target > 2 * radius
        ),
    }, {
        "scope": "UPPER_RESIDENCE_BOUND_IN_CURRENT_FIXED_CERTIFIED_CHART_ONLY",
        "original_weighted_clock_mean_rate_strict_lower": "1/12",
        "original_weighted_clock_mean_displacement_upper": "2e-441",
        "residence_upper_from_exact_prepared_root": "2.4e-440",
        "physical_time_window_and_coupling_error": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        COMPAT, FAST,
        GATE + "RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_UNIFORM_FAST_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_FINITE_COMPATIBLE_RADIUS_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_PLANAR_LOCAL_EXISTENCE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_FULL_SCHUR_ORDINARY_ENERGY_V1_REPORT_2026-11-30.md",
    ))
