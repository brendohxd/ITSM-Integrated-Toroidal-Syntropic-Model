"""Exact controls for the displaced-predictor rate and fast recovery identities."""

from pathlib import Path

from sympy import Function, Matrix, diag, expand, simplify, symbols

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_DISPLACED_FAST_ERROR_V1_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_fast_defect_order_v1_20261204/receipt.json"


def calculate():
    t = symbols("t")
    x, p = Function("x")(t), Function("p")(t)
    rate = Function("F")
    reconstruction = Function("R")
    defect = p.diff(t) - rate(p)
    velocity_error = (x - p).diff(t)
    expected = (
        rate(x).diff(x) * velocity_error
        + (rate(x).diff(x) - rate(p).diff(p)) * p.diff(t)
        - defect.diff(t)
    )
    transported = reconstruction(x).diff(x) * velocity_error
    transport_drift = reconstruction(x).diff(x, 2) * x.diff(t) * velocity_error

    c, d, cp, dp = symbols("c d cp dp", positive=True)
    actual_principal = diag(c, d)
    predictor_principal = diag(cp, dp)
    j = Matrix([[0, -1], [1, 0]])
    actual_second = Matrix(symbols("x_z x_pi"))
    predictor_second = Matrix(symbols("p_z p_pi"))
    remainder_difference = Matrix(symbols("b_z b_pi"))
    rate_difference = (
        actual_principal * j * actual_second
        - predictor_principal * j * predictor_second
        + remainder_difference
    )
    recovered = actual_principal.inv() * (
        rate_difference - remainder_difference
        - (actual_principal - predictor_principal) * j * predictor_second
    )
    a, b, epsilon = symbols("a b epsilon", positive=True)
    return {
        "differentiated_error_keeps_operator_drift_and_defect_derivative": (
            simplify((velocity_error.diff(t)-expected).subs(x.diff(t, 2), rate(x).diff(t))) == 0
        ),
        "reconstruction_differs_from_a_frozen_lift": (
            simplify(transported.diff(t)-reconstruction(x).diff(x)*velocity_error.diff(t)-transport_drift) == 0
        ),
        "actual_inverse_requires_predictor_coefficient_difference": (
            (recovered-j*(actual_second-predictor_second)).applyfunc(expand) == Matrix.zeros(2, 1)
            and (actual_principal-predictor_principal)*j*predictor_second != Matrix.zeros(2, 1)
        ),
        "interpolation_absorption_uses_exact_young_constant": (
            expand((2*epsilon*a-b)**2 - 4*epsilon*(epsilon*a*a+b*b/(4*epsilon)-a*b)) == 0
        ),
    }, {
        "scope": "EXACT_DISPLACED_ERROR_IDENTITIES_AND_CONDITIONAL_FAST_RECOVERY",
        "remaining": "LOWER_REMAINDER_DIFFERENCE_AND_COUPLED_DIFFERENTIATED_FORCED_ENERGY",
        "actual_chart_transition": "NOT_CERTIFIED",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_FAST_DEFECT_ORDER_V1_REPORT_2026-12-04.md",
        GATE + "RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_TRANSITION_BUDGET_V2_REPORT_2026-12-04.md",
        GATE + "RES001_RTAU_CHART_ERROR_BUDGET_V1_REPORT_2026-12-04.md",
    ))
