"""Check the low-order second shear bound and the prepared work budget."""

from fractions import Fraction
from pathlib import Path

import rtau_prepared_ordinary_energy_budget_v1 as previous
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = previous.GATE + "RES001_RTAU_PREPARED_LOW_ORDER_WORK_V1_REPORT_2026-12-04.md"
PARENT = previous.OUT + "rtau_prepared_ordinary_energy_budget_v1_20261204/receipt.json"
BOTTLENECK = previous.OUT + "rtau_residence_bottleneck_v2_20261204/receipt.json"
SECOND_OWNER = previous.GATE + "RES001_RTAU_SECOND_CHANGE_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md"


def calculate():
    # Each nonzero Fourier coefficient is bounded by the L1 norm.
    # The integral test bounds both sums in the squared H1 output norm.
    primitive_squared = 2 * (1 + Fraction(1, 1) + 1 + Fraction(1, 3))
    regular_l2 = 10**96 * (1 + 10**4)
    rough_hminus1 = 10**34
    shear = 1 + 4 * regular_l2 + 32 * rough_hminus1
    state_cap = 10**102

    field_gain = 128 * previous.details(previous.LIFT)["native_reconstructed_weak_fields_gain"] + 1000
    source_gain = 16 * 128 * 4 * previous.details(previous.SOURCE)["raw_ordinary_static_source_gain"]
    first_cap = Fraction(previous.details(previous.FIRST)["first_change_mixed_norm_upper"])
    inverse_per_second = 33 + 20 * (8 + 10**37 * 33)
    work_factor = 2 * 10**4 * (2 * 10**4) * first_cap * source_gain * field_gain * 10**4
    work = work_factor * inverse_per_second * state_cap**2

    old_work = Fraction(previous.details(PARENT)["prepared_ordinary_momentum_work_upper"])
    first_threshold = Fraction(previous.details(BOTTLENECK)["sufficient_rate_threshold"])
    return {
        "periodic_primitive_bound_includes_both_frequency_signs": primitive_squared < 4**2,
        "state_norm_and_exact_triangular_inverse_fit_same_cap": shear < state_cap,
        "original_source_work_fits_first_slab_isolated_rate": (
            0 < work < 10**286 < first_threshold < old_work
        ),
        "other_published_terms_still_hold_combined_certificate": (
            previous.details(BOTTLENECK)["ordinary_only_replacement_closes_growth_budget"] is False
        ),
    }, {
        "scope": "LOW_ORDER_SECOND_CHANGE_AND_PREPARED_STATIC_MOMENTUM_WORK",
        "second_change_and_inverse_state_cap": "1e102",
        "prepared_static_momentum_work_upper": "1e286",
        "first_slab_sufficient_rate": "1e401",
        "common_domain_complete_work_and_strong_forced_error": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (BOTTLENECK, SECOND_OWNER))
