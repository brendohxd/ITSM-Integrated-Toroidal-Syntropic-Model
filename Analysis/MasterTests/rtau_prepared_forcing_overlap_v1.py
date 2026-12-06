"""Compare prepared forcing gains with the registered overlap budget."""

from fractions import Fraction
from pathlib import Path

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_PREPARED_FORCING_OVERLAP_V1_REPORT_2026-12-05.md"
PARENT = ordinary.OUT + "rtau_prepared_complete_energy_work_v1_20261205/receipt.json"
LOW_ORDER = ordinary.OUT + "rtau_prepared_low_order_work_v1_20261204/receipt.json"
OLD = ordinary.OUT + "rtau_chart_error_budget_v1_20261204/receipt.json"


def calculate():
    first = Fraction(ordinary.details(ordinary.FIRST)["first_change_mixed_norm_upper"])
    second = Fraction(ordinary.details(LOW_ORDER)["second_change_and_inverse_state_cap"])
    prepared_held_potential = 10**37
    forward = 10**4 * first * second * (6 + prepared_held_potential)
    reverse = 2 * 10**4 * (33 + 20 * (8 + 33 * prepared_held_potential)) * second
    forward_cap, reverse_cap = 10**144, 10**147
    product = forward_cap * reverse_cap
    overlap = Fraction("5e-311")
    weak_defect = Fraction("1e-434")
    old = ordinary.details(OLD)
    new = ordinary.details(PARENT)
    return {
        "prepared_affine_finite_and_homogeneous_maps_fit_forward_and_inverse_caps": (
            forward < forward_cap and reverse < reverse_cap
        ),
        "same_hypothetical_first_overlap_as_prior_owner": (
            Fraction(old["hypothetical_forward_times_recovery_allowance"]) == overlap / weak_defect
            and Fraction(old["ratio_to_hypothetically_aligned_overlap"])
            == Fraction(old["forward_times_recovery_cap"]) * weak_defect / overlap
        ),
        "conditional_improved_weak_envelope_still_exceeds_overlap_at_unit_growth": (
            Fraction(new["complete_prepared_homogeneous_rate_upper"]) < 10**401
            and product < Fraction(old["forward_times_recovery_cap"])
            and product * weak_defect / overlap == Fraction("2e167")
        ),
        "twofold_growth_overlap_targets_are_exact": (
            overlap / (2 * weak_defect) == Fraction("2.5e123")
            and overlap / (2 * product) == Fraction("2.5e-602")
        ),
    }, {
        "scope": "PREPARED_MAP_AND_HYPOTHETICAL_WEAK_NORM_OVERLAP_BUDGET",
        "prepared_forward_cap": "1e144",
        "prepared_inverse_cap": "1e147",
        "hypothetical_ratio_to_overlap_at_unit_growth": "2e167",
        "strong_forcing_and_common_domain": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        LOW_ORDER, OLD,
        ordinary.GATE + "RES001_RTAU_PREPARED_MIXED_INVERSE_GAIN_V1_REPORT_2026-12-04.md",
        ordinary.GATE + "RES001_RTAU_COUPLED_ERROR_BOOTSTRAP_V1_REPORT_2026-12-04.md",
        ordinary.GATE + "RES001_RTAU_CHART_ERROR_BUDGET_V1_REPORT_2026-12-04.md",
        ordinary.GATE + "RES001_RTAU_PREDICTOR_DEFECT_V1_REPORT_2026-12-01.md",
    ))
