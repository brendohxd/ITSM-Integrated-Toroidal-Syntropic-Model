"""Independent Fourier and weighted-mean audit of the prepared lift rates."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
BASE = "Analysis/MasterTests/outputs/"
SPEC = "Theory/Gates/RES-001/RES001_RTAU_LONGITUDINAL_LIFT_DRIFT_V1_SPEC_2026-11-27.md"
PARENT = BASE + "rtau_longitudinal_lift_drift_v1_20261127/receipt.json"
SOURCE = "Analysis/MasterTests/rtau_longitudinal_lift_drift_v1.py"
SOLVE = BASE + "rtau_projected_joint_solve_v1_20261125/receipt.json"
AUX = BASE + "rtau_auxiliary_lift_drift_v1_20261127/receipt.json"


def read(path):
    return json.loads((ROOT/path).read_bytes())


def dyadic(ep):
    sg, n, power, _ = ep
    return Q((-1)**sg*n)*Q(2)**power


def calculate():
    x,t = s.symbols("x t",nonzero=True)
    c3,c4,d3,d4,H = s.symbols("c3 c4 d3 d4 H",real=True)
    sin = lambda n:(x**n-x**-n)/(2*s.I)
    cos = lambda n:(x**n+x**-n)/2
    w = c3*sin(3)+c4*sin(4)
    chi = d3*sin(3)/3+d4*sin(4)/4
    h = H+cos(2)/31000
    d = lambda p:s.I*x*s.diff(p,x)
    mean = lambda p:s.expand(p).coeff(x,0)
    b = mean((d(h)-h*sin(1)/13000)*w)
    g = mean((d(cos(3)/47000)-h*d(cos(1)/29000+cos(2)/31000))*chi)/2
    # Test the exact variation of an independently normalized inverse
    # when the weight changes at fixed zero mean. Nonzero means remain explicit.
    w0,w1 = 1+t,2-2*t
    y0,y1 = 3-2*t,1+3*t
    eta = 5+t
    c = (2*eta-w0*y0-w1*y1)/(w0+w1)
    q = [w0*(y0+c),w1*(y1+c)]
    frozen = [w0*(y0+c.subs(t,0)),w1*(y1+c.subs(t,0))]
    parent = read(PARENT)
    out = parent["details"]
    evidence = out["fixed_free_slot_momentum_partner_mean_coefficients"]

    d_A=Q("0.11726")*Q(read(SOLVE)["details"]["rational_constants"]["auxiliary_gradient"])
    d_A_t=Q(read(AUX)["details"]["ordinary_fixed_trace_clock_derivative_rate_norm_interval"][1])
    m=Q(out["R_t_abs"])*Q("0.11726")
    spans=[list(map(dyadic,q["endpoints"])) for q in out["clock_momentum_coefficient_rate_cells"]]
    low=min(x[0] for x in spans)
    high=max(x[1] for x in spans)
    bound=(high-low)/2
    # Separate conservative outward check, allowing rounding of both
    # independently reported maxima.
    mean_bound=m+(bound+Q(1,10**10))*d_A+Q(out["pi_over_2a_abs"])*d_A_t

    checks = {
        "exact_laurent_ordinary_partner_rate":s.expand(b-s.sympify(evidence["B"],locals={"c3":c3,"c4":c4}))==0,
        "exact_laurent_quartic_partner_rate":s.expand(g-s.sympify(evidence["G"],locals={"d3":d3,"d4":d4}))==0,
        "differentiated_weighted_normalization_exact":s.cancel((q[0]+q[1])/2-eta)==0,
        "omission_of_moving_normalizer_fails":s.diff((frozen[0]+frozen[1])/2-eta,t).subs(t,0)!=0,
        "whole_prepared_clock_rate_cells_represented":len(spans)==16 and low<high,
        "centered_clock_rate_spread_control":bound<Q(out["pi_over_2a_t_about_constant_abs"])+Q(1,10**10),
        "separate_ordinary_mean_budget":mean_bound<Q("0.01"),
        "scope_remains_a_reconstruction_component":parent["physics_pass"] is False and
            out["full_cross_pairing"]=="OPEN",
    }
    return checks,{"full_cross_pairing":"OPEN","independent_ordinary_mean_upper":"0.01"}


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(SOURCE,SOLVE,AUX))
