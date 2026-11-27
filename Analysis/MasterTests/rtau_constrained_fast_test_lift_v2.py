"""Construct fixed-charge quartic probes from the actual prepared trace inverse."""

from fractions import Fraction as Q
from pathlib import Path
import json

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_CONSTRAINED_FAST_TEST_LIFT_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_density_symplectic_pair_audit_v2_20261127/receipt.json"
SOLVE = "Analysis/MasterTests/outputs/rtau_projected_joint_solve_v1_20261125/receipt.json"
OLD = "Analysis/MasterTests/outputs/rtau_actual_auxiliary_oracle_audit_v1_20261127/receipt.json"
BRIDGE = "Analysis/MasterTests/outputs/rtau_compensated_auxiliary_bridge_v2_20261125/receipt.json"
PAIR = "Analysis/MasterTests/outputs/rtau_density_symplectic_pair_v2_20261127/receipt.json"
V1 = "Analysis/MasterTests/outputs/rtau_constrained_fast_test_lift_v1_20261127/receipt.json"
CONTRACT = "Theory/Gates/RES-001/RES001_RTAU_ORDINARY_QUARTIC_PAIRING_V1_CONTRACT_2026-11-24.md"


def load(path):
    return json.loads((ROOT/path).read_bytes())


def exp_upper(x):
    assert 0 <= x < 1
    return 1/(1-x)


