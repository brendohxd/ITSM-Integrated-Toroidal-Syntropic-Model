"""Direct regulated-current, shift and weak-product controls."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_SECOND_FORCE_ROW_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_second_force_row_v1_20261130/receipt.json"


def calculate():
    z,eps,pv,sv,kv = sp.symbols("z eps p s kappa", real=True)
    beta,b_reg = sp.Rational(1,5),sp.Rational(1,3)
    p = 1+sp.cos(z)/10+eps*sp.sin(z)/8
    psi = sp.sin(z)/3+eps*sp.cos(z)/11
    v = 2+sp.cos(z)/5+eps*sp.sin(z)/7
    kappa = 1+sp.sin(z)/6+eps*sp.cos(z)/13
    S = sp.cos(z)/14+eps*sp.sin(z)/9
    Z = sp.cos(z)/8+eps*sp.sin(z)/12
    Sigma = 1+sp.sin(z)/6+eps*sp.cos(z)/10
    force = pv**2+pv*sv*kv/4+sv**2*kv/3+pv**3/12
    D = lambda value: sp.diff(value,z)

    def base(value):
        return value.subs(eps,0)

    def delta(value):
        return base(sp.diff(value,eps))

    s = D(psi)
    put = {pv:p,sv:s,kv:kappa}
    evaluate = lambda expression: expression.subs(put, simultaneous=True)
    F,Fp,Fs = [evaluate(expression) for expression in (
        force,sp.diff(force,pv),sp.diff(force,sv),
    )]
    Pi = v*Fp
    M = v*sp.exp(-beta*psi)
    V = v*kappa
    j = b_reg*sp.exp(-beta*psi)
    d = j*V
    E = p*Fp-F
    Lreg = b_reg*M*Z**2/2-d*D(Z)*s+beta*d*Z*s**2
    action_rate = D(S*Pi-M*Fs+d*D(Z)-2*beta*d*Z*s)+beta*M*(E-Sigma)-beta*Lreg
    p_sp,p_pp,s_ss,Fsk,Fpk = [base(evaluate(sp.diff(force,*args))) for args in (
        (sv,pv),(pv,pv),(sv,sv),(sv,kv),(pv,kv),
    )]
    xi,zeta,dchi,sigma = delta(Pi),delta(Z),delta(s),delta(S)
    v_phi = base(M/v)*p_sp/p_pp
    geometric_Fs = (
        delta(M)*base(Fs)+base(M)*(Fsk*delta(kappa)
            -(p_sp/p_pp)*(base(Fp)*delta(v)/base(v)+Fpk*delta(kappa)))
    )
    flux_s = -base(M)*(s_ss-p_sp**2/p_pp)-2*beta*base(d*Z)
    flux_q = (base(D(Z))-2*beta*base(Z*s))*delta(d)-geometric_Fs
    local_zeta = -beta*base(D(d*s)+b_reg*M*Z+beta*d*s**2)
    local_reg = (
        b_reg*base(Z**2)*delta(M)/2
        +base(-D(Z)*s+beta*Z*s**2)*delta(d)
        +base(-d*D(Z)+2*beta*d*Z*s)*dchi
    )
    delta_E = (
        base(p)*(xi/base(v)-base(Fp)*delta(v)/base(v))
        -base(Fs)*dchi-base(evaluate(sp.diff(force,kv)))*delta(kappa)
    )
    reduced = (
        D((base(S)-v_phi)*xi)+D(base(V)*D(base(j)*zeta))
        +D(base(Pi)*sigma+flux_s*dchi+flux_q)
        +local_zeta*zeta-beta*local_reg
        +beta*(delta(M)*base(E-Sigma)+base(M)*(delta_E-delta(Sigma)))
    )
    samples = (0,sp.pi/2,sp.pi)
    difference = delta(action_rate)-reduced

    # Use the exact normalized planar shift formula with a mixed
    # inverse metric; construct the moving rate via the direct mean.
    K = sp.Matrix([[2+eps/7,sp.Rational(1,4),0],[sp.Rational(1,4),2,0],[0,0,1+eps/8]])
    R = sp.diag(1,1,sp.Rational(1,2))
    velocity = sp.Matrix([1+eps*sp.sin(z),sp.cos(z)/3,2+eps+sp.sin(z)/4])
    average = lambda vector: vector.applyfunc(
        lambda x: sp.integrate(x,(z,0,2*sp.pi))/(2*sp.pi)
    )
    d_star = K.inv()*average(K*R*velocity)
    shift_gradient = K*(d_star-R*velocity)
    normalized_variation = base(K)*(delta(d_star)-R*delta(velocity))+delta(K)*(base(d_star)-R*base(velocity))
    n = sp.Symbol("n", integer=True, positive=True)
    low_mode = (-n*sp.sin(n*z)*sp.sin((n-1)*z)).expand(trig=True)
    # Product-to-sum separates the n-independent low-frequency index.
    product = -n*(sp.cos(z)-sp.cos((2*n-1)*z))/2
    projected_low = n*sp.cos(z)/2

    return {
        "direct_nonlinear_current_variation_matches_reduced_row": all(
            sp.simplify(difference.subs(z,point)) == 0 for point in samples
        ),
        "dropping_local_regulator_derivative_breaks_direct_variation": (
            sp.simplify(base(d*s)*D(zeta).subs(z,0)).subs(z,0) != 0
        ),
        "moving_normalized_shift_preserves_zero_mean_and_needs_constant": (
            (delta(shift_gradient)-normalized_variation).applyfunc(sp.simplify) == sp.zeros(3,1)
            and average(normalized_variation) == sp.zeros(3,1)
            and delta(d_star) != sp.zeros(3,1)
        ),
        "doubled_primitive_cannot_control_generic_high_high_to_low_product": (
            sp.trigsimp(low_mode-product) == 0
            and sp.simplify(D(D(projected_low))+n*sp.cos(z)/2) == 0
        ),
    }, {"fixture":"DIRECT_REGULATED_CURRENT_AND_PERIODIC_WEAK_PRODUCT"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
