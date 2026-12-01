"""Direct metric perturbation and coupled matrix-rate fixture."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_ordinary_geometry_lift_rate_v1_20261130/receipt.json"


def calculate():
    z,t,epsilon = sp.symbols("z t epsilon", real=True)
    sine,cosine = sp.sin(z),sp.cos(z)
    a = 2+(1+t)*cosine/5+epsilon*sine/6
    c = 2+sine/7+epsilon*t*cosine/9
    shear = sp.Rational(1,3)+sine/8+epsilon*(1+t)*cosine/10
    # Lower triangular factor times diagonal metric gives an inverse
    # longitudinal entry containing the nonconformal shear squared.
    v_eps = a*c
    kappa_eps = 1/c**2+shear**2/a**2
    V_eps = v_eps*kappa_eps
    psi = (1+t)*sine
    S,e,sigma,F = t*cosine/9,sine/11,t*sine/7,(1+t)*cosine/12

    def D(value):
        return sp.diff(value,z)

    def variation(value):
        return sp.diff(value,epsilon).subs(epsilon,0)

    def M(value, weight=0):
        return sp.diff(value,t)-S*D(value)-weight*D(S)*value

    v,V = v_eps.subs(epsilon,0), V_eps.subs(epsilon,0)
    Z = -D(V*D(psi))/v
    direct_metric = variation(-D(V_eps*D(psi))/v_eps)
    direct = M(direct_metric)-e*D(direct_metric)-D(V*D(F+sigma*D(psi)))/v
    delta_theta = variation(
        (sp.diff(v_eps,t)-D((S+epsilon*sigma)*v_eps))/v_eps
    )
    delta_upsilon = variation(
        (sp.diff(V_eps,t)-(S+epsilon*sigma)*D(V_eps)+D(S+epsilon*sigma)*V_eps)/V_eps
    )
    m = variation(v_eps)/v
    J = variation(V_eps)*D(psi)
    theta,upsilon = M(v,1)/v,M(V,-1)/V
    e_div = D(v*e)/v
    flux = (
        variation(V_eps)*D(M(psi))+V*D(psi)*delta_upsilon
        +(upsilon-theta+e_div)*J-e*D(J)+V*D(F)
    )
    local = (
        -m*(M(Z)-e*D(Z))+(e*D(m)-delta_theta)*Z
        +(D(e_div)-D(theta))*J/v+sigma*D(Z)
    )
    points = [(point,time) for point in (0,sp.pi/2,sp.pi) for time in (0,sp.Rational(1,3))]

    def sample(value, point, time):
        return sp.simplify(value.subs({z:point,t:time}))

    metric_defect = direct-local+D(flux)/v
    A = sp.Matrix([[2+t,sp.Rational(1,3)], [sp.Rational(1,3),3+t*t]])
    R = sp.Matrix([1+t,t*t-1])
    B = sp.Matrix([[1,t],[2*t,1]])
    rq = sp.Matrix([1-t,t])
    rp = A*R+B*rq
    independent_rate = A.inv()*(sp.diff(rp,t)-sp.diff(B*rq,t)-sp.diff(A,t)*R)
    return {
        "direct_metric_variation_agrees_at_all_moving_nonconformal_points": all(
            sample(metric_defect,point,time) == 0 for point,time in points
        ),
        "dropping_relative_transport_flux_changes_nonconformal_row": any(
            sample(D(e*D(J))/v,point,time) != 0 for point,time in points
        ),
        "nonzero_mixed_component_changes_the_stiffness_rate": (
            sample(variation(V_eps)-(variation(v_eps/c**2)),0,sp.Rational(1,3)) != 0
        ),
        "coupled_moving_legendre_inverse_matches_direct_vector_rate": (
            (independent_rate-sp.diff(R,t)).applyfunc(sp.cancel) == sp.zeros(2,1)
            and (A.inv()*sp.diff(A,t)*R).subs(t,0) != sp.zeros(2,1)
        ),
    }, {"fixture": "DIRECT_NONCONFORMAL_GEOMETRY_AND_COUPLED_LEGENDRE_RATE"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