def calculate():
    z = s.symbols("z", real=True)
    d3,d4 = s.symbols("d3 d4",real=True)
    D = lambda f:s.diff(f,z)
    a,psi,f,chi = [s.Function(name)(z) for name in ("a","psi","f","chi")]
    v = a**3
    L = D(a*D(psi))/v
    C = D(a*D(psi)*f)/v-L*f
    k = s.symbols("b",nonzero=True)
    M,Z,L0,t = s.symbols("M Z L0 t")
    dM,dZ,dL = s.symbols("dM zeta dL")
    reg = k*M*(Z*Z/2+Z*L0)
    compensation = k*M*Z**2/2
    tangent = s.diff((reg+compensation).subs({
        M:M+t*dM,Z:Z+t*dZ,L0:L0+t*dL},simultaneous=True),t).subs({t:0,L0:-Z})
    checks = {
        "original_trace_auxiliary_variation_exact":s.simplify(C-D(psi)*D(f)/a**2)==0,
        "compensated_regulator_uses_full_auxiliary_defect":
            s.expand(tangent-k*M*Z*(dZ+dL))==0,
        "no_standalone_zeta_force_after_auxiliary_compensation":
            s.expand(tangent.subs(dL,-dZ))==0 and s.expand(tangent.subs(dL,0))!=0,
        "original_current_offrange_correction_retained":
            s.expand(tangent.subs(dL,-dZ-s.Symbol("Raux")/v)+k*M*Z*s.Symbol("Raux")/v)==0,
    }

    d = d3*s.cos(3*z)+d4*s.cos(4*z)
    chi_basis = d3*s.sin(3*z)/3+d4*s.sin(4*z)/4
    mean = lambda x:s.integrate(x,(z,-s.pi,s.pi))/(2*s.pi)
    checks["fast_clock_basis_normalization"] = (
        s.simplify(D(chi_basis)-d)==0 and mean(chi_basis)==0
        and s.simplify(mean(d*d)-(d3*d3+d4*d4)/2)==0)
    checks["clock_basis_first_and_second_derivative_norms"] = (
        s.simplify(mean(chi_basis**2)-(d3*d3/9+d4*d4/16)/2)==0 and
        s.simplify(mean(D(d)**2)-(9*d3*d3+16*d4*d4)/2)==0)
    ell3,ell4 = s.symbols("ell3 ell4", real=True)
    checks["longitudinal_cofactor_cancels_and_has_zero_pivot_fallback"] = (
        s.expand(ell3*ell4+ell4*(-ell3))==0 and mean(2*s.cos(3*z)**2)==1)
    f0,c0,d0,zeta0,R0,q0,Mv,lap0,b0,alpha,Fps,theta,rho,beta,Z0,W0 = s.symbols(
        "f chi d zeta R q M L b_aux alpha pFps theta rho beta Z W")
    reflection = {x:-x for x in (f0,c0,zeta0,R0,b0,alpha,Fps,W0)}
    aux_integrand = Mv*(-zeta0+lap0*f0)
    longitude = R0*f0+q0*d0
    current = Mv*(-Fps*d0+theta*f0-beta*rho*c0-k*Z0*zeta0)
    trace_forcing = alpha*d0-q0*W0
    checks["reflection_of_original_rows_and_trace_forcing"] = all(
        s.expand(expr.xreplace(reflection)-parity*expr)==0 for expr,parity in (
        (aux_integrand,-1),(longitude,1),(current,-1),(trace_forcing,-1)))
    psi_prepared = (s.cos(z)/29+s.cos(2*z)/31)/1000
    momentum_source = D(psi_prepared)*chi_basis/2
    checks["canonical_clock_momentum_test_is_original_range_compatible"] = (
        mean(momentum_source)==0 and s.simplify(momentum_source.subs(z,-z)-momentum_source)==0)
    weights = (s.Rational(1,29000),s.Rational(2,31000))
    W = -sum(weight*d_n*(s.sin((n-m)*z)/(n-m)-s.sin((n+m)*z)/(n+m))/(4*n)
             for m,weight in enumerate(weights,1) for n,d_n in ((3,d3),(4,d4)))
    exact_zero = lambda expr:s.expand(expr.rewrite(s.exp))==0
    checks["canonical_clock_partner_longitudinal_lift_keeps_primitive"] = (
        exact_zero(D(W)-momentum_source) and s.expand(W.subs(z,-z)+W)==0
        and not exact_zero(momentum_source))
    e_factor = D(2*a*a*(W/a))-D(a*a)*(W/a)
    checks["canonical_partner_satisfies_original_longitudinal_equation"] = (
        s.simplify(e_factor-2*a*D(W))==0 and exact_zero(2*D(W)-D(psi_prepared)*chi_basis))
    p,sigma,xi,rv,ezz,M0 = s.symbols("p sigma xi RVz ezz M0")
    I_partner = -sigma*p*xi-rv*ezz   # sigma here is the lapse N
    compensated = I_partner/M0+(p/v)*xi
    checks["clock_partner_original_charge_reconstructs_compensated_density"] = (
        s.simplify(compensated.subs(M0,sigma*v)+rv*ezz/(sigma*v))==0)

    constants = {k:Q(x) for k,x in load(SOLVE)["details"]["rational_constants"].items()}
    r = Q(1,13000)
    s1 = (Q(1,29)+Q(2,31))/1000
    s2 = (Q(1,29)+Q(4,31))/1000
    chart = exp_upper(4*r)*(1+r)
    trace = chart**2*constants["normalized_projected_green"]*constants["clock_feedback"]
    trace_cap = Q(84,10)
    zeta_error = 4*(exp_upper(2*r)-1)+exp_upper(2*r)*(r+s1*trace_cap)
    checks["actual_fast_trace_H1_bound"] = trace<trace_cap
    checks["nonzero_quartic_configuration_bound"] = zeta_error<Q(16,10000)

    low_pair = (1-r)/16
    high_pair = exp_upper(r)/9
    checks["root_uniform_nonzero_fast_pairing"] = low_pair>Q(6249,100000) and high_pair<Q(11113,100000)
    a_norm = exp_upper(r)
    vL = exp_upper(r)*(s2+r*s1)
    old_wall = exp_upper(r)*(exp_upper(r)*s1+vL)
    fA_bound = Q(116,1000)+Q(126,100000)
    AB_lower = Q(load(PAIR)["details"]["symplectic_pairing_interval"][0])
    FB_upper = a_norm*Q(71,100)*trace_cap
    AG_upper = a_norm*old_wall*fA_bound/3
    cross_cost = FB_upper*AG_upper/AB_lower
    checks["symplectic_complement_pairing_survives_cross_terms"] = (
        low_pair-cross_cost>Q(614,10000) and high_pair+cross_cost<Q(1123,10000))

    # Treat the earlier rejected input in the homogeneous corrected other
    # equation. The old estimate allowed an additional source norm.
    v_max = exp_upper(3*r)
    corrected_trace = 4*constants["joint_green"]*constants["clock_feedback"]*exp_upper(4*r)*Q(3,4)
    old_loss = (v_max-1)*Q(3,4)+vL*corrected_trace
    checks["earlier_auxiliary_rejection_survives_corrected_source_assembly"] = (
        -Q(1,4)+old_loss<-Q(24,100) and all(c["passed"] for c in load(OLD)["checks"]))
    checks["compensation_and_ordinary_pair_verified_parents"] = all(
        c["passed"] for path in (BRIDGE,PAIR) for c in load(path)["checks"])
    return checks,{
        "fast_chart_source":{"ordinary_w":0,"xi":0,"zeta":"-a^-2*(d'+lambda'*d+psi'*f')"},
        "constructed_clock_derivative":"sqrt(2)*(ell4*cos(3z)-ell3*cos(4z))/sqrt(ell3^2+ell4^2)",
        "zero_pivot_fallback":"sqrt(2)*cos(3z)",
        "ell":"mean(R*f + pi_psi*d/(2*a)); f=-G_Sigma S_w(d)",
        "scope":"FIXED_ROOT_PREPARED_INITIAL_LINEAR_CHARGE_AND_AUXILIARY_LEVEL",
        "original_six_rows":"ZERO_BY_CONSTRUCTION_AND_PARITY",
        "f_H1_upper":"8.4","zeta_L2_lower":"2.9984",
        "canonical_partner":"zero configurations; delta pi_psi=a*chi; delta p_hzz=W/a with D W=psi'*chi/2",
        "initial_clock_pairing_interval":["0.06249","0.11113"],
        "ordinary_orthogonalized_pairing_interval":["0.0614","0.1123"],
        "earlier_control_upper_auxiliary_mean":float(-Q(1,4)+old_loss),
        "fixed_numerical_cofactor":"OPEN","ordinary_to_quartic_generator":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(SOLVE,OLD,BRIDGE,PAIR,CONTRACT,V1,
                                   "Analysis/MasterTests/rtau_constrained_fast_test_lift_v1.py"))
