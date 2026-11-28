"""Independent Legendre, measure and weak-form tests for trace rate."""
from fractions import Fraction as Q
from pathlib import Path
import json

import sympy as s

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_COMPENSATED_TRACE_RATE_V1_SPEC_2026-11-27.md"
PARENT = BASE + "rtau_compensated_trace_rate_v2_20261127/receipt.json"
SOURCE = "Analysis/MasterTests/rtau_compensated_trace_rate_v2.py"


def rational_binary(item):
    sign,value,exponent,_ = item
    return Q((-1)**sign*value)*Q(2)**exponent


def calculate():
    t,z = s.symbols("t z",real=True)
    N = 1+t+z
    volume = 2+t*z
    p = 3+t+2*z
    B = 1+t*z
    K = 2+z+t
    metric = 1+z*z+t
    drift = t+2*z
    u = (p-drift)/metric
    material = N*u-s.diff(N,z)*B
    # Polynomial affine ordinary action with lapse-gradient improvement.
    L = N*(metric*u*u/2+drift*u+z+t)-s.diff(N,z)*K
    F = N*(p*B-K)
    sigma = s.cancel((L-p*material-s.diff(F,z))/(N*volume))
    independent = s.cancel(((z+t)-metric*u*u/2-s.diff(p*B-K,z))/volume)
    # The velocity derivative of the density cancels in the Legendre rate.
    L_without_u_t = (s.diff(N,t)*(metric*u*u/2+drift*u+z+t)
                     +N*(s.diff(metric,t)*u*u/2+s.diff(drift,t)*u+1)
                     -s.diff(N,z,t)*K-s.diff(N,z)*s.diff(K,t))
    material_without_u_t = s.diff(N,t)*u-s.diff(N,z,t)*B-s.diff(N,z)*s.diff(B,t)
    composed = ((L_without_u_t-p*material_without_u_t-s.diff(p,t)*material-s.diff(F,z,t))
                /(N*volume)-sigma*s.diff(N*volume,t)/(N*volume))
    removed_improvement = s.diff(F,z,t)/(N*volume)
    removed_measure = sigma*s.diff(N*volume,t)/(N*volume)

    f = s.cos(z)
    principal = s.cos(z)
    test = s.Integer(1)
    mean = lambda expr:s.integrate(expr,(z,0,2*s.pi))/(2*s.pi)
    primal = mean(test*principal*s.diff(f,z,2))
    weak = -mean(s.diff(test*principal,z)*s.diff(f,z))
    wrong_weak = -mean(principal*s.diff(test,z)*s.diff(f,z))

    parent = json.loads((ROOT/PARENT).read_bytes())
    detail = parent["details"]
    cap = {k:Q(v) for k,v in detail["outward_upper"].items()}
    # Each independent cap is rounded outwards, hence permit at most
    # their aggregate rounding when reproducing the joint bound.
    local = cap["principal"]+cap["principal_spatial_derivative"]+cap["a1_t"]+cap["a0_t"]
    momentum = (cap["r_e_t_norm"]*cap["projected_trace_momentum_norm"]
                + cap["r_e_norm"]*cap["projected_trace_momentum_rate_norm"])
    valid = []
    for row in detail["initial_root_cells"]:
        valid.append(all(max(map(abs,map(rational_binary,row[k]["endpoints"])))<=cap[k]
                         for k in ("principal","a1_t","a0_t","r_e_norm","r_e_t_norm")))
    checks = {
        "material_clock_lapse_improvement_exact":s.cancel(independent-sigma)==0,
        "time_derivative_of_normalized_legendre_density_exact":
            s.cancel(composed-s.diff(independent,t))==0,
        "omitted_improvement_and_measure_both_detected_at_regular_fixture":
            removed_improvement.subs({t:0,z:1})!=0 and removed_measure.subs({t:0,z:1})!=0,
        "weak_principal_spatial_derivative_required":primal==weak==-s.Rational(1,2) and wrong_weak==0,
        "actual_signed_cells_covered_by_the_caps":len(valid)==16 and all(valid),
        "independent_weak_operator_composition":
            local+momentum < cap["normalized_compensated_trace_operator_rate_H1_Hminus1"]+Q("0.000001"),
        "actual_principal_coefficient_rate_away_from_zero":all(
            rational_binary(row["principal"]["endpoints"][0])>1 for row in detail["initial_root_cells"]),
        "all_primary_checks_and_scope_verified":
            all(c["passed"] for c in parent["checks"]) and detail["full_trace_rate_solve"]=="OPEN",
    }
    return checks,{"clock_and_free_source_rates":"OPEN","full_cross_pairing":"OPEN"}


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(SOURCE,))
