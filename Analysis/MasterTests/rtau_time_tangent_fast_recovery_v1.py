"""Check original spatial recovery and the autonomous time tangent."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE+"RES001_RTAU_TIME_TANGENT_FAST_RECOVERY_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_flattened_reciprocal_rate_audit_v2_20261130/receipt.json"
SOURCES = tuple(GATE+name for name in (
    "RES001_RTAU_FLATTENED_RECIPROCAL_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_MATERIAL_GEOMETRY_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_ACTUAL_WEAK_RATE_COMPOSITION_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_WEAK_WARD_CHARGE_TRANSPORT_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md",
))


def calculate():
    z,t = sp.symbols("z t",real=True)
    v,V,S,psi,d,pi,Fs,measure,E,Sigma,Lreg = (
        sp.Function(name)(t,z) for name in (
            "v","V","S","psi","d","pi","Fs","M","E","Sigma","Lreg",
        )
    )
    beta = sp.Symbol("beta",real=True)
    D = lambda value: sp.diff(value,z)
    time = lambda value: sp.diff(value,t)
    theta = (time(v)-D(S*v))/v
    Vdot = time(V)-S*D(V)+D(S)*V
    Z = -D(V*D(psi))/v
    u = time(psi)-S*D(psi)
    Lu = -D(V*D(u))/v
    L1psi = -theta*Z-D(Vdot*D(psi))/v
    nonreciprocal_flux = S*pi-measure*Fs-2*beta*d*Z*D(psi)
    canonical_rate = D(nonreciprocal_flux+d*D(Z))+beta*measure*(E-Sigma)-beta*Lreg
    recovery_flux = canonical_rate-D(nonreciprocal_flux)-beta*measure*(E-Sigma)+beta*Lreg
    a,b,g,f1,f2 = sp.symbols("a b g f1 f2")
    q = sp.Matrix([a,b])
    flow = sp.Matrix([a*b+g, a**2/2+g*b])
    total_derivative = flow.jacobian(sp.Matrix([a,b,g]))*sp.Matrix([f1,f2,1])
    fixed_gauge = flow.jacobian(q)*sp.Matrix([f1,f2])
    return {
        "actual_auxiliary_recovery_retains_material_stiffness_and_shift": (
            sp.cancel(sp.expand(time(Z)-Lu-L1psi-S*D(Z))) == 0
            and sp.cancel(sp.expand(time(Z)-Lu-S*D(Z))) != 0
        ),
        "canonical_clock_recovery_keeps_induced_density_and_local_regulator": (
            sp.expand(recovery_flux-D(d*D(Z))) == 0
            and sp.expand(recovery_flux-beta*Lreg-D(d*D(Z))) != 0
        ),
        "time_tangent_keeps_prescribed_external_gauge_derivative": (
            (total_derivative-fixed_gauge) == sp.Matrix([1,b])
        ),
    }, {
        "scope":"CONDITIONAL_ACTUAL_TIME_TANGENT_BALANCED_FAST_RECOVERY",
        "ordinary_higher_energy_and_background_existence":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,SOURCES)
