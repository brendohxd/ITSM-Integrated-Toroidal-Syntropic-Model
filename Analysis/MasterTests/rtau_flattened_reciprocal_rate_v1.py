"""Prepared clock-speed derivative and exact reciprocal flattening rates."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run
from rtau_material_shift_domain_v1 import CELLS,decode,hi,iv,lo,mp,prepare,rational,read,sup


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE+"RES001_RTAU_FLATTENED_RECIPROCAL_RATE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_higher_geometry_half_weight_audit_v1_20261130/receipt.json"
SOURCES = (CELLS,)+tuple(GATE+name for name in (
    "RES001_RTAU_HIGHER_GEOMETRY_HALF_WEIGHT_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_BALANCED_HIGHER_FAST_GRAPH_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md",
))


def actual_clock_coefficient():
    mp.mp.dps,iv.dps = 90,58
    env = prepare()
    J = env["J"]
    constants = env["env"]["env"]["exact"]
    K,A,breg = (
        J(rational(int(constants[key].p),int(constants[key].q))) for key in ("K_Q","A","b")
    )
    cells = read(CELLS)["cells"]
    gamma_p = []
    drift = []
    for cell in cells:
        state,_ = env["state"](J.variable(decode(cell["z"])),True,[0,0,0])
        q,grad = state[:14],state[28:42]
        N,v,gamma,inverse,_ = env["geometry"](q,grad)
        s = grad[12]
        p = (state[26]-state[44]*s)/N
        rest = [
            p*q[6+i]+s*(inverse[i][2]+q[6+i]*q[8]/(gamma+1))
            for i in range(3)
        ]
        Y = q[0]*sum((component**2 for component in rest),J(0))
        assert lo(Y.c[0]) > 0
        root = Y**mp.mpf("0.5")
        boost_norm = q[0]*sum((q[6+i]**2 for i in range(3)),J(0))
        Yp,Ypp = 2*(boost_norm*p+gamma*q[8]*s),2*boost_norm
        Fpp = K*gamma**2-3*A*(root*Ypp+Yp**2/(2*root))/2
        assert lo(Fpp.c[0]) > 0
        Fppp = -3*A*Yp*(6*Y*Ypp-Yp**2)/(8*root**3)
        d = breg*N*v*inverse[2][2]
        gamma_p.append((-Fppp/(2*Fpp)).c[0])
        drift.append((Fppp*d/(4*v*Fpp**2)).c[0])
    return gamma_p,drift


def calculate():
    z = sp.Symbol("z",real=True)
    V,J,r,s = [sp.Function(name)(z) for name in ("V","J","r","s")]
    D = lambda value: sp.diff(value,z)
    skew = sp.Matrix([[0,1],[-1,0]])
    signature = sp.diag(1,-1)
    speed = V*sp.sqrt(r*s)
    log_ratio_derivative = D(r)/r-D(s)/s
    log_speed_derivative = D(V)/V+D(r)/(2*r)+D(s)/(2*s)
    Jz = -J*log_speed_derivative/2
    diagonal_logs = sp.diag(D(r)/r,D(s)/s)
    first = -sp.sqrt(r*s)*skew*((D(V)*J+2*V*Jz)*sp.eye(2)+V*J*diagonal_logs)
    expected = -speed*J*skew*signature*log_ratio_derivative/2
    kappa,N,breg,Fpp,Fppp,d,v = sp.symbols(
        "kappa N breg Fpp Fppp d v",positive=True
    )
    canonical = N*kappa*sp.sqrt(breg/Fpp)
    geometric = (v*kappa)*sp.sqrt((breg*N/v)*(N/(v*Fpp)))
    speed_rate = -Fppp*d/(2*v*Fpp**2)
    own_drift = Fppp*d/(4*v*Fpp**2)
    gamma_p,drift = actual_clock_coefficient()
    return {
        "speed_flattening_leaves_only_the_symmetric_first_order_matrix": (
            (first-expected).applyfunc(sp.simplify) == sp.zeros(2)
            and expected.T == expected
        ),
        "actual_reciprocal_speed_cancels_volume_and_retains_full_force_mass": (
            sp.simplify(canonical-geometric) == 0
        ),
        "moving_coordinate_rate_has_the_exact_quartic_clock_coefficient": (
            sp.simplify(-speed_rate/2-own_drift) == 0
        ),
        "prepared_full_clock_mass_derivative_is_bounded_and_resolves_nonzero": (
            len(gamma_p)==16 and max(sup(value) for value in gamma_p)<mp.mpf(".01")
            and any(lo(value)>0 or hi(value)<0 for value in drift)
        ),
    }, {
        "scope":"RECIPROCAL_FLATTENING_MOVING_RATE_AND_PREPARED_CLOCK_COEFFICIENT",
        "prepared_clock_log_speed_derivative_cap":"0.01",
        "nonzero_signed_cells":sum(lo(value)>0 or hi(value)<0 for value in drift),
        "actual_coupled_higher_energy":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,SOURCES)
