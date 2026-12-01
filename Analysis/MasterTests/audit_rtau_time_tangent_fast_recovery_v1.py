"""Independent periodic flux-recovery and original-mean checks."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_TIME_TANGENT_FAST_RECOVERY_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_time_tangent_fast_recovery_v1_20261130/receipt.json"


def calculate():
    z=sp.Symbol("z",real=True)
    sine,cosine=sp.sin(z),sp.cos(z)
    D=lambda value:sp.diff(value,z)
    mean=lambda value:sp.integrate(sp.expand_trig(value),(z,0,2*sp.pi))/(2*sp.pi)
    V_inverse=2+cosine/5
    d_inverse=1+sine/4
    v=1+cosine/7
    u=3+sp.Rational(199,100)*sine+sp.sin(2*z)/20
    Z=-sp.Rational(31,32)*cosine-sp.sin(2*z)/16+sp.Rational(31,448)
    raw_u_flux=cosine
    raw_z_flux=sine
    u_flux_constant=-mean(V_inverse*raw_u_flux)/mean(V_inverse)
    z_flux_constant=-mean(d_inverse*raw_z_flux)/mean(d_inverse)
    clock_direct=sp.simplify(-D(D(u)/V_inverse)/v)
    regulator_direct=sp.simplify(D(D(Z)/d_inverse))
    return {
        "direct_original_auxiliary_and_clock_fluxes_match_independent_recoveries": (
            sp.simplify(clock_direct-sine/v) == 0
            and sp.trigsimp(regulator_direct-cosine) == 0
            and sp.trigsimp(D(u)-V_inverse*(raw_u_flux+u_flux_constant)) == 0
            and sp.trigsimp(D(Z)-d_inverse*(raw_z_flux+z_flux_constant)) == 0
        ),
        "both_periodic_flux_constants_are_essential": (
            u_flux_constant == -sp.Rational(1,20)
            and z_flux_constant == -sp.Rational(1,8)
            and mean(V_inverse*raw_u_flux) != 0 and mean(d_inverse*raw_z_flux) != 0
        ),
        "clock_mean_and_original_weighted_auxiliary_mean_stay_distinct": (
            mean(u) == 3 and mean(v*Z) == 0 and mean(Z) == sp.Rational(31,448)
        ),
    }, {"fixture":"DIRECT_PERIODIC_ORIGINAL_FLUXES_AND_WEIGHTED_MEANS"}


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT)
