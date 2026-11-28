"""First-jet longitudinal momentum and mean terms for the prepared tests."""
from pathlib import Path
import json

import mpmath as mp
import sympy as s

from r4c1_canonical_density_factory_v1 import prepare
from rtau_actual_trace_reconstruction_v1 import first_differential_only, report
from rtau_actual_auxiliary_oracle_v1 import endpoint, upper_abs
from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
B = "Analysis/MasterTests/outputs/"
SPEC = "Theory/Gates/RES-001/RES001_RTAU_LONGITUDINAL_LIFT_DRIFT_V1_SPEC_2026-11-27.md"
PARENT = B + "rtau_auxiliary_lift_drift_audit_v1_20261127/receipt.json"
AUX = B + "rtau_auxiliary_lift_drift_v1_20261127/receipt.json"
TRACE_DRIFT = B + "rtau_trace_momentum_drift_v2_20261109/receipt.json"
LIFT_CELLS = B + "rtau_strong_constraint_lift_v4_20261104/receipt.json"
CLOCK = B + "r4c1_rtau_clock_density_v3_attempt_01/summary.json"
SOLVE = B + "rtau_projected_joint_solve_v1_20261125/receipt.json"
iv = mp.iv


def load(path):
    return json.loads((ROOT / path).read_bytes())


def decode(pair):
    return iv.mpf([mp.mpf(tuple(term)) for term in pair])


def exact():
    z,t = s.symbols("z t", real=True)
    a,p,f,P,clock,pi,xi,W = (s.Function(label)(z) for label in
                             ("a","p_bg","f","P_free","clock","pi","xi","W"))
    D = lambda x:s.diff(x,z)
    z_mom = p*f/2+W/a
    original = D(2*a*a*z_mom)-D(a*a)*(z_mom+P)-p*D(a*a*f)-pi*D(clock)-xi*s.Symbol("s")
    R = (D(a)*p-a*D(p))/2
    h = R*f+pi*D(clock)/(2*a)+xi*s.Symbol("s")/(2*a)+D(a)*P
    checks = {"direct_original_longitudinal_euler_row":s.simplify(original-2*a*(D(W)-h))==0}

    hjet,etajet = (s.Function(name)(t) for name in ("n","eta"))
    q,u = (s.Function(name)(t) for name in ("q","mean_u"))
    mean_c = (etajet-hjet)/u
    checks["original_mean_derivative_normalization"] = (
        s.simplify(s.diff(u*mean_c+hjet,t)-s.diff(etajet,t))==0
        and s.simplify(s.diff(mean_c,t)-(s.diff(etajet,t)-s.diff(hjet,t)-s.diff(u,t)*mean_c)/u)==0
    )

    c3,c4,d3,d4,H = s.symbols("c3 c4 d3 d4 H",real=True)
    w = c3*s.sin(3*z)+c4*s.sin(4*z)
    c = d3*s.sin(3*z)/3+d4*s.sin(4*z)/4
    radius = s.Rational(1,13000)
    alpha = s.Rational(1,31000)
    lz = -radius*s.sin(z)
    Lt = H+alpha*s.cos(2*z)
    s0 = -s.sin(z)/29000-2*s.sin(2*z)/31000
    st = -3*s.sin(3*z)/47000
    mean = lambda expr:s.integrate(s.expand_trig(expr),(z,0,2*s.pi))/(2*s.pi)
    B_fixed = -radius*alpha*c3/4
    G_fixed = d3*(-s.Rational(3,47000)+alpha/58000)/12+d4*alpha/(16*31000)
    checks["fixed_canonical_ordinary_momentum_partner_rate"] = (
        s.expand(mean((D(Lt)+Lt*lz)*w)-B_fixed)==0)
    checks["fixed_canonical_quartic_momentum_partner_rate"] = (
        s.expand(mean((st-Lt*s0)*c/2)-G_fixed)==0)
    checks["comoving_rescalings_shift_the_bookkeeping_rate"] = (
        mean(D(Lt)*w)==0 and mean(st*c/2)==-d3/s.Integer(188000) and
        B_fixed!=0 and s.expand(G_fixed+d3/s.Integer(188000))!=0
    )
    checks["raw_momentum_source_means_vanish_initially"] = (
        mean(lz*w)==0 and mean(s0*c/2)==0)
    checks["fixed_source_normalization_uniform_partner_caps"] = (
        2*B_fixed.coeff(c3)**2<s.Rational("0.000000001")**2 and
        2*(G_fixed.coeff(d3)**2+G_fixed.coeff(d4)**2)<s.Rational("0.00000753")**2)
    return checks, {"B":str(B_fixed),"G":str(G_fixed)}


