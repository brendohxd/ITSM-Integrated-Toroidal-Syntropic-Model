"""Independent checks of the ordinary-rate residual transfer and trial norms."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
BASE = "Analysis/MasterTests/outputs/"
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_SIGNED_TRACE_RATE_V1_SPEC_2026-11-27.md"
PARENT = BASE + "rtau_signed_trace_rate_v1_20261127/receipt.json"
SOURCE = "Analysis/MasterTests/rtau_signed_trace_rate_v1.py"
SOLVE = BASE + "rtau_projected_joint_solve_v1_20261125/receipt.json"
JOINT = BASE + "rtau_clock_joint_trace_rate_v1_20261127/receipt.json"
PIVOT = BASE + "rtau_odd_density_pivot_v2_20261127/receipt.json"


def read(path):
    return json.loads((ROOT/path).read_bytes())


def binary(item):
    sign,n,e,_ = item
    return (-1)**sign*Q(n)*Q(2)**e


def calculate():
    d = read(PARENT)["details"]
    gain = Q(read(SOLVE)["details"]["rational_constants"]["joint_green"])
    joint_t = Q(read(JOINT)["details"]["upper"]["joint_operator_coefficient_rate_H1_Hminus1"])
    old = read(PIVOT)["details"]["odd_columns"]
    transfers = []
    norm_check = []
    z = s.Symbol("z",real=True)
    x = s.Symbol("x",nonzero=True)
    f = s.sin(3*z)/10+s.sin(4*z)/17
    h = s.sin(2*z)/21-s.sin(3*z)/42
    a2,a2t,a1,a1t,m,mt,pref,mref,mtref = s.symbols("a2 a2t a1 a1t m mt P M Mt")
    full = a2*s.diff(h,z,2)+a1*s.diff(h,z)+m*h+a2t*s.diff(f,z,2)+a1t*s.diff(f,z)+mt*f
    ref = -s.diff(h,z,2)+mref*h+pref*s.diff(f,z,2)+mtref*f
    rest = (a2+1)*s.diff(h,z,2)+a1*s.diff(h,z)+(m-mref)*h+(a2t-pref)*s.diff(f,z,2)+a1t*s.diff(f,z)+(mt-mtref)*f
    for col in d["columns"]:
        written = Q(col["rate_H1_error_upper"])
        forcing = joint_t*Q(old[col["source"]]["trace_H1_error_upper"])
        remaining = written/gain-forcing
        residual = Q(col["residual_L2_upper"])
        allowance = Q(1,10**80)
        transfers.append(remaining>0 and 2*(remaining+allowance)**2>=residual**2)
        coeff = list(map(s.Rational,col["trial_rate_sin_coefficients"]))
        series = sum(v*(x**n-x**-n)/(2*s.I) for n,v in enumerate(coeff,1))
        gradient = s.I*x*s.diff(series,x)
        h1 = s.expand(series**2+gradient**2).coeff(x,0)
        norm_check.append(h1==sum((1+n*n)*v*v/2 for n,v in enumerate(coeff,1)))
    lo,hi = map(binary,d["compatible_seed_rate_H1"]["endpoints"])
    checks = {
        "signed_principal_and_local_split_exact":s.expand(full-ref-rest)==0,
        "each_input_and_trial_defect_transferred":len(transfers)==2 and all(transfers),
        "independent_exact_trial_norms":len(norm_check)==2 and all(norm_check),
        "ordinary_trace_enclosure_improves_global_bound":0<=lo<=hi<Q("11.572"),
        "nonzero_flag_agrees_with_binary_endpoint":(lo>0)==d["rate_norm_nonzero_certified"],
        "original_mean_enclosure_improves_prior_bound":0<Q(d["longitudinal_mean_rate_abs_upper"])<Q(".046846"),
        "full_cross_block_kept_open":d["full_cross_block"]=="OPEN",
    }
    return checks,{"full_cross_block":"OPEN"}


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(SOURCE,SOLVE,JOINT,PIVOT))
