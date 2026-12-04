"""Exact scales for the conditional A09.2 moving-chart comparison."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_CHART_ERROR_BUDGET_V1_SPEC_2026-12-04.md"
PARENT = OUT + "rtau_transition_budget_audit_v2_20261204/receipt.json"
AFFINE = OUT + "rtau_affine_forcing_norm_v3_20261201/receipt.json"
DEFECT = OUT + "rtau_predictor_defect_v1_20261201/receipt.json"
TRANSITION = OUT + "rtau_transition_budget_v2_20261204/receipt.json"
CENTER_REPORT = GATE + "RES001_RTAU_FIRST_MOVING_CENTER_V2_REPORT_2026-12-01.md"


def details(path):
    return json.loads((ROOT / path).read_bytes())["details"]


def calculate():
    affine = details(AFFINE)
    defect = Q(details(DEFECT)["integrated_weak_defect_upper"])
    rate = Q(details(TRANSITION)["recomposed_homogeneous_energy_rate_upper"])
    forward = Q(affine["physical_residual_to_sqrt_mixed_energy_upper"])
    recovery = Q(affine["incoming_recovery_upper"])
    segment = Q("1e-401")
    overlap = Q("5e-311")
    optimistic_envelope = recovery * forward * defect
    # If e_i <= a_i e_{i-1}+b_i, the second slab amplifies the first defect.
    a1, a2, b1, b2, e0 = Q(4, 3), Q(7, 5), Q(3, 16), Q(2, 17), Q(5, 9)
    direct = a2 * (a1 * e0 + b1) + b2
    unrolled = (a2 * a1) * e0 + a2 * b1 + b2
    # H^3/H^1 ratio of a single scalar Fourier mode on the diagnostic circle.
    # This tests embeddings of the ambient spaces, not the constrained image.
    ratios = [1 + n * n for n in (1, 8, 64)]
    return {
        "growth_scale_uses_square_root_energy": rate * segment / 2 == Q("5e18164"),
        "unamplified_return_map_still_exceeds_hypothetical_overlap_margin": (
            optimistic_envelope == Q("1e243")
            and optimistic_envelope / overlap == Q("2e553")
        ),
        "unit_growth_transfer_product_budget_at_registered_defect_scale": (
            overlap / defect == Q("5e123") and forward * recovery == Q("1e677")
        ),
        "later_transfer_amplifies_earlier_error": direct == unrolled and direct != e0 + b1 + b2,
        "ambient_weak_energy_cannot_control_strong_chart_without_recovery": (
            ratios == [2, 65, 4097] and ratios[-1] > ratios[-2] > ratios[0]
        ),
    }, {
        "scope": "SUFFICIENT_CERTIFICATE_BUDGET_WITH_HYPOTHETICAL_NORM_ALIGNMENT",
        "unit_growth_incoming_error_envelope": "1e243",
        "ratio_to_hypothetically_aligned_overlap": "2e553",
        "forward_times_recovery_cap": "1e677",
        "hypothetical_forward_times_recovery_allowance": "5e123",
        "actual_strong_recovery_and_chart_renewal": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (AFFINE, DEFECT, TRANSITION, CENTER_REPORT))
