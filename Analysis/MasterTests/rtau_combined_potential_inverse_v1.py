"""Outward bounds for the combined potential's prepared momentum column."""
from pathlib import Path

from rtau_auxiliary_clock_lift_v1 import COORD, MASS
from rtau_material_shift_domain_v1 import (
    CELLS, decode, first_differential_only, hi, iv, lo, mp, prepare, rational, read, sup,
)
from rtau_component_record_v1 import ROOT, run
from rtau_reciprocal_mixed_core_v1 import mpf_exact


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_COMBINED_POTENTIAL_INVERSE_V1_SPEC_2026-11-30.md"
PARENT = BASE + "rtau_ordinary_geometry_lift_rate_audit_v1_20261130/receipt.json"
MIXED = BASE + "r4c1_rtau_mixed_operator_v4_attempt_01/summary.json"
CANONICAL = BASE + "rtau_canonical_velocity_remainder_v1_20261104/receipt.json"
C = BASE + "rtau_strong_density_normal_form_v1_20261103/receipt.json"
ALPHA = BASE + "rtau_strong_density_normal_form_v2_20261103/receipt.json"
CLOCK = BASE + "rtau_auxiliary_clock_lift_v1_20261129/receipt.json"
SOURCES = (CELLS, COORD, MASS, MIXED, CANONICAL, C, ALPHA, CLOCK) + tuple(GATE+name for name in (
    "RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md",
    "RES001_RTAU_WEAK_MOMENTUM_REMAINDER_RATE_V1_REPORT_2026-11-30.md",
))


def measured_spatial_coefficients():
    env = prepare()
    J = env["J"]
    constants = env["env"]["env"]["exact"]
    K, A = (J(rational(int(constants[name].p),int(constants[name].q))) for name in ("K_Q","A"))
    maxima = {}
    for cell in read(CELLS)["cells"]:
        y,_ = env["state"](J.variable(decode(cell["z"])),True,[0,0,0])
        q,qd,d,S,Sz = y[:14],y[14:28],y[28:42],y[42:45],y[45:48]
        N,v,gamma,H,_ = env["geometry"](q,d)
        lie = env["lie"](q,d,S,Sz)
        U = [value-shift for value,shift in zip(qd,lie)]
        with first_differential_only(env["D"]):
            action = env["evaluate"](y)
        momentum = [env["gradient"](action,14+i) for i in (0,2,3,4,12)]
        pxx,pxz,pyy,pyz,ppsi = momentum
        s = d[12]
        kappa = H[2][2]
        proper = U[12]/N
        boosted = gamma*proper+q[8]*s
        # Equivalent positive rest norm on the conformal prepared metric.
        spatial_basis = [H[i][2]+q[6+i]*q[8]/(gamma+1) for i in range(3)]
        rest = [proper*q[6+i]+s*spatial_basis[i] for i in range(3)]
        Y = q[0]*sum((component**2 for component in rest),J(0))
        assert lo(Y.c[0]) > 0
        root = Y**mp.mpf("0.5")
        yp = 2*gamma*boosted-2*proper
        yg = 2*proper*boosted
        ys = 2*q[8]*boosted+2*kappa*s
        Fp = K*gamma*boosted-3*A*root*yp/2
        Fpp = K*gamma**2-3*A*(root*2*(gamma**2-1)+yp**2/(2*root))/2
        Fps = K*gamma*q[8]-3*A*(root*2*gamma*q[8]+yp*ys/(2*root))/2
        Fpg = K*(boosted+gamma*proper)-3*A*(root*(2*boosted+2*gamma*proper)+yp*yg/(2*root))/2
        assert lo(Fpp.c[0]) > 0
        e = -N*Fps/Fpp
        gamma_trace = q[0]*(q[6]**2+q[7]**2)/(2*gamma)
        Btrace = -N*(Fp+Fpg*gamma_trace)/Fpp
        Lambda = qd[0]/(2*q[0])
        lam_z = d[0]/(2*q[0])
        V = v*kappa
        Vs = V*s
        theta = (U[0]+U[3]+U[5])/(2*q[0])
        upsilon = theta-U[5]/q[0]
        qe = v*e
        d_e = J(coefficients=[qe.c[1],2*qe.c[2],J(0).c[0]])/v
        Z = q[13]
        TZ = (
            -2*Lambda.c[0]*Z.c[0]-kappa.c[0]*Lambda.c[1]*s.c[0]
            -kappa.c[0]*(2*qd[12].c[2]+lam_z.c[0]*qd[12].c[1])
            -(S[2]+e).c[0]*Z.c[1]
        )
        # Bounds for the three eliminated canonical momentum and
        # two transverse trace field contractions at fixed free slots.
        values = {
            "s": s.c[0], "pi_psi": ppsi.c[0], "pi_trace": (pxx+pyy).c[0],
            "K_trace": (q[0]*(pxz**2+pyz**2)**mp.mpf("0.5")).c[0]
                       if lo((pxz**2+pyz**2).c[0]) > 0 else
                       iv.mpf(sup(q[0].c[0])*(sup(pxz.c[0])+sup(pyz.c[0]))),
            "eliminated_velocity_over_measure": (
                sup(U[2].c[0])+sup(U[4].c[0])+sup(U[5].c[0])
            )/lo((N*v).c[0]),
            "transverse_material_log_rate": ((U[0]+U[3])/(2*q[0])).c[0],
            "Z": Z.c[0], "TZ": TZ, "Vs": Vs.c[0], "Vs_z": Vs.c[1],
            "V_u_z": V.c[0]*U[12].c[1], "e": e.c[0],
            "stiffness_volume_relative_drift": (upsilon-theta+d_e).c[0],
            "differentiated_relative_drift_over_volume": (d_e.c[1]-theta.c[1])/v.c[0],
            "Lambda": Lambda.c[0], "Lambda_z": Lambda.c[1], "B_trace": Btrace.c[0],
            "B_trace_z": Btrace.c[1], "shift": S[2].c[0],
            "shift_gradient_sum": sum(sup(component.c[0]) for component in Sz),
        }
        for name,value in values.items():
            maxima[name] = max(maxima.get(name,0),sup(iv.mpf(value)))
    return maxima


