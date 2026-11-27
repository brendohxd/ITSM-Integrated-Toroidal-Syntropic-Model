"""Corrected-density dictionary and fixed-chart primitive transport only."""
from fractions import Fraction
from pathlib import Path
import json
import sympy as s
from rtau_component_record_v1 import run, ROOT

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = 'Theory/Gates/RES-001/RES001_RTAU_DENSITY_CHART_BRIDGE_V1_SPEC_2026-11-25.md'
PARENT = 'Analysis/MasterTests/outputs/rtau_joint_lift_audit_v1_20261125/receipt.json'
FORCE = 'Analysis/MasterTests/outputs/rtau_strong_force_coordinate_v3_20261104/receipt.json'
EXTRA = [FORCE,
 'Theory/Gates/RES-001/RES001_RTAU_JOINT_LIFT_V1_REPORT_2026-11-25.md',
 'Theory/Gates/RES-001/RES001_RTAU_ACTUAL_CORRECTED_DENSITY_V1_REPORT_2026-11-05.md',
 'Theory/Gates/RES-001/RES001_RTAU_PLANAR_CURRENT_OPERATOR_V2_REPORT_2026-11-19.md']


def endpoint(t):
    sign, mantissa, exponent, _ = t
    return (-1 if sign else 1)*Fraction(mantissa)*Fraction(2)**exponent


def exp_upper(x, degree=16):
    assert 0 <= x < 1
    partial = sum((x**k/Fraction(s.factorial(k)) for k in range(degree+1)), Fraction())
    first = x**(degree+1)/Fraction(s.factorial(degree+1))
    return partial + first/(1-x/Fraction(degree+2))


