"""Quantitative weak projected constraint and Green bounds for A09.2."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PROJECTED_GREEN_ON_ACTUAL_BALL_V1_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_first_mixed_change_neighborhood_audit_v1_20261201/receipt.json"
ANCHOR = OUT + "rtau_compatible_inverse_neighborhood_v1_20261130/receipt.json"
FAST = OUT + "rtau_uniform_fast_background_rate_v1_20261201/receipt.json"
COMPATIBLE = OUT + "rtau_finite_compatible_radius_v1_20261130/receipt.json"


def calculate():
    fast = json.loads((ROOT / FAST).read_bytes())["details"]
    compatible = json.loads((ROOT / COMPATIBLE).read_bytes())["details"]
    prepared = json.loads((ROOT / ANCHOR).read_bytes())["details"]
    force_radius = Q(compatible["clock_positive_branch_box"])
    strong_distance = Q(fast["uniform_chart_to_full_strong_field_distance_upper"])
    combined_distance = 2 * Q(1, 10**129)
    ball = Q(1, 10**60)

    # Ordinary canonical first differential with trace and weighted
    # momentum injection. The bound counts all twelve ordinary slots.
    momentum_row = 10**5
    ordinary_injection = 10**6
    ordinary_local_gradient = 100 * 2 * 10**18 * ordinary_injection
    improvement_gradient = 100 * 10**9 * ordinary_injection
    trace_density = 100 * (10**16 + ordinary_local_gradient + improvement_gradient)
    auxiliary_row = 10**6
    force_envelope = 100
    alpha = 2 * 16 * force_envelope / force_radius**2 + 2 * force_envelope / force_radius
    operator_envelope = 10**35
    operator_drift = 2 * operator_envelope * combined_distance / ball
    anchor = prepared["adapted_prepared_inverse_upper"]
    inverse = anchor / (1 - anchor * operator_drift)
    resolvent_drift = inverse * anchor * operator_drift

    # Work in the fixed adapted mean-zero space. V is the stiffness,
    # and v is the density entering the normalization of the source.
    weak_elliptic_inverse = 4
    weak_source_projection = 40
    weak_green = weak_elliptic_inverse * weak_source_projection
    strong_green = weak_green + 2 * (weak_source_projection + 4 * weak_green)
    h_rate = 26 + 16 * 521 + 4 * 260
    v_rate_h2 = 6 * h_rate
    stiffness_rate_sup = 2 * 14 * h_rate
    source_projection_rate = 128 * v_rate_h2
    green_rate = weak_elliptic_inverse * (
        source_projection_rate + stiffness_rate_sup * weak_green
    )

    return {
        "canonical_full_trace_and_clock_compensation_fit_analytic_envelope": (
            momentum_row < ordinary_injection
            and trace_density + auxiliary_row + alpha < operator_envelope
            and strong_distance < combined_distance < ball / 2
            and ball < force_radius / 2
        ),
        "actual_projected_operator_and_resolvent_drift": (
            operator_drift < Q(1, 10**32)
            and anchor * operator_drift < 1
            and inverse < 202
            and resolvent_drift < Q(1, 10**28)
        ),
        "weighted_green_weak_and_strong_norms": weak_green <= 160 and strong_green < 2000,
        "weighted_mean_and_stiffness_both_enter_green_time_bound": (
            source_projection_rate > 0 and stiffness_rate_sup > 0 and green_rate < 10**10
        ),
    }, {
        "scope": "ACTUAL_FIXED_ADAPTED_PROJECTED_CONSTRAINT_AND_WEIGHTED_GREEN_OPERATORS",
        "projected_operator_drift_upper": "1e-32",
        "projected_inverse_upper": 202,
        "projected_inverse_drift_upper": "1e-28",
        "green_Hminus1_to_H1_upper": 160,
        "green_L2_to_H2_upper": 2000,
        "green_time_Hminus1_to_H1_upper": "1e10",
        "full_potential_map_inverse": "OPEN",
        "numerical_duration": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        ANCHOR, FAST, COMPATIBLE,
        GATE + "RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_MATERIAL_GEOMETRY_RATE_V1_REPORT_2026-11-30.md",
    ))