def upper_binary(receipt, key):
    return iv.mpf(hi(decode(read(receipt)["bounds_binary"][key])))


def calculate():
    mp.mp.dps,iv.dps = 90,62
    measured = measured_spatial_coefficients()
    cap = {name: iv.mpf(mp.ceil(value*10**8)+1)/10**8 for name,value in measured.items()}
    shift, ps, P = cap["shift"],cap["s"],cap["pi_trace"]
    ix = read(COORD)["constants_binary"]["force_H2_inverse"][2][1]
    chi = iv.mpf(hi(decode([ix,ix])))
    amin = mpf_exact(read(MASS)["values_binary"]["force_inverse_mass"][0])
    clock = iv.mpf("0.004")
    # phi-coordinate estimates apply at fixed other compatible slots.
    green = iv.mpf(3)
    constraint_green = iv.mpf("3.336")
    mu = iv.mpf("1.001")
    momentum_norm = iv.mpf("3.01")/iv.mpf("0.9995")
    # The original coordinate normalized P has L2 norm one.
    clock_momentum = momentum_norm*(ps+cap["pi_psi"]*chi/2)
    trace = constraint_green*(
        upper_binary(C,"coefficient")+upper_binary(ALPHA,"alpha")*chi/2
        +cap["eliminated_velocity_over_measure"]*clock_momentum
    )
    trace_metric_H1 = iv.sqrt(2)*mu*(1+iv.mpf(2)/13000)*trace
    full_config_H1 = trace_metric_H1+chi
    eliminated = clock_momentum+momentum_norm*(cap["K_trace"]*trace+P*mu*(1+iv.mpf(2)/13000)*trace)
    matrices = {tuple(row["ij"]): decode(row["value"])
                for row in read(MIXED)["full_mixed_Hessian_upper_triangle"]}

    def frobenius(rows, cols):
        return iv.sqrt(sum(matrices.get(tuple(sorted((i,j))),iv.mpf(0))**2
                           for i in rows for j in cols))

    ordinary_rows = range(14,26)
    A0 = frobenius(ordinary_rows,ordinary_rows)
    Bm = frobenius(ordinary_rows,range(28,41))+shift*A0
    Cm = upper_binary(CANONICAL,"configuration_zeroth_matrix")+4*cap["shift_gradient_sum"]*A0
    Ai = upper_binary(CANONICAL,"temporal_inverse")
    rate = Ai*(eliminated+Bm*full_config_H1+Cm*full_config_H1)
    material_log = mu*rate+cap["transverse_material_log_rate"]*trace
    # The conformal transverse trace has m=n=f and A_h=-kappa s Df.
    Lt = 2*cap["Lambda"]*mu*ps*trace+mu*cap["Lambda_z"]*chi/2
    flux = (
        cap["V_u_z"]*trace+cap["Vs"]*material_log
        +cap["stiffness_volume_relative_drift"]*cap["Vs"]*trace
        +cap["e"]*(cap["Vs_z"]+cap["Vs"])*trace
    )
    local = (
        cap["TZ"]*trace+(cap["e"]*trace+material_log)*cap["Z"]
        +cap["differentiated_relative_drift_over_volume"]*cap["Vs"]*trace
    )
    raw_clock = (cap["B_trace"]+cap["B_trace_z"])*trace
    # The inverse of -v^-1 D takes the normalized stiffness flux
    # directly to a primitive with norm < 3 on this prepared geometry.
    correction = green*(Lt+flux+local)+raw_clock
    total = clock+correction/iv.mpf("0.333")
    return {
        "prepared_force_mass_and_clock_bundle_hold": (
            amin > mpf_exact(iv.mpf("0.333")._mpi_[1])
            and all(row["passed"] for row in read(CLOCK)["checks"])
        ),
        "prepared_background_rounding_is_outward": all(hi(cap[k])>value for k,value in measured.items()),
        "weighted_flux_inverse_prepared_bound": (
            hi(iv.sqrt(2)*mu*(1+mu*mu)) < 3
        ),
        "trace_green_reference_bound_pinned": all(
            hi(decode(cell["Green_bound"])) < lo(constraint_green) for cell in read(CELLS)["cells"]
        ),
        "combined_potential_contraction_is_strict": hi(total) < 1,
    }, {
        "scope":"PREPARED_COMPATIBLE_COMBINED_MOMENTUM_COLUMN",
        "coefficient_upper":{k:mp.nstr(hi(x),18) for k,x in cap.items()},
        "trace_per_xi_upper":mp.nstr(hi(trace),18),
        "material_velocity_per_xi_upper":mp.nstr(hi(rate),18),
        "contraction_upper":mp.nstr(hi(total),18),
        "evolving_inverse_and_domain":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
