"""Assess which published R-tau work envelopes exceed the first-slab budget."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run
from rtau_transition_budget_v2 import INPUTS, receipt


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_RESIDENCE_BOTTLENECK_V2_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_residence_bottleneck_v1_20261204/receipt.json"


def calculate():
    affine, geo, _, transfer, tangent, first, second, _, _ = [
        json.loads((ROOT / receipt(stem)).read_bytes())["details"] for stem in INPUTS
    ]
    c = 10**300
    slots = Q(tangent["reconstructed_spatial_and_weak_rate_slot_sum_upper"])
    source_coefficient = Q(transfer["source_spatial_and_weak_rate_transfer_upper"])
    spatial_state = c**20
    spatial_slots = 128 * (spatial_state + 128**2*c**7*spatial_state + 128*c**6*spatial_state)
    transformed = Q(first["first_change_mixed_norm_upper"]) * Q(second["change_and_inverse_mixed_norm_upper"])
    recovery = Q(affine["incoming_recovery_upper"])
    source_to_work = 4*10**8*transformed*recovery
    ordinary = source_to_work*128*c**14*slots
    material_potential = source_to_work*480*source_coefficient*(slots+16*10**147*spatial_slots)
    finite = 4*10**9000*recovery*10**4
    geometric = Q(geo["geometric_energy_work_relative_upper"])
    local_ordinary = 10**220
    threshold = 10**401
    return {
        "ordinary_and_material_potential_majorant_decades": (
            10**18554 <= ordinary < 10**18555 and 10**17435 <= material_potential < 10**17436
        ),
        "finite_geometric_and_local_ordinary_majorants": (
            10**9374 <= finite < 10**9375 and geometric == 10**1400 and local_ordinary < threshold
        ),
        "one_source_group_removal_keeps_the_published_budget_above_threshold": (
            material_potential > threshold and finite > threshold and geometric > threshold
        ),
        "threshold_controls_only_first_segment_homogeneous_amplification": (
            threshold*Q(1, 10**401)/2 == Q(1, 2) and threshold*Q(1, 20)/2 > 1
        ),
    }, {
        "scope": "PUBLISHED_SUFFICIENT_MAJORANTS_ONLY",
        "first_segment": "1e-401",
        "sufficient_rate_threshold": "1e401",
        "ordinary_only_replacement_closes_growth_budget": False,
        "actual_chart_transition": "NOT_CERTIFIED",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        "Analysis/MasterTests/rtau_transition_budget_v2.py",
        GATE + "RES001_RTAU_TRANSITION_BUDGET_V2_REPORT_2026-12-04.md",
        GATE + "RES001_RTAU_STATIC_SCHUR_FLUX_WORK_V1_REPORT_2026-12-04.md",
    ))
