"""Verify the state-dependent Galerkin residual in the rate energy."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_nonlinear_constraint_chart_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_COMPATIBLE_GALERKIN_ENERGY_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_FULL_MIXED_TANGENT_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_DIFFERENTIATED_GEOMETRY_REMAINDER_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_LOCAL_ENERGY_AND_BACKGROUND_V1_REPORT_2026-11-29.md",
    "RES001_RTAU_FREQUENCY_SPLIT_SECOND_CHANGE_V1_REPORT_2026-11-30.md",
))


def calculate():
    x, y = sp.symbols("x y")
    energy = sp.Matrix([[2+y, x/3], [x/3, 3]])
    F = sp.Matrix([1+x, 1-y])
    basis = sp.Matrix([1, 0])
    rate = basis * (basis.dot(energy * F) / basis.dot(energy * basis))
    defect = rate - F
    state_derivative = lambda direction: energy.diff(x)*direction[0] + energy.diff(y)*direction[1]
    spatial_derivative = lambda value, direction: value.diff(x)*direction[0] + value.diff(y)*direction[1]
    eq_rate = spatial_derivative(rate, rate)
    difference = eq_rate - spatial_derivative(F, rate)
    actual = spatial_derivative(rate.dot(energy * rate), rate)
    on_shell = 2 * rate.dot(energy * spatial_derivative(F, rate))
    on_shell += rate.dot(state_derivative(F)*rate)
    correction = rate.dot(state_derivative(defect)*rate) - 2*rate.dot(state_derivative(rate)*defect)
    simple = lambda value: sp.cancel(value.subs(y, 0))

    return {
        "state_dependent_projection_is_exactly_energy_orthogonal": (
            sp.cancel(basis.dot(energy * defect)) == 0
        ),
        "differentiated_projection_keeps_metric_defect": (
            simple(basis.dot(energy*difference + state_derivative(rate)*defect)) == 0
        ),
        "actual_rate_energy_equals_on_shell_form_plus_defect_contraction": (
            simple(actual - on_shell - correction) == 0
        ),
        "energy_orthogonality_does_not_annihilate_metric_connection": simple(correction) != 0,
        "high_rate_vector_terms_are_distinct_from_continuum_state_speed": (
            simple(rate[1] - F[1]) == -1 and simple(on_shell-actual) != 0
        ),
    }, {
        "scope": "NONLINEAR_CONSTRAINED_GALERKIN_RATE_IDENTITY_AND_WEAK_METRIC_DIFFERENTIAL",
        "cutoff_independent_high_state_recovery": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
