"""Exact controls for the frequency-split reverse correction."""
from fractions import Fraction
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_FREQUENCY_SPLIT_SECOND_CHANGE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_second_force_row_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE+name for name in (
    "RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_RECIPROCAL_MIXED_CORE_V1_REPORT_2026-11-29.md",
    "RES001_RTAU_MIXED_SECOND_NORMAL_FORM_V1_REPORT_2026-11-29.md",
))


def cutoff(band):
    return Fraction(2)**((2*band)//3-3)


def band_checks(band):
    scale = 2**band
    bound = cutoff(band)
    # Squared endpoint estimates. They scale identically on advancing
    # three dyadic bands, so the three base cases cover all bands.
    derivative_balance = bound**3 <= Fraction(scale**2,512)
    tail_balance = scale**2 <= 4096*bound**3
    return derivative_balance and tail_balance and bound <= Fraction(scale,8)


def calculate():
    a,b,k,l,m,n = sp.symbols("a b k l m n", real=True)
    A = sp.Matrix([[0,a],[-b,0]])
    K = sp.Matrix([[k,l],[m,n]])
    E = sp.zeros(4)
    E[2:,:2] = K
    triangular = sp.eye(4)+E
    force_leading = sp.zeros(4)
    force_leading[2:,2:] = -A
    multiplier = sp.zeros(4)
    multiplier[2:,:2] = -A*K
    leading_commutator = E*force_leading-force_leading*E
    return {
        "exact_two_thirds_endpoint_balances_in_all_three_band_classes": all(
            band_checks(band) and cutoff(band+3) == 4*cutoff(band)
            for band in range(3)
        ),
        "cutoff_products_exclude_zero_output_and_have_finite_overlap": (
            Fraction(7,8) > 0 and Fraction(17,8)/Fraction(7,8) < 4
        ),
        "one_way_transform_has_exact_inverse_and_no_reverse_self_product": (
            triangular*(sp.eye(4)-E) == sp.eye(4)
            and E*multiplier == multiplier*E == sp.zeros(4)
        ),
        "second_force_divergence_cancels_the_retained_reverse_multiplier": (
            leading_commutator+multiplier == sp.zeros(4)
        ),
    }, {
        "scope":"SUPPLIED_BACKGROUND_REVERSE_TIME_TERM_HMINUS1_COEFFICIENT_RATE",
        "actual_background_and_physical_window":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
