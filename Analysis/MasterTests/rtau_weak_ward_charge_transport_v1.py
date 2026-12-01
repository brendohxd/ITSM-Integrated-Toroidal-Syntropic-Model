"""Verify the planar Ward adjoint and the two charge differentials."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_WEAK_WARD_CHARGE_TRANSPORT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_actual_weak_rate_composition_audit_v2_20261130/receipt.json"
SOURCES = tuple(GATE+name for name in (
    "RES001_RTAU_ACTUAL_WEAK_RATE_COMPOSITION_V1_REPORT_2026-11-30.md",
    "RES001_R4C1_RTAU_CURRENT_TRANSPORT_V2_REPORT_2026-11-01.md",
    "RES001_RTAU_PLANAR_GAUGE_DOMAIN_V3_REPORT_2026-11-19.md",
    "RES001_R4C1_RTAU_CLOCK_FLUX_V1_REPORT_2026-11-01.md",
    "RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md",
))


def calculate():
    z,eps = sp.symbols("z eps",real=True)
    D = lambda value: sp.diff(value,z)

    def vector(prefix):
        return sp.Matrix([sp.Function(prefix+suffix)(z) for suffix in ("x","y","z")])

    C,S,g,dC,dS = [vector(name) for name in ("C","S","g","dC","dS")]
    ez = sp.Matrix([0,0,1])

    def lie(shift,residual):
        return D(shift[2]*residual)+ez*D(shift).dot(residual)

    adjoint = -S[2]*D(g)+g[2]*D(S)
    delta_lie = sp.diff(lie(S+eps*dS,C+eps*dC),eps).subs(eps,0)
    I,J,dI,dJ,u,v,pu,pv,du,dv,dpu,dpv = [
        sp.Function(name)(z) for name in ("I","J","dI","dJ","u","v","pu","pv","du","dv","dpu","dpv")
    ]
    delta_clock_flux = sp.diff(D((S[2]+eps*dS[2])*(I+eps*dI)+J+eps*dJ),eps).subs(eps,0)
    delta_phase = sp.diff((u+eps*du)*(pv+eps*dpv)-(v+eps*dv)*(pu+eps*dpu),eps).subs(eps,0)
    return {
        "covector_density_adjoint_keeps_transverse_shear": (
            sp.expand(g.dot(lie(S,C))-C.dot(adjoint)-D(S[2]*C.dot(g))) == 0
            and sp.expand(g.dot(lie(S,C))-C.dot(-S[2]*D(g))-D(S[2]*C.dot(g))) != 0
        ),
        "finite_centre_tangent_has_an_additive_ward_source": (
            (delta_lie-lie(S,dC)-lie(dS,C)).applyfunc(sp.expand) == sp.zeros(3,1)
            and lie(dS,C).applyfunc(sp.expand) != sp.zeros(3,1)
        ),
        "clock_density_tangent_retains_shift_and_full_spatial_current": (
            sp.expand(delta_clock_flux-D(S[2]*dI+I*dS[2]+dJ)) == 0
        ),
        "phase_charge_uses_all_four_canonical_tangent_terms": (
            sp.expand(delta_phase-(u*dpv+du*pv-v*dpu-dv*pu)) == 0
        ),
    }, {
        "scope":"SUPPLIED_COMPATIBLE_WEAK_WARD_AND_FIXED_CHARGE_TRANSPORT",
        "nonlinear_background_and_moving_inverse":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,SOURCES)
