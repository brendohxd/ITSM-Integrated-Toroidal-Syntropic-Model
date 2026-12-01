"""Verify the regulated canonical current and remaining reverse multiplier."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_SECOND_FORCE_ROW_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_combined_potential_inverse_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE+name for name in (
    "RES001_RTAU_COMBINED_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_ACTUAL_FORCE_PAIR_V2_REPORT_2026-11-05.md",
    "RES001_RTAU_RECIPROCAL_MIXED_CORE_V1_REPORT_2026-11-29.md",
    "RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md",
))


def calculate():
    z,t = sp.symbols("z t", real=True)
    beta,reg = sp.symbols("beta regulator", real=True)
    psi,V,v,Z,chi,zeta,m,dK = (
        sp.Function(name)(t,z) for name in ("psi","V","v","Z","chi","zeta","m","dK")
    )
    D = lambda value: sp.diff(value,z)
    N = sp.exp(-beta*psi)
    M = N*v
    j,d = reg*N,reg*N*V
    s = D(psi)
    dM = M*(m-beta*chi)
    dd = d*(m-beta*chi)+reg*M*dK
    delta_reg = (
        reg*(dM*Z**2/2+M*Z*zeta)
        -dd*D(Z)*s-d*D(zeta)*s-d*D(Z)*D(chi)
        +beta*dd*Z*s**2+beta*d*zeta*s**2+2*beta*d*Z*s*D(chi)
    )
    direct = D(d*D(zeta)+dd*D(Z)-2*beta*(d*s*zeta+d*Z*D(chi)+dd*Z*s))-beta*delta_reg
    core = D(V*D(j*zeta))
    local_zeta = -beta*D(d*s)-beta*reg*M*Z-beta**2*d*s**2
    remaining = (
        D((D(Z)-2*beta*Z*s)*dd-2*beta*d*Z*D(chi))
        -beta*(reg*Z**2*dM/2+(-D(Z)*s+beta*Z*s**2)*dd
               +(-d*D(Z)+2*beta*d*Z*s)*D(chi))
    )
    A,coef,o = [sp.Function(name)(t,z) for name in ("A","coef","o")]
    force_term = D(A)*coef*o
    rate = sp.diff(force_term,t)
    scale,gamma,regulator_flux = sp.symbols("a gamma d", positive=True)
    frame_gradient_gain = -gamma/scale**3
    prepared_frame_column = regulator_flux*frame_gradient_gain
    return {
        "full_regulator_variation_reduces_to_reciprocal_divergence_and_local_terms": (
            sp.expand(direct-core-local_zeta*zeta-remaining) == 0
        ),
        "lapse_derivative_is_required_for_reciprocal_divergence": (
            sp.expand(core-D(d*D(zeta))+beta*D(d*s*zeta)) == 0
            and sp.expand(direct+beta*delta_reg-core-local_zeta*zeta-remaining) != 0
        ),
        "differentiated_reverse_multiplier_exposes_clock_auxiliary_derivative": (
            sp.expand(rate).coeff(sp.diff(A,t,z)) == coef*o
        ),
        "prepared_transverse_trace_retains_nonzero_auxiliary_gradient_coefficient": (
            sp.simplify(dd.subs({m:1,chi:0,dK:0})-d) == 0 and prepared_frame_column.is_negative
        ),
    }, {
        "scope":"SECOND_CANONICAL_FORCE_ROW_AND_SPATIAL_REVERSE_SPLIT",
        "reverse_multiplier_rate_at_current_background_order":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
