"""Independent weighted, projected-solve and interval checks."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_CLOCK_JOINT_TRACE_RATE_V1_SPEC_2026-11-27.md"
PARENT = BASE + "rtau_clock_joint_trace_rate_v1_20261127/receipt.json"
SOURCE = "Analysis/MasterTests/rtau_clock_joint_trace_rate_v1.py"


def binary(item):
    sign,n,e,_ = item
    return (-1)**sign*Q(n)*Q(2)**e


def calculate():
    t = s.Symbol("t", real=True)
    wt = s.Matrix([2*(1-t),3*(1-2*t),1*(1-3*t)])
    mean = sum(wt)
    T = s.diag(*wt)-wt*wt.T/mean
    at = lambda X:X.subs(t,0).applyfunc(s.cancel)
    T0,T1 = at(T),at(T.diff(t))
    # A rational fixture with variable weights tests the true sign
    # constraints on the changing weighted covariance.
    psd = lambda M:all(M.extract(indices,indices).det()>=0
                             for indices in ((0,), (1,), (2,), (0,1), (0,2), (1,2), (0,1,2)))
    incorrect = s.diag(*at(wt.diff(t)))

    L = s.Matrix([[3+t,1-t],[1+2*t,2-t]])
    ell = s.Matrix([[1+t,2-t]])
    seed = L.subs(t,0)*s.Matrix([-2,1])
    pivot_direction = s.Matrix([0,1])
    fixed_inverse = L.inv()*seed
    pivot_trace = L.inv()*pivot_direction
    corrected = fixed_inverse-pivot_trace*(ell*fixed_inverse)[0]/(ell*pivot_trace)[0]
    derivative = at(fixed_inverse.diff(t))
    correction = at(corrected.diff(t))
    ell_rate_r = at((ell*fixed_inverse).diff(t))[0]
    q = at(pivot_trace)*(ell_rate_r/at(ell*pivot_trace)[0])

    parent = json.loads((ROOT/PARENT).read_bytes())
    d = parent["details"]
    caps = {k:Q(v) for k,v in d["upper"].items()}
    lower_force = min(binary(x["Fpp"]["endpoints"][0]) for x in d["clock_rate_intervals"])
    lower_Y = min(binary(x["Y"]["endpoints"][0]) for x in d["clock_rate_intervals"])
    alpha_rate = max(abs(binary(v)) for x in d["clock_rate_intervals"]
                         for v in x["alpha_t"]["endpoints"])
    checks = {
        "time_varying_weight_matrix_order":psd(T1+3*T0) and psd(-T0-T1),
        "freezing_weighted_mean_terms_fails_on_constant":incorrect*s.ones(3,1)!=s.zeros(3,1)
            and T1*s.ones(3,1)==s.zeros(3,1),
        "exact_fixed_source_weak_solve_derivative":at(L)*derivative+at(L.diff(t))*at(fixed_inverse)==s.zeros(2,1),
        "event_correction_preserves_initial_solution":at(corrected)==at(fixed_inverse),
        "correction_cancels_moving_mean_rate":at((ell*corrected).diff(t))==s.zeros(1,1)
            and correction==derivative-q,
        "positive_tangent_branch_continuum_cells":len(d["clock_rate_intervals"])==16
            and lower_force>Q("2.99") and lower_Y>Q("1.9e-11"),
        "alpha_rate_cap_verified_against_binary_rates":alpha_rate<=caps["alpha_t_Linf"],
        "rate_bound_and_open_numeric_field_scope":caps["fixed_ordinary_projected_trace_rate_upper"]<12
            and d["full_numeric_ordinary_rate_field"]=="OPEN",
        "root_model_flags_held":parent["physics_pass"] is False and parent["gate_effect"]=="NONE",
    }
    return checks,{"full_cross_block":"OPEN"}


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(SOURCE,))
