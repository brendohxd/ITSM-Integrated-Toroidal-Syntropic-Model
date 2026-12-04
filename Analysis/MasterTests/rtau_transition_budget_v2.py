"""Recompose the A09.2 source work using the actual Green transport split."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_TRANSITION_BUDGET_V2_SPEC_2026-12-04.md"
PARENT = OUT + "rtau_weak_auxiliary_potential_v2_20261201/receipt.json"


def receipt(stem):
    return OUT + stem + "_20261201/receipt.json"


INPUTS = (
    "rtau_affine_forcing_norm_v3",
    "rtau_material_green_work_v1",
    "rtau_full_mixed_energy_actual_ball_v1",
    "rtau_weighted_potential_rate_transfer_v1",
    "rtau_physical_tangent_rate_lift_v1",
    "rtau_first_mixed_change_neighborhood_v1",
    "rtau_second_change_on_actual_ball_v2",
    "rtau_first_change_remainder_on_actual_ball_v1",
    "rtau_predictor_defect_v1",
)


def calculate():
    affine, geo, mixed, transfer, tangent, first, second, changes, defect = [
        json.loads((ROOT / receipt(stem)).read_bytes())["details"]
        for stem in INPUTS
    ]
    c = 10**300
    slots = Q(tangent["reconstructed_spatial_and_weak_rate_slot_sum_upper"])
    f = Q(transfer["source_spatial_and_weak_rate_transfer_upper"]) * slots
    full_transform = (
        Q(first["first_change_mixed_norm_upper"])
        * Q(second["change_and_inverse_mixed_norm_upper"])
    )
    recovery = Q(affine["incoming_recovery_upper"])
    # The transfer owner bounds both the fixed-slot coefficient derivative
    # and weak slot evaluation; the input cap is for the sum of their norms.
    spatial_state = c**20
    spatial_momentum_tail = 128**2 * c**7 * spatial_state
    spatial_curvature_tail = 128 * c**6 * spatial_state
    spatial_slots = 128 * (spatial_state + spatial_momentum_tail + spatial_curvature_tail)
    spatial_source = Q(transfer["source_spatial_and_weak_rate_transfer_upper"]) * spatial_slots
    potential_h2 = 3 * 2000 * spatial_source
    transported_material_source = (3 * 160) * (f + 16 * 10**147 * spatial_source)

    ordinary_flux = 128 * c**14 * slots
    corrected_density = 128 * c**8 * slots
    first_force = 128 * c**4 * (slots + spatial_source)
    second_force_local = 128 * c**12 * slots + 128 * c**5 * potential_h2
    source_without_geometric_work = (
        ordinary_flux + corrected_density + first_force
        + second_force_local + transported_material_source
    )
    direct_geometric_work = Q(geo["geometric_energy_work_relative_upper"])
    diagonal_and_change_work = (
        10**220 + 10**160
        + Q(changes["both_changes_known_relative_energy_rate_upper"])
    )
    # Both square-root energy norm conversions, including finite data.
    source_work = 4 * 10**8 * full_transform * recovery * source_without_geometric_work
    finite_work = 4 * 10**9000 * recovery * 10**4
    rate = diagonal_and_change_work + source_work + direct_geometric_work + finite_work
    cap = 10**18566
    segment = Q("1e-401")
    target = Q(1, 20)
    return {
        "potential_uses_original_weighted_strong_weak_and_output_mean_factors": (
            spatial_slots < c**30 and potential_h2 < 10**12084
            and transported_material_source < 10**16884
        ),
        "ordinary_schur_dominates_the_recomposed_source_majorant": (
            ordinary_flux > source_without_geometric_work - ordinary_flux
            and source_without_geometric_work < 10**18003
        ),
        "all_work_remains_in_the_same_extended_energy": (
            source_work > rate - source_work and rate < cap
            and cap < Q(affine["recomposed_homogeneous_rate_upper"])
            and direct_geometric_work == 10**1400
            and full_transform <= Q(3, 2) * 10**174
            and Q(mixed["original_source_operator_upper"]) == 10**19000
        ),
        "unamplified_defect_and_rate_do_not_supply_a_transition": (
            Q(defect["integrated_weak_defect_upper"])
            * Q(affine["physical_residual_to_sqrt_mixed_energy_upper"]) == Q("1e-127")
            and cap * segment == 10**18165 and cap * target == 5 * 10**18564
        ),
    }, {
        "scope": "ACTUAL_COMPATIBLE_SMOOTH_TANGENT_OLD_DOMAIN_ONLY",
        "original_source_excluding_already_paired_geometry_upper": "1e18003",
        "recomposed_homogeneous_energy_rate_upper": "1e18566",
        "rate_times_first_predictor_segment": "1e18165",
        "rate_times_target_interval": "5e18564",
        "leading_remaining_majorant": "ORDINARY_SCHUR_FLUX_COMPOSITION",
        "actual_cross_work_cancellation": "NOT_ESTABLISHED",
        "useful_duration_chart_extension_and_physical_admission": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, tuple(map(receipt, INPUTS)) + (
        OUT + "rtau_transition_budget_v1_20261204/receipt.json",
    ) + tuple(
        GATE + "RES001_RTAU_" + stem + "_REPORT_2026-12-01.md"
        for stem in (
            "MATERIAL_GREEN_WORK_V1",
            "WEIGHTED_POTENTIAL_RATE_TRANSFER_V1",
            "PROJECTED_GREEN_ON_ACTUAL_BALL_V1",
            "FULL_MIXED_ENERGY_ACTUAL_BALL_V1",
            "MIXED_FINITE_PARTNER_ENERGY_V1",
            "FIRST_MOVING_CENTER_V2",
        )
    ))
