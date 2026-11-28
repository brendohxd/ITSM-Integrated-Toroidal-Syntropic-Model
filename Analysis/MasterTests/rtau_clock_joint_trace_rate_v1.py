"""Prepared compensated clock derivative and projected ordinary trace first jet."""
from fractions import Fraction as Q
import json
from pathlib import Path

import mpmath as mp
import sympy as s

from r4c1_canonical_density_factory_v1 import prepare
from rtau_actual_auxiliary_oracle_v1 import endpoint, upper_abs
from rtau_actual_trace_reconstruction_v1 import report
from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
BASE = "Analysis/MasterTests/outputs/"
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_CLOCK_JOINT_TRACE_RATE_V1_SPEC_2026-11-27.md"
PARENT = BASE + "rtau_compensated_trace_rate_audit_v1_20261127/receipt.json"
TRACE = BASE + "rtau_compensated_trace_rate_v2_20261127/receipt.json"
LONG = BASE + "rtau_longitudinal_lift_drift_v1_20261127/receipt.json"
GRIDS = BASE + "rtau_strong_constraint_lift_v4_20261104/receipt.json"
AUX = BASE + "rtau_auxiliary_lift_drift_v1_20261127/receipt.json"
SOLVE = BASE + "rtau_projected_joint_solve_v1_20261125/receipt.json"
MATRIX = BASE + "rtau_density_residual_matrix_v1_20261127/receipt.json"
iv = mp.iv


def load(path):
    return json.loads((ROOT/path).read_bytes())


def decode(pair):
    return iv.mpf([mp.mpf(tuple(x)) for x in pair])


def rational(x):
    q = Q(x)
    return iv.mpf(q.numerator)/q.denominator


def sup(items):
    return iv.mpf(max(endpoint(upper_abs(v),1) for v in items))


def exact():
    p,g,w,K,A = s.symbols("p gamma Vz K A", real=True)
    Z,h,ss = s.symbols("Y_pp Y_ps Y_ss",real=True)
    d = s.Symbol("d",real=True)
    Y = Z*p**2+2*h*p*d+ss*d**2
    F = K*(g*p+w*d)**2/2-A*Y**s.Rational(3,2)
    v_dot_r = Z*p+h*d
    s_dot_r = h*p+ss*d
    Fpp = K*g*g-3*A*(s.sqrt(Y)*Z+v_dot_r**2/s.sqrt(Y))
    Fps = K*g*w-3*A*(s.sqrt(Y)*h+v_dot_r*s_dot_r/s.sqrt(Y))

    t = s.Symbol("t",real=True)
    a,Fp = (s.Function(n)(t) for n in ("a","Fp"))
    k = a*a*Fp/2
    lhs = s.diff(k,t)*2/a**2-2*s.diff(a,t)*Fp/a

    m,mx,my,mxy = (s.Function(n)(t) for n in ("u","ux","uy","uxy"))
    cov = mxy-mx*my/m
    product_rule = s.diff(mxy,t)-s.diff(mx,t)*my/m-mx*s.diff(my,t)/m+mx*my*s.diff(m,t)/m**2
    return {
        "proper_legendre_force_curvatures_exact":s.simplify(F.diff(p,2)-Fpp)==0
            and s.simplify(F.diff(p,d)-Fps)==0,
        "canonical_clock_momentum_normalization_exact":s.simplify(lhs-s.diff(Fp,t))==0,
        "weighted_primitive_dual_norm_derivative_exact":s.simplify(s.diff(cov,t)-product_rule)==0,
        "weighted_mean_rate_terms_are_independent":s.diff(product_rule,s.diff(m,t))!=0,
    }


