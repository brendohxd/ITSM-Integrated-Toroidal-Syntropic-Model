"""Exact state-dependent projection and comparison-rate controls."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_PLANAR_VARIATIONAL_LIMIT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_evolving_comparison_frame_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_EVOLVING_COMPARISON_FRAME_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_BUFFERED_FAST_PROJECTION_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md",
))


def calculate():
    x, y, r, dr = sp.symbols("x y r dr", real=True)
    weight = sp.Matrix([[3+x, 1+x], [1+x, 5]])
    field = sp.Matrix([1+x*x, 2+x])
    basis = sp.Matrix([1, 0])
    rate = sp.cancel(basis.dot(weight*field)/weight[0, 0])
    residual = rate*basis-field
    metric_derivative = weight.diff(x)
    sensitivity_rate = rate.diff(x)*y
    expected = basis.dot(weight*(sensitivity_rate*basis-field.diff(x)*y))
    defect_variation = y*basis.dot(metric_derivative*residual)

    error = y-r
    energy = weight[0, 0]*error**2
    exact_rate = energy.diff(x)*rate + energy.diff(y)*sensitivity_rate + energy.diff(r)*dr
    reference_force = field.diff(x)*r-basis*dr
    expected_rate = 2*error**2*basis.dot(weight*field.diff(x))
    expected_rate += error**2*metric_derivative[0, 0]*field[0]
    expected_rate += error**2*metric_derivative[0, 0]*residual[0]
    expected_rate += 2*error*basis.dot(weight*reference_force)
    expected_rate -= 2*error*(error+r)*basis.dot(metric_derivative*residual)

    anchor, initial = sp.Rational(0), sp.Rational(1, 11)
    frozen_defect = residual.subs(x, anchor)
    initial_metric = weight.subs(x, initial)
    change = (rate.subs(x, initial)-rate.subs(x, anchor))*basis
    expected_initial = initial_metric*(field.subs(x, initial)-field.subs(x, anchor))
    initial_correction = (initial_metric-weight.subs(x, anchor))*frozen_defect

    return {
        "exact_sensitivity_has_nonzero_projection_metric_defect": (
            sp.cancel(expected+defect_variation) == 0 and sp.cancel(expected) != 0
        ),
        "forced_energy_keeps_metric_drift_and_reference_defect": (
            sp.cancel(exact_rate-expected_rate) == 0
            and sp.cancel(error*r*basis.dot(metric_derivative*residual)) != 0
        ),
        "initial_rate_reuses_prepared_metric_with_exact_correction": (
            (basis.dot(initial_metric*change-expected_initial+initial_correction) == 0)
            and basis.dot(initial_correction) != 0
        ),
        "comparison_force_cannot_delete_reference_motion": (
            sp.cancel(basis.dot(weight*reference_force-weight*field.diff(x)*r)+dr*weight[0, 0]) == 0
        ),
    }, {
        "scope": "FINITE_SENSITIVITY_IDENTITIES_FOR_COMPATIBLE_DIFFERENCE_LIMIT",
        "physical_validity_window": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
