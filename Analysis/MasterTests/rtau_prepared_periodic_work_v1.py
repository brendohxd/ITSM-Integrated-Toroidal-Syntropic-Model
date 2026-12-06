"""Recompose the known prepared periodic work with block-sensitive bounds."""

from fractions import Fraction
from pathlib import Path

import sympy as sp

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_PREPARED_PERIODIC_WORK_V1_REPORT_2026-12-05.md"
PARENT = ordinary.OUT + "rtau_prepared_fast_remainder_work_v2_20261205/receipt.json"
LOW_ORDER = ordinary.OUT + "rtau_prepared_low_order_work_v1_20261204/receipt.json"
OLD = ordinary.OUT + "rtau_first_change_remainder_on_actual_ball_v1_20261201/receipt.json"


def block_control():
    a, b, forward, first_reverse, second_reverse = sp.symbols("a b f r s", nonzero=True)
    fast = sp.Matrix([[0, a], [b, 0]])
    principal = sp.diag(0, fast)
    cross = sp.Matrix([[0, forward, 0], [first_reverse, 0, 0], [second_reverse, 0, 0]])
    change = sp.zeros(3)
    change[0, 1:3] = cross[0, 1:3] * fast.inv()
    change[1:3, 0] = -fast.inv() * cross[1:3, 0]
    assert cross + principal*change - change*principal == sp.zeros(3)
    return change*principal == sp.Matrix([[0, forward, 0], [0, 0, 0], [0, 0, 0]])


def calculate():
    first = ordinary.details(ordinary.FIRST)
    second = ordinary.details(ordinary.SECOND)
    second_state = Fraction(ordinary.details(LOW_ORDER)["second_change_and_inverse_state_cap"])
    coefficient_h2 = Fraction(first["first_change_coefficient_H2_upper"])
    first_time = Fraction(first["first_change_time_derivative_mixed_norm_upper"])
    inverse = first["first_change_mixed_inverse_upper"]
    second_time = Fraction(second["time_term_mixed_norm_upper"])
    second_spatial = Fraction(second["isolated_spatial_remainder_mixed_norm_upper"])

    product = 16
    fast, ordinary_symbol, fast_drift = 10**4, 10**138, 10**12
    cross = 10**22
    ordinary_first_jet = 32 * (10**69 + 2 * 10**69 * 10**61 * 2 * 10**4 + 521)
    full_symbol = ordinary_symbol + fast_drift + 2 * product * fast * cross
    h_product = product * cross * 10**139
    reverse_local = product * (fast * coefficient_h2 + cross * (ordinary_symbol + fast_drift))
    reverse_canonical = reverse_local + product * fast * (10**171 + 10**172)

    # The second-derivative block is exactly the forward cross term.
    bounded_principal = 64 * (10**8 + 10**163 + 10**163)
    inverse_gap = 2 * Fraction(first["adapted_cross_matrix_operator_upper"]) * inverse
    first_remainder = (
        inverse * (bounded_principal + 32 * 10**178 + first_time)
        + product * 10**163 * inverse_gap
    )
    norm = second_state**2 * 10**181 + second_spatial + second_time
    work = 2 * 10**8 * norm
    old = Fraction(ordinary.details(OLD)["both_changes_known_relative_energy_rate_upper"])
    return {
        "exact_offdiagonal_cancellation_reduces_second_derivative_product": block_control(),
        "coefficient_spatial_caps_use_only_needed_orders": (
            ordinary_first_jet < ordinary_symbol and full_symbol < 10**139
            and h_product < 10**163 and reverse_local < 10**163
            and reverse_canonical < 10**178
        ),
        "first_periodic_remainder_retains_mean_and_smoothing_terms": (
            bounded_principal < 10**170 and inverse_gap <= 1 and first_remainder < 10**181
        ),
        "prepared_work_retains_second_spatial_and_time_parts": work < 10**394 < 10**401 < old,
    }, {
        "scope": "PREPARED_KNOWN_PRINCIPAL_AND_REVERSE_PERIODIC_WORK",
        "first_change_bounded_remainder_upper": "1e181",
        "both_changes_known_prepared_relative_energy_rate_upper": "1e394",
        "original_ordinary_basis_and_common_domain_work": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        LOW_ORDER, OLD, ordinary.SECOND,
        ordinary.GATE + "RES001_RTAU_FIRST_CHANGE_REMAINDER_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        ordinary.GATE + "RES001_RTAU_SECOND_CHANGE_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
    ))
