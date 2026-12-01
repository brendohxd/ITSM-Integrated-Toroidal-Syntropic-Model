"""Numerical transfer bounds for the full weighted first-force potential."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_first_change_remainder_on_actual_ball_audit_v1_20261201/receipt.json"
FAST = OUT + "rtau_uniform_fast_background_rate_v1_20261201/receipt.json"
GREEN = OUT + "rtau_projected_green_on_actual_ball_v1_20261201/receipt.json"
COMPAT = OUT + "rtau_finite_compatible_radius_v1_20261130/receipt.json"


def calculate():
    fast = json.loads((ROOT / FAST).read_bytes())["details"]
    green = json.loads((ROOT / GREEN).read_bytes())["details"]
    compat = json.loads((ROOT / COMPAT).read_bytes())["details"]
    volume_hessian, point_inverse = 48 * 10**6, 64
    inverse_at_anchor = 12 * 16 * (
        point_inverse + 2 * point_inverse**2 * (2 * volume_hessian)
        + 2 * point_inverse**3 * (2 * volume_hessian)**2
        + point_inverse**2 * 12 * volume_hessian
    )
    inverse_h2 = 10**26
    field_rate = 12 * 30000
    momentum_rate = 12 * 10**62
    hessian_and_affine_rate = 16 * 10**14 * 2 * field_rate
    normalized_time = 16 * inverse_h2 * (
        momentum_rate + hessian_and_affine_rate * (1 + 12 * 9)
    )
    material_time = 16 * (2 * normalized_time + 10**20 * (1 + 12 * 9))
    jet_rate = material_time + momentum_rate + 2 * field_rate + 2 * 10**6 + 2 * (
        fast["clock_configuration_time_rate_H3_upper"]
        + fast["auxiliary_time_rate_H1_upper"]
    ) + fast["clock_momentum_time_rate_H1_upper"]

    radius = Q(1, 10**61)
    force_branch = Q(compat["clock_positive_branch_box"])
    local_envelope = 10**45
    fields_h2 = 10**4
    fields_time_h1 = 10**100
    coefficient = 10**280
    first, second = 2 * local_envelope / radius, 16 * local_envelope / radius**2
    spatial = 32 * (local_envelope + first * 2 * fields_h2 + second * 2 * fields_h2**2)
    rate = 32 * (first + second * 2 * fields_h2) * fields_time_h1

    # Both maps use the same exact coefficient operator, on different
    # Sobolev spaces. The scalar prefactors bound the product sums.
    ordinary_velocity_tail = 128 * coefficient**2
    auxiliary_kinematic_rate = 1024 * coefficient**4
    flux = 4096 * (coefficient**5 + coefficient**3 * ordinary_velocity_tail)
    local = 4096 * (
        coefficient**3 * auxiliary_kinematic_rate + coefficient**5
    )
    clock_lift = 4096 * coefficient**5
    source = 128 * (clock_lift + local + coefficient * flux)
    source_cap = coefficient**11

    green_weak = 3 * green["green_Hminus1_to_H1_upper"]
    green_strong = 3 * green["green_L2_to_H2_upper"]
    green_rate = 3 * Q(green["green_time_Hminus1_to_H1_upper"])
    potential = green_strong * source_cap
    potential_rate_coefficient = (green_rate + green_weak) * source_cap
    potential_rate_slots = green_weak * source_cap
    potential_cap = coefficient**12
    force_row = 128 * potential_cap * (1 + coefficient**5)

    return {
        "canonical_material_time_rate_uses_original_affine_lapse_and_momentum_caps": (
            2 * inverse_at_anchor < inverse_h2 and material_time < 10**96
            and jet_rate < fields_time_h1
        ),
        "continued_force_and_geometry_coefficients_cover_spatial_and_rate_orders": (
            radius < force_branch / 2
            and 16 * 100 / force_branch**2 < local_envelope
            and spatial < coefficient and rate < coefficient
        ),
        "spatial_coefficient_rate_and_weak_slot_maps_fit_same_transfer_cap": (
            ordinary_velocity_tail < coefficient**3 and auxiliary_kinematic_rate < coefficient**5
            and flux < coefficient**8 and local < coefficient**9
            and clock_lift < coefficient**6 and source < source_cap
        ),
        "weighted_green_rate_and_transport_of_the_original_mean_are_included": (
            potential < potential_cap
            and potential_rate_coefficient < potential_cap
            and potential_rate_slots < potential_cap and force_row < coefficient**18
        ),
    }, {
        "scope": "ACTUAL_BACKGROUND_AND_WEIGHTED_POTENTIAL_TRANSFER_ON_RECONSTRUCTED_SLOTS",
        "actual_material_metric_and_ordinary_rate_time_H1_upper": "1e96",
        "source_spatial_and_weak_rate_transfer_upper": "1e3080",
        "potential_and_rate_transfer_upper": "1e3360",
        "extra_force_row_transfer_upper": "1e5040",
        "rates_of_reconstructed_slots_in_physical_tangent_norm": "OPEN",
        "numerical_duration": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        FAST, GREEN, COMPAT,
        GATE + "RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_AUXILIARY_CLOCK_LIFT_V1_REPORT_2026-11-29.md",
        GATE + "RES001_RTAU_MATERIAL_GEOMETRY_RATE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_REPORT_2026-12-01.md",
    ))
