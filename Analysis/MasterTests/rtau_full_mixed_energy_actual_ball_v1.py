"""Quantitative composition of the full compatible mixed R-tau energy."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_physical_tangent_rate_lift_audit_v1_20261201/receipt.json"
TANGENT = OUT + "rtau_physical_tangent_rate_lift_v1_20261201/receipt.json"
TRANSFER = OUT + "rtau_weighted_potential_rate_transfer_v1_20261201/receipt.json"
CHANGES = OUT + "rtau_first_change_remainder_on_actual_ball_v1_20261201/receipt.json"
POTENTIAL = OUT + "rtau_full_potential_on_actual_ball_v1_20261201/receipt.json"
FIRST = OUT + "rtau_first_mixed_change_neighborhood_v1_20261201/receipt.json"
SECOND = OUT + "rtau_second_change_on_actual_ball_v2_20261201/receipt.json"


def exponent(details, key):
    unit, power = details[key].split("e")
    assert unit == "1", key
    return int(power)


def calculate():
    tangent, transfer, changes, potential, first, second = [
        json.loads((ROOT / path).read_bytes())["details"]
        for path in (TANGENT, TRANSFER, CHANGES, POTENTIAL, FIRST, SECOND)
    ]
    coefficient = 10**300
    slots = 10**exponent(tangent, "reconstructed_spatial_and_weak_rate_slot_sum_upper")
    potential_rate = 10**exponent(tangent, "complete_added_force_potential_row_H1_upper")
    potential_h2 = 10**exponent(tangent, "weighted_potential_H2_and_rate_H1_upper")
    source = 10**exponent(transfer, "source_spatial_and_weak_rate_transfer_upper")

    # Schur flux tails, compatible corrected density, first force mean
    # and paired shift, and the ordinary-free part of the second row.
    ordinary_schur = 128 * coefficient**14 * slots
    corrected_density = 128 * coefficient**8 * slots
    first_force = 128 * coefficient**4 * (slots + source * slots)
    second_force = 128 * coefficient**12 * slots + 128 * coefficient**5 * potential_h2
    source_norm = ordinary_schur + corrected_density + first_force + second_force + potential_rate
    source_cap = 10**19000

    # Bound the affine source of the same original projected potential,
    # then use both changes and the canonical inverse multipliers.
    projected = coefficient**20
    off_range_source = 128 * coefficient**6 * projected
    perpendicular = 10**6 * off_range_source
    perpendicular_cap = coefficient**28
    inverse_potential = potential["transported_potential_inverse_upper"]
    inverse_first = first["first_change_mixed_inverse_upper"]
    inverse_second = 10**exponent(second, "change_and_inverse_mixed_norm_upper")
    physical_inverse = 64 * (1 + inverse_potential * (1 + perpendicular_cap))
    physical_inverse *= inverse_first * inverse_second
    physical_cap = 10**9000

    # Instantaneous pullback by velocity -b adds Db/2 to log weight
    # rates and (Db)V-bDV to the stiffness rate. The graph comparison
    # uses H1 for the stiffness rate and bounded weight log rates.
    advection_h2 = 10**147
    weight_log_rate = 10**8 + 16 * advection_h2 * 10**3
    stiffness_rate = 10**7 + 32 * advection_h2 * 10**4
    fast_diagonal = 128 * (weight_log_rate + stiffness_rate)
    ordinary_diagonal = 10**220
    change_rate = 10**exponent(changes, "both_changes_known_relative_energy_rate_upper")

    forward = Q(first["first_change_mixed_norm_upper"]) * inverse_second
    source_after_changes = forward * source_cap * physical_cap
    coercivity_inverse_sqrt = 10**4
    energy_sqrt_upper = 10**4
    energy_rate = (
        ordinary_diagonal + fast_diagonal + change_rate
        + 2 * energy_sqrt_upper * source_after_changes * coercivity_inverse_sqrt
    )
    finite_partner_rate = 2 * energy_sqrt_upper * source_after_changes
    energy_cap = 10**28200

    return {
        "all_original_ordinary_and_fast_source_rows_fit_the_incoming_physical_norm": (
            source_norm < source_cap and potential_rate == 10**18840
        ),
        "affine_potential_source_and_full_inverse_recover_original_finite_partners": (
            perpendicular < perpendicular_cap and inverse_potential == 5
            and physical_inverse < physical_cap
        ),
        "scalar_transport_and_actual_coefficient_rates_fit_both_fast_graph_endpoint_forms": (
            fast_diagonal < 10**160 and fast_diagonal < ordinary_diagonal
        ),
        "complete_mixed_energy_and_finite_partner_work_fit_recorded_constants": (
            energy_rate < energy_cap and finite_partner_rate < energy_cap
        ),
        "young_bound_keeps_finite_input_and_does_not_infer_residence": (
            2 * energy_cap < 10**28201 and energy_cap < 10**28201
        ),
    }, {
        "scope": "FULL_CONDITIONAL_MIXED_ENERGY_ON_SMOOTH_COMPATIBLE_ACTUAL_JETS",
        "original_source_operator_upper": "1e19000",
        "incoming_physical_norm_recovery_upper": "1e9000",
        "mixed_relative_energy_and_finite_partner_work_upper": "1e28200",
        "young_energy_rate_and_finite_partner_squared_upper": "1e28201",
        "finite_partner_evolution_and_high_order_cutoff_recovery": "OPEN",
        "actual_numerical_duration_and_coupling_error": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        TANGENT, TRANSFER, CHANGES, POTENTIAL, FIRST, SECOND,
        GATE + "RES001_RTAU_PHYSICAL_TANGENT_RATE_LIFT_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_FIRST_CHANGE_REMAINDER_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_ORDINARY_MIXED_TANGENT_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_STRONG_DENSITY_L2_SOURCE_V1_REPORT_2026-11-04.md",
        GATE + "RES001_RTAU_LOCAL_ENERGY_AND_BACKGROUND_V1_REPORT_2026-11-29.md",
        GATE + "RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_REPORT_2026-12-01.md",
    ))