def force_jet(env,y,kt):
    J = env["J"]
    first = lambda q,d:J(coefficients=[q,d,iv.mpf(0)])
    q = y[:14]
    v = y[14:28]
    a0 = iv.sqrt(q[0].c[0])
    scale_rate = v[0].c[0]/(2*q[0].c[0])
    a = first(a0,a0*scale_rate)
    frame = [first(q[i].c[0],v[i].c[0]) for i in (6,7,8)]
    gradient = first(y[40].c[0],v[12].c[1])
    lapse = iv.exp(-rational("2/5")*q[12].c[0])
    p = (v[12].c[0]-y[44].c[0]*gradient.c[0])/lapse
    gamma = (1+a*a*sum((x*x for x in frame),J(0)))**mp.mpf(".5")
    tangent = [x*frame[2]/(gamma+1) for x in frame]
    tangent[2] += a**-2
    pars = env["env"]["env"]["exact"]
    K = rational(str(pars["K_Q"]))
    A = rational(str(pars["A"]))
    dot = lambda l,r:a*a*sum((x*z for x,z in zip(l,r)),J(0))

    def derivatives(p_jet):
        rest = [l*p_jet+r*gradient for l,r in zip(frame,tangent)]
        Y0 = a0**2*sum((x.c[0]**2 for x in rest),iv.mpf(0))
        assert endpoint(Y0,0)>0, ("positive force norm",str(Y0))
        Yt = 2*scale_rate*Y0 + 2*a0**2*sum((x.c[0]*x.c[1] for x in rest),iv.mpf(0))
        root = first(iv.sqrt(Y0),Yt/(2*iv.sqrt(Y0)))
        time_like = gamma*p_jet+frame[2]*gradient
        vp = dot(rest,frame)
        vs = dot(rest,tangent)
        # Lead with the jet operand, preserving interval coefficients.
        Fp = time_like*gamma*K-root*vp*(3*A)
        Fs = time_like*frame[2]*K-root*vs*(3*A)
        Fps = gamma*frame[2]*K-(root*dot(frame,tangent)+vp*vs/root)*(3*A)
        Fpp = gamma*gamma*K-(root*dot(frame,frame)+vp*vp/root)*(3*A)
        return Fp,Fpp,-(p_jet*Fps+Fs),Y0

    Fp,Fpp,_,_ = derivatives(first(p,iv.mpf(0)))
    assert endpoint(Fpp.c[0],0)>0, ("positive proper-rate Legendre pivot",str(Fpp.c[0]))
    p_t = (2*kt/a0**2 - 2*scale_rate*Fp.c[0]-Fp.c[1])/Fpp.c[0]
    Fp_true,_,alpha,Y = derivatives(first(p,p_t))
    k_t_check = (a*a*Fp_true/2).c[1]
    overlap = max(endpoint(kt,0),endpoint(k_t_check,0))<=min(endpoint(kt,1),endpoint(k_t_check,1))
    return {"alpha":alpha.c[0],"alpha_t":alpha.c[1],"p_t":p_t,
            "Fpp":Fpp.c[0],"Y":Y},overlap


def trace_norm_control():
    # Exact H^1 Gram of the two frozen rational trial polynomials.
    cols = [d for d in load(MATRIX)["details"]["columns"] if d["source"] in ("sin3","sin4")]
    modes = sorted({n for c in cols for n,odd,v in c["trial_coefficients_scaled_by_1e12"]})
    values = [{n:Q(v,10**12) for n,odd,v in row["trial_coefficients_scaled_by_1e12"] if odd}
              for row in cols]
    gram = [[sum(Q(1+n*n,2)*u.get(n,0)*v.get(n,0) for n in modes)
             for v in values] for u in values]
    cap = Q("0.317")
    trial_cap = (cap-Q("0.00126"))**2/2
    return (trial_cap>gram[0][0] and
            (trial_cap-gram[0][0])*(trial_cap-gram[1][1])>gram[0][1]**2)


