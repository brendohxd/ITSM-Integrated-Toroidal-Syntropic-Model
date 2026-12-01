"""Independent normalized-action and nonlinear inversion controls."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_SCALAR_TRACE_RADIUS_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_scalar_trace_radius_v1_20261130/receipt.json"


def calculate():
    x = sp.Symbol("x", real=True)
    n, k, volume = (sp.Function(name)(x) for name in ("N","K","v"))
    velocity = sp.Matrix([sp.Function("U0")(x),sp.Function("U1")(x)])
    lapse_lift = sp.Matrix([sp.Function("B0")(x),sp.Function("B1")(x)])
    linear = sp.Matrix([sp.Function("P0")(x),sp.Function("P1")(x)])
    background = sp.Function("L0")(x)
    mass = sp.Matrix([[3,1],[1,-2]])
    u = (velocity+lapse_lift*n.diff(x))/n
    momentum = linear+mass*u
    local = background+(linear.T*u)[0]+(u.T*mass*u)[0]/2
    raw = n*local-n.diff(x)*k
    improvement = (momentum.T*lapse_lift)[0]-k
    original = raw-(momentum.T*velocity)[0]-sp.diff(n*improvement,x)
    condensed = background-((momentum-linear).T*mass.inv()*(momentum-linear))[0]/2
    normalized = (condensed-improvement.diff(x))/volume

    f, s, a, b = sp.symbols("f s a b")
    equation = a*f+s+b*(f+s)**2
    root_update = f-equation/a
    mixed = equation.diff(f).diff(s)
    fixture = root_update.subs({a:2,b:3,s:sp.Rational(1,160)})
    candidate = sp.Rational(0)
    trial_cap = sp.Rational(1,20)
    for _ in range(3):
        candidate = fixture.subs(f,candidate)
    slope_caps = [abs(fixture.diff(f).subs(f,endpoint)) for endpoint in (-trial_cap,trial_cap)]
    data = json.loads((ROOT/PARENT).read_bytes())["details"]
    source = Q(data["independent_projected_source_ball"])
    trial = Q(data["trace_solution_ball"])
    analytic = Q(data["complex_majorant_ball"])
    source_lipschitz = Q(data["uniform_trace_source_to_H3_Lipschitz_cap"])
    return {
        "exact_indefinite_affine_legendre_elimination_keeps_mixed_and_linear_terms": (
            mass.det()<0 and sp.simplify(condensed-local+(momentum.T*u)[0])==0
            and sp.simplify(condensed-(background-(momentum.T*mass.inv()*momentum)[0]/2))!=0
        ),
        "full_curvature_and_frame_improvement_cancels_lapse_gradient": (
            sp.simplify(original/(n*volume)-normalized)==0
            and sp.simplify((original+sp.diff(n*improvement,x))/(n*volume)-normalized)!=0
        ),
        "nonlinear_fixed_inverse_control_retains_mixed_second_derivative": (
            mixed==2*b and max(slope_caps)<sp.Rational(1,4)
            and abs(candidate)<trial_cap and abs(fixture.subs(f,candidate)-candidate)
            <abs(fixture.subs(f,0))
        ),
        "certified_trace_and_projected_source_scales_are_mutually_consistent": (
            0<source<=trial and source+trial<=analytic/2
            and source_lipschitz*source<=trial/4
            and data["uniform_trace_inverse_H1_to_H3"]==2*data["root_trace_inverse_H1_to_H3"]
        ),
    }, {
        "scope":"AFFINE_NORMALIZATION_LAPSE_IMPROVEMENT_AND_CONTRACTION_CONTROLS",
        "nonlinear_fixture_contraction_cap":str(max(slope_caps)),
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
