"""Separate exact controls on the prepared reconstruction's equations."""

from fractions import Fraction as Q
from pathlib import Path
import json

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ACTUAL_TRACE_RECONSTRUCTION_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_actual_trace_reconstruction_v1_20261127/receipt.json"
SOLVE = "Analysis/MasterTests/outputs/rtau_projected_joint_solve_v1_20261125/receipt.json"


def calculate():
    z = s.symbols("z",real=True)
    a,P,f,W,p_x = [s.Function(n)(z) for n in ("a","P","f","W","p_x")]
    C,m = s.symbols("C m")
    D = lambda g: s.diff(g,z)
    e = P*f/2+(W+C)/a
    longitudinal = D(2*a**2*e)-D(a**2)*e-P*D(a**2*f)
    R = (D(a)*P-a*D(P))/2
    checks = {
        "full_longitudinal_momentum_identity": s.simplify(longitudinal-2*a*(D(W)-R*f))==0,
        "longitudinal_omitted_range_violates_original_row":
            s.simplify(longitudinal.subs(D(W),R*f-m)+2*a*m)==0,
        "transverse_momentum_original_zero":
            s.simplify(D(a**2*(-p_x*f+C/a**2)+a**2*p_x*f))==0,
    }
    dp0,dp1,dq0,dq1,p0,p1,q0,q1,t = s.symbols("dp0 dp1 dq0 dq1 p0 p1 q0 q1 t")
    Q1 = (q0+t*dq0)*(p1+t*dp1)-(q1+t*dq1)*(p0+t*dp0)
    checks["matter_phase_charge_zero_for_frozen_matter_and_free_momentum"] = (
        s.diff(Q1,t).subs({dp0:0,dp1:0,dq0:0,dq1:0})==0)
    trial = s.Rational(16,161)*s.cos(3*z)
    checks["exact_trial_solves_reference_not_actual_equation"] = (
        s.simplify(-D(D(trial))+s.Rational(17,16)*trial-s.cos(3*z))==0)
    checks["exact_trial_H1_norm_squared"] = (
        s.integrate(trial**2+D(trial)**2,(z,0,2*s.pi))/(2*s.pi)==5*s.Rational(16,161)**2)

    u,slope,p,K,A,gamma,vz,Y = s.symbols("u slope p K A gamma vz Y",positive=True)
    Rp,Rs,Rps = s.symbols("Rp Rs Rps",real=True)
    ds,dp = s.symbols("ds dp",real=True)
    force_y = Y+2*Rp*dp+2*Rs*ds+2*Rps*dp*ds
    force = K*(u+gamma*dp+vz*ds)**2/2-A*force_y**s.Rational(3,2)
    force_ps = s.diff(force,dp,ds).subs({ds:0,dp:0})
    expected = K*gamma*vz-3*A*(s.sqrt(Y)*Rps+Rp*Rs/s.sqrt(Y))
    checks["mixed_force_derivative_includes_root_and_metric_cross_terms"] = (
        s.simplify(force_ps-expected)==0)

    data = json.loads((ROOT/PARENT).read_text(encoding="utf-8"))
    details = data["details"]
    rows = details["rows_original_chart"]

    def endpoint(item):
        sign, significant, exponent, _ = item
        return (-1)**sign*significant*Q(2)**exponent

    def bounds(row):
        return tuple(map(endpoint,row["endpoints"]))

    error = Q(details["trace_H1_error_upper"])
    lower = error>=0 and error**2 < 5*Q(16,161)**2
    rejections = [name for name, row in rows.items()
                  if bounds(row)[0]>0 or bounds(row)[1]<0]
    checks["trace_nonzero_flag_follows_exact_norm_comparison"] = (
        lower == details["nonzero_trace_certified"])
    checks["range_status_follows_original_rows"] = (
        details["compatibility"]==("REJECTED" if rejections else "INCONCLUSIVE"))
    checks["three_exact_zero_rows_exported"] = all(
        bounds(rows[name])==(0,0)
        for name in ("momentum_x_mean","momentum_y_mean","U1_mean"))
    checks["main_checks_pass"] = all(item["passed"] for item in data["checks"])

    # Bound the same trial in H^-1 with the inherited whole-root operator
    # norm instead of reproducing the interval-integrated L2 residual.
    parent = json.loads((ROOT/SOLVE).read_text(encoding="utf-8"))
    constants = {k:Q(v) for k,v in parent["details"]["rational_constants"].items()}
    r, beta = Q(1,13000), Q(2,5)
    psi = (Q(1,29)+Q(1,31))/1000
    psi_z = (Q(1,29)+Q(2,31))/1000
    exp_upper = lambda x: 1/(1-x)
    m_dev = exp_upper(3*r+beta*psi)-1
    minv_mult = (1+m_dev)*(1+3*r+beta*psi_z)
    chart = exp_upper(4*r)*(1+r)
    f_upper = Q(223,1000)
    w_upper = Q(71,100)
    checks["reference_trial_bounds_exact"] = f_upper**2 > 5*Q(16,161)**2 and w_upper**2>Q(1,2)
    local_bound = minv_mult*(constants["base_error"]*f_upper+m_dev*w_upper)
    clock_bound = chart**2*constants["clock_feedback"]*constants["auxiliary_gradient"]*f_upper
    analytic_error = chart*constants["joint_green"]*(local_bound+clock_bound)
    checks["whole_root_Hminus1_control_certifies_nonzero_trace"] = (
        analytic_error**2 < 5*Q(16,161)**2)
    return checks, {
        "scope":"ANALYTIC_IDENTITIES_AND_RECEIPT_INTERPRETATION",
        "independently_checked_original_rows":["momentum_x_mean","momentum_y_mean","U1_mean"],
        "nonzero_trace_certified":lower,
        "separate_whole_root_trace_error_upper":float(analytic_error),
        "whole_root_trace_error_exact_rational":str(analytic_error),
        "rows_excluding_zero":rejections,
        "independent_interval_re_evaluation":"NOT_PERFORMED",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(SOLVE,))
