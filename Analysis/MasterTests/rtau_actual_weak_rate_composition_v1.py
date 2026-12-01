"""Verify the untransformed-rate identities and original auxiliary range."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_ACTUAL_WEAK_RATE_COMPOSITION_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_frequency_split_second_change_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE+name for name in (
    "RES001_RTAU_ACTUAL_CORRECTED_DENSITY_V1_REPORT_2026-11-05.md",
    "RES001_RTAU_OTHER_SECTOR_LAPSE_IDENTITY_V1_REPORT_2026-11-03.md",
    "RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md",
    "RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md",
))


def calculate():
    t,z,eps = sp.symbols("t z eps",real=True)
    v,V,psi,dv,dV,chi = (
        sp.Function(name)(t,z) for name in ("v","V","psi","dv","dV","chi")
    )
    D = lambda value: sp.diff(value,z)
    time = lambda value: sp.diff(value,t)
    v_eps,V_eps,psi_eps = v+eps*dv,V+eps*dV,psi+eps*chi
    Z_eps = -D(V_eps*D(psi_eps))/v_eps
    variation = lambda value: sp.diff(value,eps).subs(eps,0)
    Z = Z_eps.subs(eps,0)
    zeta = variation(Z_eps)
    flux = dV*D(psi)+V*D(chi)
    Sigma,N,p,mu,K,rest = (
        sp.Function(name)(t,z) for name in ("Sigma","N","p","mu","K","rest")
    )
    beta = sp.Symbol("beta",real=True)
    sigma,dN,dmu = (
        sp.Function(name)(t,z) for name in ("sigma","dN","dmu")
    )
    # Exact other-sector Ward cancellation changes both the coefficient
    # and the tangent. Keep normalization M = N mu in this check.
    dM = dN*mu+N*dmu
    other = -beta*N*mu*Sigma-eps*beta*(N*mu*sigma+dM*Sigma)
    perturb = (N+eps*dN)*(beta*p-K)*(Sigma+eps*sigma)+p*other/(mu+eps*dmu)+rest
    other_sector_tangent = variation(perturb)
    alpha,primitive,c = (
        sp.Function(name)(t,z) for name in ("alpha","primitive","c")
    )
    corrected = sigma-c*primitive-alpha*D(chi)
    corrected_rate = (
        time(sigma)-time(c)*primitive-c*time(primitive)
        -time(alpha)*D(chi)-alpha*D(time(chi))
    )
    return {
        "original_weighted_auxiliary_source_is_an_exact_divergence": (
            sp.cancel(v*zeta+dv*Z+D(flux)) == 0
        ),
        "differentiated_original_auxiliary_source_keeps_all_weight_rates": (
            sp.cancel(time(v)*zeta+v*time(zeta)+time(dv)*Z+dv*time(Z)+D(time(flux))) == 0
            and sp.cancel(v*time(zeta)+dv*time(Z)+D(time(flux))) != 0
        ),
        "other_sector_tangent_cancels_lapse_reaction_with_full_measure_rate": (
            sp.cancel(other_sector_tangent+K*(N*sigma+dN*Sigma)) == 0
        ),
        "corrected_density_rate_is_triangular_in_raw_rates_and_keeps_drift": (
            sp.cancel(time(corrected)-corrected_rate) == 0
            and sp.cancel(time(corrected)-corrected_rate-time(c)*primitive) != 0
        ),
    }, {
        "scope":"UNTRANSFORMED_COMPATIBLE_WEAK_RATES_AND_AUXILIARY_WEIGHT_TRANSPORT",
        "nonlinear_background_and_other_constraint_persistence":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
