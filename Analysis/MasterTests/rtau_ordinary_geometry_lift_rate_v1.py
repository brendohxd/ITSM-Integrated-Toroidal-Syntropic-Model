"""Check the exact material Legendre and geometry source composition."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_weak_trace_gradient_rate_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE+name for name in (
    "RES001_RTAU_WEAK_TRACE_GRADIENT_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_WEAK_MOMENTUM_REMAINDER_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_MATERIAL_GEOMETRY_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_DIFFERENTIATED_GEOMETRY_REMAINDER_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md",
))


def calculate():
    z, t = sp.symbols("z t", real=True)
    v,V,S,e,psi,m,n,sigma,F = (
        sp.Function(name)(t,z) for name in ("v","V","S","e","psi","m","n","sigma","F")
    )

    def D(value):
        return sp.diff(value,z)

    def M(value, weight=0):
        return sp.diff(value,t)-S*D(value)-weight*D(S)*value

    def L(value):
        return -D(V*D(value))/v

    def zero(value):
        return sp.cancel(sp.expand(value.doit())) == 0

    s, Z, u = D(psi), L(psi), M(psi)
    theta, upsilon = M(v,1)/v, M(V,-1)/V
    delta_theta = M(m)-D(sigma)-sigma*D(v)/v
    delta_upsilon = M(n)+D(sigma)-sigma*D(V)/V
    J = V*n*s
    A = -m*Z-D(J)/v
    d_e = D(v*e)/v
    J_star = V*n*D(u)+V*s*delta_upsilon+(upsilon-theta+d_e)*J-e*D(J)+V*D(F)
    R_star = -m*(M(Z)-e*D(Z))+(e*D(m)-delta_theta)*Z+(D(d_e)-D(theta))*J/v
    direct = M(A)-e*D(A)+L(F+sigma*s)
    defect = direct-(R_star-D(J_star)/v+sigma*D(Z))

    a,b,c,rp,rq,q = (
        sp.Function(name)(t) for name in ("a","b","c","rp","rq","q")
    )
    remainder = (rp-b*rq-c*q)/a
    rate = (
        sp.diff(rp,t)-b*sp.diff(rq,t)-sp.diff(b,t)*rq
        -c*sp.diff(q,t)-sp.diff(c,t)*q-sp.diff(a,t)*remainder
    )/a
    return {
        "material_geometry_flux_local_and_paired_shift_match_direct_row": zero(defect),
        "previous_clock_and_metric_shift_pair_is_kept_without_shift_rate": (
            not zero(defect+sigma*D(Z))
            and not sp.simplify(J_star).has(sp.diff(sigma,t))
            and not sp.simplify(R_star).has(sp.diff(sigma,t))
        ),
        "reverse_product_rule_keeps_relative_advection_coefficient": (
            zero(-e*D(J)+e*(D(V*s)*n+V*s*D(n)))
            and not zero(e*D(J))
        ),
        "material_legendre_rate_keeps_the_moving_inverse_and_both_constraint_rates": (
            zero(sp.diff(remainder,t)-rate)
            and not zero(sp.diff(remainder,t)-rate-sp.diff(a,t)*remainder/a)
        ),
    }, {
        "scope": "CONDITIONAL_FIRST_FORCE_GEOMETRY_POTENTIAL_RATE",
        "combined_inverse_second_row_and_domain": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
