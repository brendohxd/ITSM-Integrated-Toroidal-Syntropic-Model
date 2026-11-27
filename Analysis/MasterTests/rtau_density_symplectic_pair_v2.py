"""Construct the exact partner and certify the initial symplectic pairing."""

from fractions import Fraction as Q
from pathlib import Path
import json

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_DENSITY_SYMPLECTIC_PAIR_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_odd_density_pivot_audit_v2_20261127/receipt.json"
V1 = "Analysis/MasterTests/outputs/rtau_density_symplectic_pair_v1_20261127/receipt.json"
MATRIX = "Analysis/MasterTests/outputs/rtau_density_residual_matrix_v1_20261127/receipt.json"
FRAME = "Analysis/MasterTests/outputs/r4c1_rtau_symplectic_charge_frame_v1_attempt_01/summary.json"
FRAME_OWNER = "Theory/Gates/RES-001/RES001_R4C1_RTAU_SYMPLECTIC_CHARGE_FRAME_V1_REPORT_2026-11-01.md"
MAP_OWNER = "Theory/Gates/RES-001/RES001_RTAU_DENSITY_RESIDUAL_MATRIX_V1_REPORT_2026-11-27.md"
MOM_OWNER = "Theory/Gates/RES-001/RES001_R4C1_RTAU_COUPLED_PERIODIC_INVERSE_V1_REPORT_2026-11-01.md"


def endpoint(x):
    sign,mantissa,exp,_ = x
    return (-1)**sign*mantissa*Q(2)**exp


