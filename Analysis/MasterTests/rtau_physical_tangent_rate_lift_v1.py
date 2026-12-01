"""Quantitative tangent reconstruction and full force-potential rate transfer."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PHYSICAL_TANGENT_RATE_LIFT_V1_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_weighted_potential_rate_transfer_audit_v1_20261201/receipt.json"
TRANSFER = OUT + "rtau_weighted_potential_rate_transfer_v1_20261201/receipt.json"
GREEN = OUT + "rtau_projected_green_on_actual_ball_v1_20261201/receipt.json"


def calculate():
    transfer = json.loads((ROOT / TRANSFER).read_bytes())["details"]
    projected = json.loads((ROOT / GREEN).read_bytes())["details"]
    inverse = projected["projected_inverse_upper"]
    coefficient = 10**300
    product = 16
    sum_cost = 128
    disc = Q(1, 10**61)
    local_action = 10**45
    field = 10**4
    field_time = 10**100
    first = 2 * local_action / disc
    second = 16 * local_action / disc**2
    local_spatial = 32 * (local_action + first * 2 * field + second * 2 * field**2)
    local_time = 32 * (first + second * 2 * field) * field_time
    normalizer = sum_cost * coefficient**4
    external_momentum = sum_cost * normalizer * coefficient**2
    projected_source = sum_cost * (coefficient**2 + coefficient * external_momentum)
    trace_clock = inverse * projected_source
    spatial_state = sum_cost * (1 + trace_clock) * (1 + normalizer * coefficient**2)
    state_cap = coefficient**20

    # Each Euler and Ward stage uses only its listed upstream rates.
    material_clock = sum_cost * coefficient**2 * state_cap
    shift = sum_cost * coefficient**2 * (state_cap + material_clock)
    kinematic = sum_cost * coefficient * (state_cap + material_clock + shift)
    weak_canonical = sum_cost * coefficient**2 * (state_cap + material_clock + shift)
    weak_auxiliary = sum_cost * coefficient**2 * (state_cap + kinematic)
    dust_current = sum_cost * coefficient**3 * (state_cap + material_clock + shift)
    weak_density = sum_cost * coefficient**3 * (
        state_cap + dust_current + kinematic + weak_canonical + weak_auxiliary
    )
    weak_ordinary = sum_cost * coefficient**2 * (weak_density + kinematic + weak_canonical)

    upstream = state_cap + kinematic + weak_canonical + weak_auxiliary + weak_density + weak_ordinary
    # Normalized momentum primitive with differentiated finite mean,
    # followed by the curvature current and its own original mean.
    momentum_tail = sum_cost * coefficient**3 * normalizer * upstream
    curvature_tail = sum_cost * coefficient**6 * upstream
    total_slots = sum_cost * (upstream + momentum_tail + curvature_tail)
    slots_cap = 10**13800
    potential_transfer = int(transfer["potential_and_rate_transfer_upper"].split("e")[1])
    force_transfer = int(transfer["extra_force_row_transfer_upper"].split("e")[1])

    return {
        "local_action_blocks_and_actual_time_coefficients_have_uniform_caps": (
            local_spatial < coefficient and local_time < coefficient
            and normalizer < coefficient**5 and product < sum_cost
        ),
        "full_spatial_projected_reconstruction_and_eliminated_momenta_are_bounded": (
            inverse == 202 and projected_source < coefficient**10
            and trace_clock < coefficient**11 and spatial_state < state_cap
        ),
        "raw_euler_auxiliary_and_original_dust_rates_close_before_slot_smoothing": (
            material_clock < coefficient**3 * state_cap
            and shift < coefficient**6 * state_cap
            and kinematic < coefficient**8 * state_cap
            and weak_canonical < coefficient**9 * state_cap
            and weak_auxiliary < coefficient**11 * state_cap
            and weak_ordinary < coefficient**17 * state_cap
        ),
        "both_current_rates_and_original_mean_terms_fit_the_physical_norm": (
            momentum_tail < coefficient**46 and curvature_tail < coefficient**46
            and total_slots < slots_cap
        ),
        "full_original_force_potential_term_uses_both_spatial_and_weak_slot_rates": (
            potential_transfer == 3360 and force_transfer == 5040
            and 3 * (2000 + 160 + 10**10) * 10**3080 < 10**potential_transfer
            and slots_cap * 10**potential_transfer == 10**17160
            and slots_cap * 10**force_transfer == 10**18840
        ),
    }, {
        "scope": "FULL_WEIGHTED_FORCE_POTENTIAL_ON_ACTUAL_COMPATIBLE_PHYSICAL_TANGENTS",
        "reconstructed_spatial_and_weak_rate_slot_sum_upper": "1e13800",
        "weighted_potential_H2_and_rate_H1_upper": "1e17160",
        "complete_added_force_potential_row_H1_upper": "1e18840",
        "remaining_original_ordinary_and_second_force_source_work": "OPEN",
        "numerical_duration_and_coupling_error": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        TRANSFER, GREEN,
        GATE + "RES001_RTAU_WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_WEAK_MOMENTUM_REMAINDER_RATE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_WEAK_TRACE_GRADIENT_RATE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_ACTUAL_WEAK_RATE_COMPOSITION_V1_REPORT_2026-11-30.md",
        GATE + "RES001_R4C1_RTAU_CLOCK_FLUX_V1_REPORT_2026-11-01.md",
        GATE + "RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_REPORT_2026-12-01.md",
    ))