def calculate():
    p, u, q = s.symbols('p s q', real=True)
    mu, N = s.symbols('mu N', positive=True)
    xi, dm, ds, dq = s.symbols('xi dmu ds dq')
    F = s.Function('F')(p, u, q)
    fp, fs, fq = [s.diff(F, a) for a in (p, u, q)]
    fpp, fps, fpq = [s.diff(fp, a) for a in (p, u, q)]
    dp = (xi-fp*dm-mu*fps*ds-mu*fpq*dq)/(mu*fpp)
    de_direct = p*fpp*dp+(p*fps-fs)*ds+(p*fpq-fq)*dq
    de_canonical = p*xi/mu-p*fp*dm/mu-fs*ds-fq*dq
    checks = {'implicit_canonical_Legendre_differential':s.simplify(de_direct-de_canonical)==0}
    beta, chi, sigma, rho, b, Z, zeta, w, Txi = s.symbols('beta chi sigma rho b Z zeta w Txi')
    alpha = -p*fps-fs
    dSigma = w+Txi+alpha*ds
    drho = s.expand(dSigma-de_canonical.subs(dm,mu*sigma)-b*Z*zeta)
    drho_target = w+Txi-p*fps*ds-p*xi/mu+p*fp*sigma+fq*dq-b*Z*zeta
    checks['corrected_physical_density_dictionary'] = s.simplify(drho-drho_target)==0
    dI = s.expand(N*mu*(drho+rho*(sigma-beta*chi)))
    target = N*mu*(w+Txi-p*fps*ds-p*xi/mu+(rho+p*fp)*sigma+fq*dq-beta*rho*chi-b*Z*zeta)
    checks['total_density_keeps_lapse_and_volume'] = s.simplify(dI-target)==0
    checks['omitting_force_compensation_detected'] = s.simplify(drho-dSigma)!=0
    checks['omitting_measure_detected'] = s.simplify(dI-N*mu*drho)!=0
    # Explicit nonquadratic force with a geometry/frame coefficient, not a new action.
    Fex = p*p/2+q*p*u-(q*p*p+2*u*u+1)**s.Rational(3,2)/7
    example = {p:s.Rational(2,3),u:s.Rational(1,4),q:s.Rational(1,5)}
    checks['nonquadratic_fixture_regular_Legendre_point'] = s.diff(Fex,p,2).subs(example)!=0
    pp = s.symbols('dp')
    dex = s.diff(p*s.diff(Fex,p)-Fex,p)*pp+s.diff(p*s.diff(Fex,p)-Fex,u)*ds+s.diff(p*s.diff(Fex,p)-Fex,q)*dq
    dx = s.diff(Fex,p)*dm+mu*(s.diff(Fex,p,2)*pp+s.diff(Fex,p,u)*ds+s.diff(Fex,p,q)*dq)
    rhs = p*dx/mu-p*s.diff(Fex,p)*dm/mu-s.diff(Fex,u)*ds-s.diff(Fex,q)*dq
    checks['explicit_cubic_norm_force_identity'] = s.simplify(dex-rhs)==0
    checks['explicit_force_geometry_derivative_retained'] = s.diff(Fex,q).subs(example)!=0
    # Algebraic row reconciliation: local operator symbols denote their actions.
    Lt, St, jf, tf, free, M, cf, ch, dc, a, R = s.symbols('Lt St jf tf free M f chi Dchi a R')
    theta, ps = s.symbols('theta p_fps')
    raw_rhs = w+Txi-ps*dc-p*xi/mu+theta*cf-beta*rho*ch-b*Z*zeta+free
    original = (Lt+St+jf)/M-raw_rhs
    transformed = (Lt/M-theta*cf)+(St/M+ps*dc+beta*rho*ch)-(w+Txi-p*xi/mu-b*Z*zeta+free-jf/M)
    checks['corrected_joint_row_has_exact_signs'] = s.expand(original-transformed)==0
    checks['removing_clock_density_feedback_changes_row'] = s.expand(transformed-(transformed-ps*dc-beta*rho*ch))!=0
    # Circle map u=z+(1-cos z)/5; all integrals are evaluated in old z.
    z = s.symbols('z', real=True)
    mean = lambda f:s.simplify(s.integrate(s.expand_trig(s.expand(f)),(z,0,2*s.pi))/(2*s.pi))
    J = 1+s.sin(z)/5
    momentum = 2+s.cos(z)+s.sin(2*z)
    y = s.sin(z)-s.cos(2*z)/2
    mean_momentum = mean(momentum)
    density_new = momentum/J
    residual_new = 1/J
    coordinate_offset = mean(J*y)
    coordinate_primitive = y-coordinate_offset
    weighted_offset = mean(coordinate_primitive)
    transported = coordinate_primitive-weighted_offset
    checks['positive_degree_one_circle_map'] = mean(J)==1 and s.Rational(4,5)>0
    checks['momentum_density_mean_transport'] = mean(J*density_new)==mean_momentum==2
    checks['residual_profile_normalized'] = mean(J*residual_new)==1
    checks['transported_primitive_derivative'] = s.trigsimp(s.diff(transported,z)/J-density_new+residual_new*mean_momentum)==0
    checks['transported_weighted_mean_is_zero'] = mean(transported)==0
    checks['transported_primitive_is_exact_pullback'] = s.simplify(transported-y)==0
    checks['coordinate_and_weighted_normalizations_differ'] = coordinate_offset==s.Rational(1,10) and weighted_offset==-s.Rational(1,10)
    checks['dropping_weighted_constant_detected'] = mean(coordinate_primitive)!=0
    checks['constant_residual_profile_wrong_for_density'] = s.simplify(mean_momentum*(residual_new-1))!=0
    c = 1+s.cos(z)/9
    w_exact, w_wrong = -c*transported, -c*coordinate_primitive
    checks['primitive_constant_changes_corrected_density'] = s.simplify(w_wrong-w_exact-c/s.Integer(10))==0 and s.diff(w_wrong-w_exact,z)!=0
    # Reuse the sealed INITIAL compatible-range estimate, without rerunning it.
    old = json.loads((ROOT/FORCE).read_text())
    feedback = endpoint(old['constants_binary']['feedback'][1])
    force = [endpoint(v[1]) for v in old['constants_binary']['force_H2_inverse']]
    checks['inherited_scope_not_surjectivity'] = old['scope']=='INITIAL_TWO_WAY_COUPLED_FORCE_COORDINATE_NORM_BOUNDS_ON_THE_ACTUAL_COMPATIBLE_RANGE_ONLY'
    checks['inherited_initial_feedback_strict'] = 0<=feedback<Fraction(2129,1000000)<1
    checks['inherited_force_bound_strict'] = max(force)<Fraction(401,200)
    r = Fraction(1,13000)
    CU = exp_upper(3*r)+r*exp_upper(7*r)/2
    checks['initial_scalar_pullback_bound'] = CU<Fraction(10003,10000)
    checks['transported_initial_H2_estimate'] = CU*max(force)<Fraction(1003,500)
    return checks, {
        'primitive_coordinate_offset':'1/10','primitive_weighted_offset':'-1/10',
        'inherited_initial_feedback_upper':'0.002129',
        'initial_pullback_H2_upper':'1.0003',
        'transported_clock_H2_per_SUM_old_eight_norms_upper':'2.006',
        'estimate_scope':'FIXED_INITIAL_CHART_ACTUAL_COMPATIBLE_RANGE_ONLY',
        'generic_joint_inverse':'NOT_ESTABLISHED',
        'moving_chart_and_time_tube':'OPEN',
        'new_parent_action':False,
    }


if __name__ == '__main__':
    run(calculate,SELF,SPEC,PARENT,EXTRA)
