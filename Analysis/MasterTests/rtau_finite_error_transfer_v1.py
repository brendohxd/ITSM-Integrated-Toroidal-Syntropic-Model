"""Exact controls for finite chart drift and the differentiated defect budget."""

from fractions import Fraction
from pathlib import Path

from sympy import Matrix, diff, expand, symbols

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_FINITE_ERROR_TRANSFER_V1_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_reconstructed_source_difference_v1_20261204/receipt.json"


def calculate():
    t, x, p, dx, dp = symbols("t x p dx dp")
    column = Matrix([1, 2])
    residual_linearization = Matrix([[0, 1]])
    projection = Matrix.eye(2)-column*(residual_linearization*column).inv()*residual_linearization
    chart = Matrix([x, 0])+column*x**2
    direct_drift_difference = 2*x*dx-2*p*dp
    split_drift_difference = 2*x*(dx-dp)+2*(x-p)*dp

    defect = Matrix([t**2, t])
    extraction = Matrix([[1, t], [t, 1]])
    extracted_derivative = (projection*extraction*defect).diff(t)
    frozen_derivative = projection*extraction*defect.diff(t)
    drift = projection*extraction.diff(t)*defect

    endpoint = Fraction(1, 10**401)
    projected_bound = 10**61*10**368
    return {
        "fixed_projection_removes_finite_curvature_without_removing_physical_term": (
            projection*chart.diff(x, 2) == Matrix.zeros(2, 1)
            and chart.diff(x, 2) != Matrix.zeros(2, 1)
        ),
        "two_state_finite_rate_difference_preserves_predictor_slot": expand(direct_drift_difference-split_drift_difference) == 0,
        "extraction_drift_survives_a_fixed_projection": (
            (extracted_derivative-frozen_derivative-drift).applyfunc(expand) == Matrix.zeros(2, 1)
            and drift != Matrix.zeros(2, 1)
        ),
        "registered_endpoint_budget_uses_the_defect_derivative_order": (
            projected_bound*endpoint == 10**28
            and projected_bound*endpoint**2/2 == Fraction(5, 10**374)
        ),
    }, {
        "scope": "FINITE_CHART_TRANSFER_AND_DIFFERENTIATED_WEAK_DEFECT_BUDGET",
        "chart_transition": "NOT_CERTIFIED",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_PREDICTOR_DEFECT_V1_REPORT_2026-12-01.md",
    ))