def calculate():
    mp.mp.dps,iv.dps = 100,60
    env = prepare()
    mp.mp.dps,iv.dps = 100,60
    J = env["J"]
    long = load(LONG)["details"]
    kt_cells = long["clock_momentum_coefficient_rate_cells"]
    grid = load(GRIDS)["cells"]
    assert len(grid)==len(kt_cells)==16
    rows = []
    overlaps = []
    for cell,kt in zip(grid,kt_cells):
        y,_ = env["state"](J.variable(decode(cell["z"])),True,[0,0,0])
        row,good = force_jet(env,y,decode(kt["endpoints"]))
        rows.append(row)
        overlaps.append(good)
    checks = exact()
    checks["positive_force_norm_and_proper_legendre_on_full_root_cells"] = all(
        endpoint(r["Y"],0)>0 and endpoint(r["Fpp"],0)>0 for r in rows)
    checks["original_clock_momentum_rate_recomposed_on_all_cells"] = all(overlaps)

    previous = load(TRACE)["details"]["outward_upper"]
    rad = rational("1/13000")
    aa = 1/(1-rad)
    Lambda = rational(".868")
    s_bound = rational("1/29000")+rational("2/31000")
    st_bound = rational("3/47000")
    k = rational(long["pi_over_2a_abs"])
    kt = rational(long["pi_over_2a_t_abs"])
    Me = aa*k
    Met = aa*(kt+Lambda*k)
    re = rational(previous["r_e_norm"])
    ret = rational(previous["r_e_t_norm"])
    S = sup([r["alpha"] for r in rows])+re*Me
    St = sup([r["alpha_t"] for r in rows])+ret*Me+re*Met
    Kft = aa**2*(2*Lambda*s_bound+st_bound)

    constants = load(SOLVE)["details"]["rational_constants"]
    feedback = rational(constants["auxiliary_gradient"])
    joint = rational(constants["joint_green"])
    local_drift = rational(previous["normalized_compensated_trace_operator_rate_H1_Hminus1"])
    L_joint_t = local_drift+St*feedback+S*Kft
    d_A = rational(".11726")*feedback
    d_At = rational(load(AUX)["details"]["ordinary_fixed_trace_clock_derivative_rate_norm_interval"][1])
    f_H1 = rational(".317")
    f_t = joint*(local_drift*f_H1+St*d_A+S*d_At)
    ell_t = rational(long["mean_A_including_fixed_trace_clock_upper"]) + (
        rational(long["R_abs"])+k*feedback)*f_t
    pivot_inv = rational(load(AUX)["details"]["inverse_longitudinal_pivot_upper"])
    correction_cap = pivot_inv*ell_t
    values = [
        sup([r["alpha_t"] for r in rows]), S, St, Kft, L_joint_t, f_t, ell_t, correction_cap]
    names = ["alpha_t_Linf","clock_column_L2_L2","clock_column_rate_L2_L2",
             "auxiliary_feedback_rate_H1_L2","joint_operator_coefficient_rate_H1_Hminus1",
             "fixed_ordinary_projected_trace_rate_upper","ordinary_longitudinal_rate_upper",
             "ordinary_density_correction_coefficient_upper"]
    checks["ordinary_actual_correlated_trial_norm_caps_verified"] = trace_norm_control()
    checks["combined_clock_and_trace_rate_enclosures_are_finite"] = all(
        0<endpoint(x,1)<mp.inf for x in values)
    checks["ordinary_projected_derivative_is_quantitatively_bounded"] = endpoint(f_t,1)<12
    cap = lambda x:str(mp.ceil(endpoint(x*10**10,1))/10**10)
    return checks,{
        "clock_rate_intervals":[{n:report(v) for n,v in cell.items()} for cell in rows],
        "upper":{n:cap(v) for n,v in zip(names,values)},
        "full_numeric_ordinary_rate_field":"OPEN",
        "free_sources_other_lifts":"OPEN",
        "full_cross_block":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(TRACE,LONG,GRIDS,AUX,SOLVE,MATRIX))
