"""Actual action coefficient and exact reciprocal shape derivative."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run
from rtau_material_shift_domain_v1 import CELLS,decode,iv,lo,mp,prepare,rational,read,sup


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE+"RES001_RTAU_HIGHER_GEOMETRY_HALF_WEIGHT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_balanced_higher_fast_graph_audit_v1_20261130/receipt.json"
SOURCES = (CELLS,)+tuple(GATE+name for name in (
    "RES001_RTAU_BALANCED_HIGHER_FAST_GRAPH_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_FREQUENCY_SPLIT_SECOND_CHANGE_V1_REPORT_2026-11-30.md",
))


def prepared_force_trace():
    mp.mp.dps,iv.dps = 90,58
    env = prepare()
    J = env["J"]
    constants = env["env"]["env"]["exact"]
    K,A = (J(rational(int(constants[key].p),int(constants[key].q))) for key in ("K_Q","A"))
    lower_mass,upper_relative = mp.inf,mp.mpf(0)
    cells = read(CELLS)["cells"]
    for cell in cells:
        state,_ = env["state"](J.variable(decode(cell["z"])),True,[0,0,0])
        q,grad = state[:14],state[28:42]
        lapse,_,gamma,inverse,_ = env["geometry"](q,grad)
        p = (state[26]-state[44]*grad[12])/lapse
        s = grad[12]
        U = gamma*p+q[8]*s
        rest = [
            p*q[6+i]+s*(inverse[i][2]+q[6+i]*q[8]/(gamma+1))
            for i in range(3)
        ]
        Y = q[0]*sum((entry**2 for entry in rest),J(0))
        assert lo(Y.c[0]) > 0
        root = Y**mp.mpf("0.5")
        Yp,Yg = 2*gamma*U-2*p,2*p*U
        Ypp,Ypg,Yppg = 2*(gamma**2-1),2*U+2*gamma*p,4*gamma
        Fpp = K*gamma**2-3*A*(root*Ypp+Yp**2/(2*root))/2
        Fpp_gamma = 2*K*gamma-3*A*(
            Yg*Ypp/(2*root)+root*Yppg+Yp*Ypg/root-Yp**2*Yg/(4*root**3)
        )/2
        trace_gamma = q[0]*(q[6]**2+q[7]**2)/(2*gamma)
        lower_mass = min(lower_mass,lo(Fpp.c[0]))
        upper_relative = max(upper_relative,sup((Fpp_gamma*trace_gamma/Fpp).c[0]))
    return len(cells),lower_mass,upper_relative


def calculate():
    z,t,eps = sp.symbols("z t eps",real=True)
    V,n,u,r,s,dr,ds,b,F,db,dF,k = [
        sp.Function(name)(t,z) for name in ("V","n","u","r","s","dr","ds","b","F","db","dF","k")
    ]
    D = lambda value: sp.diff(value,z)
    C = sp.Matrix([[0,r],[-s,0]])
    dC = sp.Matrix([[0,dr],[-ds,0]])
    state = sp.Matrix([u,k])

    def P(value,stiffness=V):
        return -D(stiffness*D(value))

    direct = sp.diff((C+eps*dC)*P(state,V*(1+eps*n)),eps).subs(eps,0)
    comm = C*(P(n*state/2)-n*P(state)/2)
    reduced = (dC+n*C)*P(state)+comm+C*(D(V*D(n))*state/2)
    material_rate = sp.diff(n,t)-b*D(n)
    base_state_rate = C*P(state)+b*D(state)+sp.Matrix([F,F])
    variation_forcing = direct+db*D(state)+sp.Matrix([dF,dF])
    covariant_forcing = (
        variation_forcing+n*base_state_rate/2+sp.diff(n,t)*state/2
        -C*P(n*state/2)-b*D(n*state/2)
    )
    expected = (
        (dC+n*C)*P(state)+C*(D(V*D(n))*state/2)
        +material_rate*state/2+db*D(state)+sp.Matrix([dF+n*F/2,dF+n*F/2])
    )
    count,mass,relative = prepared_force_trace()
    return {
        "full_reciprocal_shape_variation_has_exact_half_weight_commutator": (
            (direct-reduced).applyfunc(sp.expand) == sp.zeros(2,1)
            and (direct-reduced+comm).applyfunc(sp.expand) != sp.zeros(2,1)
        ),
        "covariant_variation_keeps_material_weight_advection_and_source_rate": (
            (covariant_forcing-expected).applyfunc(sp.expand) == sp.zeros(2,1)
        ),
        "actual_prepared_force_legendre_branch_and_transverse_rate_are_bounded": (
            count == 16 and mass > 0 and relative < mp.mpf(".0001")
        ),
    }, {
        "scope":"HIGHER_RECIPROCAL_HALF_WEIGHT_AND_ACTUAL_PREPARED_LEGENDRE_TRACE",
        "prepared_relative_clock_coefficient_cap":"0.0001",
        "full_coupled_higher_nonlinear_estimate":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,SOURCES)