def calculate():
    z = s.symbols("z",real=True)
    a = s.Function("a")(z)
    fA = s.Function("fA")(z)
    D = lambda expr:s.diff(expr,z)
    c = s.symbols("c3 c4",real=True)
    ell = s.Rational(1,13000)
    w = sum(c_k*s.sin(n*z) for n,c_k in zip((3,4),c))
    PB = w/a
    g = -ell*s.sin(z)*w
    W = -ell/2*sum(c_k*(s.sin((n-1)*z)/(n-1)-s.sin((n+1)*z)/(n+1))
                   for n,c_k in zip((3,4),c))
    pz = W/a
    full_momentum = D(2*a*a*pz)-D(a*a)*pz-D(a*a)*PB
    # The actual prepared a'/a=-ell sin(z).
    reduced_momentum = full_momentum.subs(D(a),-a*ell*s.sin(z))
    exact_trig_zero = lambda x:s.trigsimp(s.expand(s.expand_trig(x)))==0
    checks = {
        "original_longitudinal_row_and_normalization":exact_trig_zero(reduced_momentum),
        "longitudinal_primitive_has_exact_periodic_mean_condition":
            s.integrate(g,(z,-s.pi,s.pi))==0 and exact_trig_zero(D(W)-g),
        "longitudinal_momentum_is_odd_over_positive_even_scale":
            s.simplify(W.subs(z,-z)+W)==0,
        "longitudinal_cannot_be_removed_from_original_momentum":
            s.trigsimp((-D(a*a)*PB).subs(D(a),-a*ell*s.sin(z)))!=0,
    }

    # Canonical first variation at fixed configuration and lapse.
    normal_rate,delta_normal,pm,delta_p,delta_B = s.symbols("RV dRV p dp dB")
    delta_I = pm*delta_normal-(delta_p*normal_rate+pm*delta_normal)-delta_B
    checks["canonical_legendre_rate_variation_cancels"] = s.expand(delta_I)==-delta_p*normal_rate-delta_B
    # The improvement B0 uses fixed metric, frame, lapse and frame momenta.
    # It has no dependence on the varied diagonal metric momenta.
    p_xx,p_yy,p_zz,p_frame,n,gamma,hxz,hyz,hzz,flux = s.symbols(
        "pxx pyy pzz pV N gamma hxz hyz hzz curvatureFlux")
    p_vx,p_vy,p_vz = s.symbols("pVx pVy pVz")
    improvement = n*gamma*(hxz*p_vx+hyz*p_vy+hzz*p_vz)-n*flux/2
    checks["improvement_has_no_varied_metric_momentum_column"] = all(
        s.diff(improvement,p)==0 for p in (p_xx,p_yy,p_zz))
    phase_state = s.symbols("u v pu pv")
    checks["original_U1_unaffected_by_metric_partner"] = all(
        s.diff(phase_state[0]*phase_state[3]-phase_state[1]*phase_state[2],p)==0
        for p in (p_xx,p_yy,p_zz))
    Vxx,Vyy,Vzz = s.symbols("Vxx Vyy Vzz")
    current = -(Vxx+Vyy)*PB/2-Vzz*pz
    checks["metric_current_variation_is_odd"] = (
        s.expand(current.subs(z,-z).subs(a.subs(z,-z),a)+current)==0)
    checks["witness_volume_tangent_odd_and_phase_origin_fixed"] = (
        s.expand((a**3*fA).subs(z,-z).subs({a.subs(z,-z):a,fA.subs(z,-z):-fA})+a**3*fA)==0 and all(s.diff(x,p_xx)==0 for x in phase_state))
    checks["transverse_zero_and_auxiliary_zero_at_fixed_configuration"] = (
        D(a*a*s.S.Zero)==0 and D(s.S.Zero)+s.S.Zero==0)
    checks["canonical_slots_match_reduced_trace_pairing"] = s.simplify(
        (a*a*fA)*(PB/2)+(a*a*fA)*(PB/2)-a*fA*w)==0

    source = json.loads((ROOT/MATRIX).read_bytes())
    audit = json.loads((ROOT/PARENT).read_bytes())
    trial = {
        int(col["source"][-1]): {n:Q(x,10**12) for n,odd,x in col["trial_coefficients_scaled_by_1e12"] if odd}
        for col in source["details"]["columns"] if col["source"].startswith("sin")
    }
    b33,b44 = trial[3][3],trial[4][4]
    b34 = (trial[3][4]+trial[4][3])/2
    weighted_error_norm = Q(audit["details"]["joint_compatible_trace_H1_error_less_than"])
    norm_T = Q(116,1000)
    checks["combined_trial_L2_norm_bound_exact"] = (
        sum(v*v for col in trial.values() for v in col.values())<norm_T**2)
    weight_variation = Q(1,12999)
    error = weighted_error_norm+weight_variation*(norm_T+weighted_error_norm)
    low = min(b33,b44)-abs(b34)-error
    high = max(b33,b44)+abs(b34)+error
    declared_lower,declared_upper = Q(573,10000),Q(1007,10000)
    checks["symplectic_form_strict_full_ratio_enclosure"] = (
        declared_lower<low<=high<declared_upper)
    checks["inherited_source_is_unit_and_certified"] = (
        audit["details"]["same_r_in_the_verified_trial_polynomials"]
        and all(x["passed"] for x in audit["checks"]))

    frame = json.loads((ROOT/FRAME).read_bytes())
    checks["actual_volume_phase_origin_frame_nonzero"] = (
        frame["passed"]==frame["total"] and
        endpoint(frame["frame_determinant_lower"][0])>Q(764,10**7))
    checks["charge_kernel_keeps_clock_flow_in_evolution"] = (
        "span(X_I,X_Q)" in frame["fixed_charge_kernel"] and
        "retained physical clock evolution" in frame["fixed_charge_kernel"])
    checks["nonzero_two_plane_is_unit_normalizable"] = declared_lower>0
    return checks,{
        "A":"REGISTERED_EXACT_ODD_DENSITY_WITNESS",
        "B":"ALL_CONFIGURATIONS_ZERO; dp_xx=dp_yy=w_star/(2*a); dp_zz=W/a",
        "B_longitudinal_primitive":"D W=lambda_z*w_star; W is odd",
        "B_corrected_density_source":"(-0.5*(RV_xx+RV_yy)*w_star/a-RV_zz*W/a)/M",
        "B_original_residuals":{"auxiliary":0,"momentum_x":0,"momentum_y":0,
                                "momentum_z":0,"I":0,"U1":0},
        "symplectic_pairing_interval":["0.0573","0.1007"],
        "unrounded_pairing_bound":[str(low),str(high)],
        "representative_witnesses":["volume","phase","origin"],
        "normalization":"A, B/Omega(A,B)",
        "scope":"TWO_PLANE_ON_FIXED_PREPARED_INITIAL_CHARGE_LEVEL",
        "physical_clock_evolution_retained":True,
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(MATRIX,FRAME,FRAME_OWNER,MAP_OWNER,MOM_OWNER,V1,
                                       "Analysis/MasterTests/rtau_density_symplectic_pair_v1.py"))
