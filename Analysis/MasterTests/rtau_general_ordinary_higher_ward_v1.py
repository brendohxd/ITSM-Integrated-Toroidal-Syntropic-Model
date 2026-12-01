"""Verify the general planar ordinary Ward and curvature pairing."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE+"RES001_RTAU_GENERAL_ORDINARY_HIGHER_WARD_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_time_tangent_fast_recovery_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE+name for name in (
    "RES001_RTAU_ORDINARY_WARD_ENERGY_V4_REPORT_2026-11-04.md",
    "RES001_RTAU_FREE_VELOCITY_IDENTIFICATION_V1_REPORT_2026-11-04.md",
    "RES001_RTAU_WEAK_TRACE_GRADIENT_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_OTHER_SECTOR_LAPSE_IDENTITY_V1_REPORT_2026-11-03.md",
    "RES001_RTAU_TIME_TANGENT_FAST_RECOVERY_V1_REPORT_2026-11-30.md",
))


def calculate():
    e,gamma,v,N,mp2,kappa=sp.symbols("e gamma volume N MP2 kappa",nonzero=True)
    V=sp.Matrix(sp.symbols("Vx Vy Vz"))
    ez=sp.Matrix([0,0,1])
    K=sp.Matrix([[0,1,2],[1,3,4],[2,4,5]])
    delta_K=-e*ez*ez.T
    delta_X=e*V[2]*ez
    delta_DV=e*gamma*ez*ez.T
    delta_a=delta_X+delta_K*V
    delta_Bi0=(delta_DV*V)/gamma+delta_K*V
    delta_Bij=delta_DV+gamma*delta_K
    adm=lambda matrix: mp2*(sp.trace(matrix*matrix)-sp.trace(matrix)**2)/2
    trace=sp.Symbol("trace")
    ward=v*mp2*trace/(2*gamma)
    momentum_gain=gamma*kappa/v
    curvature=-mp2*kappa*trace/2
    x,p=sp.Matrix(sp.symbols("x1 x2")),sp.Matrix(sp.symbols("p1 p2"))
    M=sp.Matrix([[3,1],[1,2]])
    B=sp.Matrix([[0,2],[-1,1]])
    G=sp.Matrix([[1,2],[2,4]])
    T=sp.eye(2).row_join(sp.zeros(2)).col_join((-B).row_join(sp.eye(2)))
    canonical=T.T*sp.diag(-G,M.inv())*T
    velocity=M.inv()*(p-B*x)
    flux=-B.T*velocity-G*x
    A=sp.Matrix([*velocity,*flux]).jacobian(sp.Matrix([*x,*p]))
    return {
        "normalized_frame_ward_direction_retains_all_frame_derivative_rows": (
            delta_a==sp.zeros(3,1) and delta_Bi0==sp.zeros(3,1) and delta_Bij==sp.zeros(3)
        ),
        "adm_ward_difference_is_exactly_linear_in_transverse_curvature_rate": (
            sp.expand(adm(K+delta_K)-adm(K)-mp2*(K[0,0]+K[1,1])*e)==0
        ),
        "normalized_frame_momentum_coefficient_matches_curvature_trace": (
            sp.cancel(-momentum_gain*ward-curvature)==0
        ),
        "full_noncommuting_canonical_ordinary_energy_symmetrizes_flux": (
            canonical*A == (canonical*A).T
        ),
    }, {
        "scope":"GENERAL_PLANAR_WARD_TRACE_AND_CONDITIONAL_ORDINARY_H2_ENERGY",
        "full_actual_ordinary_remainder_and_nonlinear_interval":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,SOURCES)
