"""Resolve the full spatial momentum potential inverse on the compatible ball."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_projected_green_on_actual_ball_audit_v1_20261201/receipt.json"
PREPARED = OUT + "rtau_moving_potential_inverse_v1_20261130/receipt.json"
FAST = OUT + "rtau_uniform_fast_background_rate_v1_20261201/receipt.json"
COMPATIBLE = OUT + "rtau_finite_compatible_radius_v1_20261130/receipt.json"


def calculate():
    prepared = json.loads((ROOT / PREPARED).read_bytes())["details"]
    fast = json.loads((ROOT / FAST).read_bytes())["details"]
    compatible = json.loads((ROOT / COMPATIBLE).read_bytes())["details"]
    strong_drift = Q(fast["uniform_chart_to_full_strong_field_distance_upper"])

    # The H1 drift needs at most two derivatives of the implicit rate
    # composition. Use separate fixed tensor and scalar pullback factors.
    clock_input_radius = Q(compatible["clock_input_radius"])
    clock_second = 10**4 * (8 / clock_input_radius)**2
    clock_h1_drift = 32 * 8 * (1 + 200)**3 * clock_second * strong_drift
    input_drift = 128 * (strong_drift + clock_h1_drift)
    ball = Q(1, 10**60)

    # Bounds on the actual unprojected weak maps, followed by the
    # prepared projected inverse in the same original periodic space.
    trace_injection = 10**6
    direct_momentum = 10**9
    material_variation = 128 * (1 + 2 * 10**23) * (trace_injection + direct_momentum)
    log_rate_variation = 10**6 * material_variation
    constraint = 10**42
    source = 10**14
    weak_flux_and_local = 10**51
    green = 10**5
    lift_leg = 10**60
    envelope_suffices = green * weak_flux_and_local + 10**8 < lift_leg

    delta_constraint = 2 * constraint * input_drift / ball
    delta_source = 2 * source * input_drift / ball
    delta_lift = 2 * lift_leg * input_drift / ball
    anchor_inverse = Q(prepared["prepared_projected_block_inverse_strict_upper"])
    inverse = anchor_inverse / (1 - anchor_inverse * delta_constraint)
    inverse_drift = inverse * anchor_inverse * delta_constraint
    combined_drift = (
        delta_lift + delta_lift * inverse * source
        + lift_leg * inverse_drift * source + lift_leg * anchor_inverse * delta_source
    )
    anchor_correction = Q(prepared["ambient_combined_correction_fraction"])
    correction = anchor_correction + combined_drift
    inverse_potential = 1 / (1 - correction)

    return {
        "original_coordinate_input_drift_uses_implicit_clock_H1_composition": (
            input_drift < Q(1, 10**225) and input_drift < ball / 2
        ),
        "both_projected_lift_legs_fit_the_weak_flux_and_green_envelopes": (
            material_variation < 10**35 and log_rate_variation < 10**41
            and envelope_suffices and direct_momentum < source
        ),
        "raw_projected_trace_clock_inverse_has_a_uniform_margin": (
            anchor_inverse == 50 and delta_constraint < Q(1, 10**122)
            and inverse < 51 and inverse_drift < Q(1, 10**118)
        ),
        "direct_source_output_and_resolvent_drift_all_fit_the_margin": (
            anchor_correction < Q(38, 1000) and combined_drift < Q(1, 10**42)
            and correction < Q(39, 1000)
        ),
        "total_potential_inverse_bound_in_raw_and_transported_norm": (
            inverse_potential < Q(21, 20) and 4 * inverse_potential < 5
            and 1 + correction < Q(21, 20)
        ),
    }, {
        "scope": "FULL_SPATIAL_MOMENTUM_POTENTIAL_WITH_HELD_ORDINARY_AND_FINITE_PARTNERS",
        "original_projected_inverse_upper": 51,
        "potential_correction_drift_upper": "1e-42",
        "original_potential_correction_upper": "0.039",
        "original_potential_inverse_upper": "1.05",
        "transported_potential_inverse_upper": 5,
        "second_change_energy_and_numerical_duration": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        PREPARED, FAST, COMPATIBLE,
        GATE + "RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_COMBINED_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_PROJECTED_GREEN_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_REPORT_2026-12-01.md",
    ))
