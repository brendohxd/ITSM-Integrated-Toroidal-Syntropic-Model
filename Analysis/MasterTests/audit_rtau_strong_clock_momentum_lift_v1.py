"""Independent periodic controls for the nonlinear clock and momentum lifts."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_STRONG_CLOCK_MOMENTUM_LIFT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_strong_clock_momentum_lift_v1_20261130/receipt.json"


def calculate():
    x = sp.Symbol("x", real=True)
    w = 1+sp.cos(x)/10
    mean = lambda expression: sp.integrate(sp.expand(expression),(x,0,2*sp.pi))/(2*sp.pi)
    clock_flux = sp.cos(x)
    volume = 1/w
    z_field = w*(sp.sin(x)+sp.Rational(3,7))
    weighted_constant = -mean(w*clock_flux)/mean(w)
    slope = w*(clock_flux+weighted_constant)
    raw_auxiliary = -volume*z_field-sp.diff(slope/w,x)

    eta = sp.Matrix([sp.Rational(2,7),0,-sp.Rational(1,9)])
    weight = sp.diag(w,w,w**2)
    source_mean = sp.Rational(1,6)
    j0 = sp.cos(x)+source_mean
    primitive = (1-source_mean/10)*sp.sin(x)
    vm = sp.Matrix([sp.cos(x),0,primitive])
    uncorrected_normalized_mean = None
    columns = []
    for cross in (sp.Rational(1,7), sp.Rational(1,5)):
        h = sp.Matrix([[w**-2+cross**2,cross,0],[cross,1,0],[0,0,1]])
        a = (sp.diag(1,1,2)*h).T.inv().applyfunc(sp.cancel)
        mean_map = (weight*a).applyfunc(mean)
        missing_constant = (weight*a*vm).applyfunc(mean)
        k = mean_map.inv()*(eta-missing_constant)
        e = a*(vm+k)
        columns.append((a,mean_map,e,(weight*e).applyfunc(mean)))
        uncorrected_normalized_mean = missing_constant
    a1, l1, e1, mean1 = columns[0]
    a2, _, e2, mean2 = columns[1]
    g = ((a1-a2)*a2.inv()*e2).applyfunc(sp.cancel)
    delta = g-a1*l1.inv()*(weight*g).applyfunc(mean)

    coupled = sp.Matrix([[7,2],[3,5]])
    rhs = sp.Matrix([1,0])
    trace_only = 1/(7-sp.Rational(6,5))
    data = json.loads((ROOT/PARENT).read_bytes())["details"]
    return {
        "auxiliary_flux_restores_periodicity_and_retains_original_mean": (
            mean(slope)==0 and mean(w*clock_flux)!=0
            and sp.simplify(raw_auxiliary)==-sp.Rational(3,7)
            and weighted_constant==-sp.Rational(1,20)
        ),
        "primitive_uses_original_mean_defect_profile": (
            sp.simplify(sp.diff(primitive,x)-(j0-w*mean(j0)))==0
            and sp.diff(sp.sin(x)-primitive,x)!=0
        ),
        "non_diagonal_original_momentum_weights_require_nonzero_correction": (
            mean1==mean2==eta and uncorrected_normalized_mean!=eta
            and (delta-e1+e2).applyfunc(sp.simplify)==sp.zeros(3,1)
        ),
        "strong_trace_reduction_keeps_auxiliary_feedback": (
            (coupled.inv()*rhs)[0]==trace_only and trace_only!=sp.Rational(1,7)
            and Q(data["sufficient_input_radius_with_trace_supplied"])
            *data["combined_reconstructed_field_lipschitz_cap"]<Q(1,10**17)
        ),
    }, {
        "scope":"NONDIAGONAL_PERIODIC_WEIGHTED_LIFT_AND_TRACE_SCHUR_CONTROLS",
        "original_auxiliary_mean":str(sp.simplify(raw_auxiliary)),
        "wrong_slope_mean_without_weighted_constant":str(mean(w*clock_flux)),
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
