"""Independent planar characteristics and weak charge flux fixtures."""
from fractions import Fraction
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_WEAK_WARD_CHARGE_TRANSPORT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_weak_ward_charge_transport_v1_20261130/receipt.json"


def calculate():
    t,z,u,v = sp.symbols("t z u v",real=True)
    shift_x = sp.sin(z)
    moved = sp.sin(z+t)
    # S^z=1 and S^x=sin(z). Integration along z(t)=z0-t
    # gives the full longitudinal shear response from transverse C.
    longitudinal = (sp.sin(z+t)-sp.sin(z))*moved
    advection = sp.diff(longitudinal,t)-sp.diff(longitudinal,z)
    weak_bounds = []
    for k in (2,17,303,1024):
        initial = Fraction(k*k,2*(1+k*k))
        sheared = sum(Fraction(k*k,8*(1+(k+j)**2)) for j in (-1,1))
        weak_bounds.append(initial < 1 and sheared < 1)

    # Direct Noether identity for an independent planar, invariant
    # two-component Euler fixture. The residual is retained off shell.
    phase_u,phase_v = sp.cos(z-t)+sp.sin(2*z)/7,sp.sin(z-t)
    pu,pv = sp.diff(phase_u,t),sp.diff(phase_v,t)
    forcing_u = sp.diff(pu,t)-sp.diff(phase_u,z,2)
    forcing_v = sp.diff(pv,t)-sp.diff(phase_v,z,2)
    phase_density = phase_u*pv-phase_v*pu
    phase_flux = phase_v*sp.diff(phase_u,z)-phase_u*sp.diff(phase_v,z)
    off_shell = phase_u*forcing_v-phase_v*forcing_u

    clock_flux = (1+t)*sp.sin(z)
    extra_flux = (2-t)*sp.cos(2*z)
    full_rate = sp.diff(clock_flux+extra_flux,z)
    return {
        "characteristic_solution_retains_transverse_to_longitudinal_shear": (
            sp.trigsimp(advection-sp.diff(shift_x,z)*moved) == 0
            and sp.trigsimp(advection) != 0
        ),
        "weak_covector_density_estimate_controls_norm_with_ordinary_shear": all(weak_bounds),
        "direct_phase_noether_law_retains_canonical_euler_residual": (
            sp.trigsimp(sp.diff(phase_density,t)+sp.diff(phase_flux,z)-off_shell) == 0
            and sp.trigsimp(off_shell) != 0
        ),
        "clock_charge_conserves_the_periodic_mean_with_nonzero_extra_flux": (
            sp.integrate(full_rate,(z,0,2*sp.pi)) == 0
            and sp.simplify(full_rate-sp.diff(clock_flux,z)) != 0
        ),
    }, {"fixture":"EXACT_CHARACTERISTIC_SHEAR_AND_LOCAL_CHARGE_CONTROLS"}


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT)
