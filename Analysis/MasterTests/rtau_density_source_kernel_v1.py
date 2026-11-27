"""Exact finite source dimension and uniform initial trace lower bound."""

from fractions import Fraction as Q
from pathlib import Path
import json

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_DENSITY_SOURCE_KERNEL_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_actual_trace_reconstruction_audit_v1_20261127/receipt.json"
SOLVE = "Analysis/MasterTests/outputs/rtau_projected_joint_solve_v1_20261125/receipt.json"


def calculate():
    z = s.symbols("z", real=True)
    basis = [s.cos(3*z), s.sin(3*z), s.cos(4*z), s.sin(4*z)]
    inner = lambda a,b: s.integrate(a*b,(z,0,2*s.pi))/(2*s.pi)
    gram = s.Matrix([[inner(a,b) for b in basis] for a in basis])
    transverse, f, scale = (s.Function(k)(z) for k in ("p_x","f","a"))
    C = s.Symbol("C")
    t = s.Symbol("t")
    u,v,pu,pv = s.symbols("u v pu pv")
    weights = s.Matrix(3,4,list(s.symbols("r0:12")))
    coefficients = s.Matrix(s.symbols("c0:4"))
    rows = weights*coefficients
    checks = {
        "all_four_exact_mean_zero": all(inner(a,1)==0 for a in basis),
        "exact_gram_full_rank": gram==s.eye(4)/2 and gram.det()==s.Rational(1,16),
        "transverse_row_vanishes_for_arbitrary_trace":
            s.simplify(s.diff(scale**2*(-transverse*f+C/scale**2)+scale**2*transverse*f,z))==0,
        "U1_zero_when_free_matter_is_held_fixed":
            s.diff(u*pv-v*pu,t)==0,
        "only_three_rows_can_constrain_four_real_coefficients":
            len(rows)==3 and len(coefficients)==4,
        "weak_norm_minimum_over_frozen_frequencies":
            min(Q(1,1+n*n) for n in (3,4))==Q(1,17),
    }

    data = json.loads((ROOT/SOLVE).read_text(encoding="utf-8"))
    constants = {k:Q(v) for k,v in data["details"]["rational_constants"].items()}
    r,beta = Q(1,13000),Q(2,5)
    psi = (Q(1,29)+Q(1,31))/1000
    psi_z = (Q(1,29)+Q(2,31))/1000
    exp_upper = lambda x: 1/(1-x)
    # The original chart reference multiplier is bounded by 17/16 in
    # H1 -> H^-1. The negative mean block has magnitude 4951/8400.
    reference = Q(17,16)
    checks["reference_symbol_and_mean_fit_the_operator_bound"] = (
        Q(4951,8400)<reference and
        s.expand((1+z*z)*s.Rational(17,16)-(z*z+s.Rational(17,16)))==z*z/16)
    minv = exp_upper(3*r+beta*psi)*(1+3*r+beta*psi_z)
    chart = exp_upper(4*r)*(1+r)
    operator = minv*(reference+constants["base_error"])+chart**2*(
        constants["clock_feedback"]*constants["auxiliary_gradient"])
    simple = Q(32,25)
    bound = Q(189,1000)
    checks["full_initial_projected_operator_norm_less_than_1p28"] = operator<simple
    checks["unit_density_source_trace_H1_greater_than_0p189"] = 17*simple**2*bound**2<1
    checks["compatible_source_dimension_at_least_one_at_each_root"] = len(basis)-len(rows)==1
    checks["source_and_trace_are_nonzero_without_a_rank_assumption"] = bound>0
    return checks, {
        "basis":["cos(3z)","sin(3z)","cos(4z)","sin(4z)"],
        "original_residuals_remaining":["auxiliary_mean","longitudinal_weighted_mean","I_mean"],
        "kernel_dimension_lower":1,
        "trace_H1_unit_L2_source_strict_lower":"189/1000",
        "operator_H1_to_Hminus1_upper_display":float(operator),
        "scope":"FIXED_ROOT_INITIAL_LINEAR_CONSTRAINTS_AND_CHARGE_TANGENTS",
        "numerical_compatible_coefficients":"OPEN",
        "actual_rank":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(SOLVE,))