def actual():
    mp.mp.dps, iv.dps = 100,60
    env = prepare()
    mp.mp.dps, iv.dps = 100,60
    J = env["J"]
    Rt_receipt = load(TRACE_DRIFT)
    trace_cells = Rt_receipt["cell_enclosures"]
    grid = load(LIFT_CELLS)["cells"]
    assert len(trace_cells)==len(grid)==16
    third_hi = endpoint(decode(load(CLOCK)["whole_circle_third_shift_bound"]),1)
    spatial_box = iv.mpf([-third_hi,third_hi])
    k, kt = [], []
    with first_differential_only(env["D"]):
        for cell in grid:
            y,_ = env["state"](J.variable(decode(cell["z"])),True,[spatial_box]*3)
            action = env["evaluate"](y)
            gradient = env["gradient"]
            a = y[0]**mp.mpf(".5")
            Lambda = y[14]/(2*y[0])
            psi_momentum = gradient(action,26).c[0]
            psi_momentum_t = gradient(action,12).c[0]-gradient(action,40).c[1]
            k.append(psi_momentum/(2*a.c[0]))
            kt.append((psi_momentum_t-Lambda.c[0]*psi_momentum)/(2*a.c[0]))
    R_max = max(endpoint(upper_abs(decode(c["R"])),1) for c in trace_cells)
    Rt_max = endpoint(decode(Rt_receipt["bounds_binary"]["Rt_Linfinity"]),1)
    sup = lambda objects:max(endpoint(upper_abs(q),1) for q in objects)
    # The constant is subtracted only in the global mean; d and d_t
    # have zero coordinate mean in this chart.
    center = lambda xs:iv.mpf(min(endpoint(x,0) for x in xs))/2+iv.mpf(max(endpoint(x,1) for x in xs))/2
    k_spread, kt_spread = (sup([x-center(vals) for x in vals]) for vals in (k,kt))
    f_A = iv.mpf("0.11726")
    d_A = f_A * iv.mpf(load(SOLVE)["details"]["rational_constants"]["auxiliary_gradient"])
    d_A_rate = iv.mpf(load(AUX)["details"]["ordinary_fixed_trace_clock_derivative_rate_norm_interval"][1])
    mean_A_coeff = iv.mpf(Rt_max)*f_A+iv.mpf(kt_spread)*d_A
    mean_A_with_fixed_clock = mean_A_coeff+iv.mpf(k_spread)*d_A_rate
    mean_F_coeff = iv.mpf(Rt_max)*iv.mpf("8.4")/iv.sqrt(2)+iv.mpf(kt_spread)
    whole_A_coeff = iv.mpf(Rt_max)*f_A+iv.mpf(sup(kt))*d_A
    whole_F_coeff = iv.mpf(Rt_max)*iv.mpf("8.4")/iv.sqrt(2)+iv.mpf(sup(kt))

    def rounded_upper(value):
        return str(mp.ceil(endpoint(iv.mpf(value)*10**10,1))/10**10)

    details = {
        "R_abs":rounded_upper(R_max),"R_t_abs":rounded_upper(Rt_max),
        "pi_over_2a_abs":rounded_upper(sup(k)),"pi_over_2a_t_abs":rounded_upper(sup(kt)),
        "pi_over_2a_t_about_constant_abs":rounded_upper(kt_spread),
        "mean_A_coefficient_upper":rounded_upper(mean_A_coeff),
        "mean_A_including_fixed_trace_clock_upper":rounded_upper(mean_A_with_fixed_clock),
        "mean_F_coefficient_upper":rounded_upper(mean_F_coeff),
        "whole_source_A_coefficient_L2_upper":rounded_upper(whole_A_coeff),
        "whole_source_F_coefficient_L2_upper":rounded_upper(whole_F_coeff),
        "clock_momentum_coefficient_rate_cells":[report(q) for q in kt],
    }
    checks = {
        "whole_original_root_and_periodic_partition_retained":len(kt)==16 and third_hi>0,
        "inherited_momentum_rate_rows_verified":all(c["passed"] for c in Rt_receipt["checks"]),
        "finite_actual_coefficient_and_residual_bounds":all(
            mp.isfinite(x) for x in (R_max,Rt_max,k_spread,kt_spread,sup(k),sup(kt))),
        "ordinary_longitudinal_mean_drift_component_bounded":endpoint(mean_A_with_fixed_clock,1)<mp.mpf(".01"),
        "quartic_longitudinal_mean_drift_component_bounded":endpoint(mean_F_coeff,1)<mp.mpf("2"),
    }
    return checks, details


def calculate():
    checks, harmonics = exact()
    evaluated, details = actual()
    checks.update(evaluated)
    details["fixed_free_slot_momentum_partner_mean_coefficients"] = harmonics
    details["remaining_projected_trace_clock_free_slot_rates"] = "OPEN"
    details["full_cross_pairing"] = "OPEN"
    return checks, details


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,(AUX,TRACE_DRIFT,LIFT_CELLS,CLOCK,SOLVE))
