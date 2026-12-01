"""Independent signed Laurent-polynomial and mixed-domain controls."""

import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_FIRST_CHANGE_REMAINDER_ON_ACTUAL_BALL_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_first_change_remainder_on_actual_ball_v1_20261201/receipt.json"


def calculate():
    wave = s.symbols("wave", nonzero=True)

    def fourier(matrix, weights):
        def multiplier(value):
            terms = s.Add.make_args(s.expand(value))
            return s.Add(*(term * weights(term.as_powers_dict().get(wave, 0)) for term in terms))
        return matrix.applyfunc(multiplier)

    def derivative(matrix):
        return fourier(matrix, lambda n: s.I * n)

    def primitive(matrix):
        return fourier(matrix, lambda n: 1 / (s.I * n) if n else 0)

    def mean(matrix):
        return fourier(matrix, lambda n: 0 if n else 1)

    def expanded(matrix):
        return matrix.applyfunc(s.expand)

    a = s.diag(0, (2 + wave) * s.Matrix([[0, 1], [-2, 0]]))
    k = s.Matrix([[0, 1 + wave, 1 / wave], [2 - wave, 0, 0], [wave + 1 / wave, 0, 0]])
    b_diag = s.diag(2 + 1 / wave, s.eye(2) * (1 + wave))
    cross = k * a - a * k
    b = b_diag + cross
    f, h = k * a, k * b
    u = s.Matrix([1 + wave**2, 1 / wave, wave + 1 / wave**2])

    def generator(matrix, principal_b):
        return -a * derivative(derivative(matrix)) + principal_b * derivative(matrix)

    def transform(matrix):
        return matrix + primitive(k * matrix)

    direct = expanded(transform(generator(u, b)) - generator(transform(u), b_diag))
    missing_second_order_mean = expanded(2 * mean(derivative(f) * u))
    missing_first_order_mean = expanded(mean(h * u))
    expression = (
        (derivative(f) + a * derivative(k) + h - b_diag * k) * u
        - missing_second_order_mean - primitive(derivative(derivative(f)) * u)
        - missing_first_order_mean - primitive(derivative(h) * u)
        + b_diag * mean(k * u)
    )

    # Finite-dimensional check of the exact one-way local extraction.
    a1 = s.Matrix([[0, 1, 1], [1, 0, 0], [-2, 0, 0]]) / 7
    inverse = (s.eye(3) + a1).inv()
    w = s.Matrix([[0, 0, 0], [2, 0, 0], [3, 0, 0]])
    local = w / 3
    separation = (s.eye(3) + a1) * w * inverse + local * inverse
    bounded_plus_local = w + local + (a1 * w - w * a1) * inverse + local * (inverse - s.eye(3))

    # A transported smooth-generator domain need not have raw H3 fast
    # data. The positive-mode example has exact zero transformed fast
    # data and component H1/H2 summability by the n^-2 energy tails.
    n = s.symbols("n", positive=True, integer=True)
    ordinary = n**-2
    fast = -ordinary / (s.I * n)
    ordinary_h1_tail = s.simplify(n**2 * ordinary**2)
    raw_fast_h2_tail = s.simplify(n**4 * s.conjugate(fast) * fast)
    raw_fast_h3_tail = s.simplify(n**6 * s.conjugate(fast) * fast)
    details = json.loads((ROOT / PARENT).read_bytes())["details"]
    return {
        "direct_variable_coefficient_generator_agrees_with_real_commutator": (
            expanded(direct - expression) == s.zeros(3, 1)
        ),
        "original_mean_terms_are_nonzero_and_second_derivative_product_is_ordinary": (
            missing_second_order_mean != s.zeros(3, 1)
            and missing_first_order_mean != s.zeros(3, 1)
            and expanded(derivative(derivative(f)))[1:, :] == s.zeros(2, 3)
        ),
        "inverse_gap_and_reverse_multiplier_commutator_keep_the_exact_local_row": (
            separation == bounded_plus_local
            and (a1 * w - w * a1) != s.zeros(3)
        ),
        "sufficient_transported_domain_allows_raw_fast_H2_without_raw_H3": (
            s.simplify(fast + ordinary / (s.I * n)) == 0
            and ordinary_h1_tail == raw_fast_h2_tail == n**-2
            and raw_fast_h3_tail == 1
        ),
        "known_work_and_unquantified_original_source_remain_separate": (
            details["both_changes_known_remainder_upper"] == "1e800"
            and details["original_reconstructed_source_norm_and_numerical_duration"] == "OPEN"
        ),
    }, {"scope": "EXACT_REAL_PERIODIC_COMPOSITION_AND_TRANSPORTED_DOMAIN_CONTROL"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
