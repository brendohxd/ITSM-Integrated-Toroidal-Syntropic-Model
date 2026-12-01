"""Verify the nonconformal auxiliary row and its paired shift split."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_DIFFERENTIATED_GEOMETRY_REMAINDER_V1_SPEC_2026-11-29.md"
PARENT = "Analysis/MasterTests/outputs/rtau_auxiliary_clock_lift_audit_v1_20261129/receipt.json"
SOURCES = tuple(
    GATE + filename for filename in (
        "RES001_RTAU_AUXILIARY_CLOCK_LIFT_V1_REPORT_2026-11-29.md",
        "RES001_RTAU_ACTUAL_FORCE_PAIR_V1_SPEC_2026-11-05.md",
        "RES001_RTAU_ACTUAL_FORCE_PAIR_V2_REPORT_2026-11-05.md",
        "RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md",
        "RES001_RTAU_RECIPROCAL_MIXED_CORE_V1_REPORT_2026-11-29.md",
    )
)


def calculate():
    z, t = sp.symbols("z t", real=True)
    v, V, psi, chi, m, n, b, sigma, F = (
        sp.Function(name)(t, z) for name in (
            "v", "V", "psi", "chi", "m", "n", "b", "sigma", "F",
        )
    )

    def D(value):
        return sp.diff(value, z)

    def T(value):
        return sp.diff(value, t)-b*D(value)

    def L(value):
        return -D(V*D(value))/v

    def zero(value):
        return sp.cancel(sp.expand(value.doit())) == 0

    s, Z = D(psi), L(psi)
    J = V*n*s
    metric = -m*Z-D(J)/v
    zeta = L(chi)+metric
    mg = D(sigma)+sigma*D(v)/v
    ng = -D(sigma)+sigma*D(V)/V
    gauge_flux = V*ng*s
    gauge_metric = -mg*Z-D(gauge_flux)/v
    nu = sp.diff(v, t)/v
    d = D(b)+b*D(v)/v
    flux = sp.diff(V, t)*D(chi)+T(J)-gauge_flux+d*J+V*D(F)
    local = -nu*zeta-(nu*m+T(m)-mg)*Z-m*T(Z)+sigma*D(Z)+D(d)*J/v
    operator_rate = sp.diff(L(chi), t)-L(sp.diff(chi, t))
    direct = operator_rate+T(metric)+L(F+sigma*s)

    o, q, r = (sp.Function(name)(t, z) for name in ("ordinary", "flux_row", "flux_tail"))
    divergence = -D(q*o+r)/v
    checks = {
        "volume_and_inverse_metric_lie_pair_is_scalar": zero(L(sigma*s)+gauge_metric-sigma*D(Z)),
        "complete_geometry_and_ordinary_row_equals_flux_plus_local_terms": zero(
            direct-local+D(flux)/v
        ),
        "omitting_either_shift_partner_fails_the_same_row": (
            not zero(direct-L(sigma*s)-local+D(flux)/v)
            and not zero(direct-gauge_metric-local+D(flux)/v)
        ),
        "separating_reverse_principal_keeps_coefficient_drift": zero(
            divergence+(q*D(o)+D(q)*o+D(r))/v
        ) and not zero(divergence+(q*D(o)+D(r))/v),
    }
    return checks, {
        "scope": "EXACT_PLANAR_GEOMETRY_ROW_WITH_PAIRED_SHIFT",
        "reverse_principal": "RETAINED",
        "combined_H1_closure_and_background_persistence": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
