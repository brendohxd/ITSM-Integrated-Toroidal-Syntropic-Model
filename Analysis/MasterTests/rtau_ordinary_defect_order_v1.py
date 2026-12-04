"""Check derivative orders, finite repair, and the ordinary defect time factor."""

from fractions import Fraction as Q
from pathlib import Path

from sympy import Matrix, integrate, symbols

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_ORDINARY_DEFECT_ORDER_V1_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_coupled_error_bootstrap_v2_20261204/receipt.json"


def calculate():
    frequencies = (1, 8, 64)
    ordinary_squared_gains = [Q(n*n, 1+n*n) for n in frequencies]
    fast_h2_squared_gains = [Q(n**4, (1+n*n)**2) for n in frequencies]
    fast_h3_squared_gains = [Q(n**4, 1+n*n) for n in frequencies]

    ordinary, fast = symbols("ordinary fast")
    column = Matrix([2, 1])
    row = Matrix([[0, 1]])
    source = Matrix([ordinary, fast])
    projected_ordinary = (source-column*row*source)[0]

    t, end, bound = symbols("t end bound", positive=True)
    return {
        "one_ordinary_derivative_maps_H3_to_H2": all(0 < gain < 1 for gain in ordinary_squared_gains),
        "two_fast_derivatives_supply_H2_but_do_not_bound_H3": (
            all(0 < gain < 1 for gain in fast_h2_squared_gains)
            and fast_h3_squared_gains[-1] > fast_h3_squared_gains[-2] > 1
        ),
        "finite_ordinary_repair_retains_fast_input_at_scalar_order": projected_ordinary == ordinary-2*fast,
        "ordinary_defect_integral_is_quadratic_with_correct_registered_factor": (
            integrate(2*10**3*bound*t, (t, 0, end)) == 10**3*bound*end**2
            and 10**3*Q(1, 10**401)**2 == Q(1, 10**799)
        ),
    }, {
        "scope": "ORDINARY_DEFECT_SPATIAL_ORDER_AND_CONDITIONAL_QUADRATIC_TIME_BOUND",
        "numerical_operator_caps": "OPEN",
        "actual_chart_transition": "NOT_CERTIFIED",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_HIGHER_STATIC_PREDICTOR_V1_REPORT_2026-12-04.md",
        GATE + "RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_DIRECT_REFERENCE_DEFECT_V1_REPORT_2026-12-04.md",
    ))
