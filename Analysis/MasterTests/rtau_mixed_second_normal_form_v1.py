"""Exact cancellation, rate orders and shift pullback for the mixed principal change."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_MIXED_SECOND_NORMAL_FORM_V1_SPEC_2026-11-29.md"
PARENT = BASE + "rtau_local_energy_and_background_audit_v1_20261129/receipt.json"
SOURCES = (
    GATE + "RES001_RTAU_LOCAL_ENERGY_AND_BACKGROUND_V1_REPORT_2026-11-29.md",
    GATE + "RES001_RTAU_PERIODIC_PRINCIPAL_COMPOSITION_V2_REPORT_2026-11-04.md",
    GATE + "RES001_RTAU_PHYSICAL_ADVECTION_COMPOSITION_V1_REPORT_2026-11-14.md",
    GATE + "RES001_RTAU_NORMAL_FORM_TIME_DRIFT_V1_REPORT_2026-11-14.md",
)


def calculate():
    z, t = sp.symbols("z t", real=True)
    kap, a, d = sp.symbols("kappa a d", positive=True)
    A = sp.Matrix([[0, kap*a], [-d, 0]])
    C = sp.Matrix(2, 2, [sp.Function(f"c{i}")(z) for i in range(4)])
    D_o, D_f = (sp.Matrix(2, 2, sp.symbols(symbol+"0:4")) for symbol in ("bo", "bf"))
    R_fo = sp.I*A*C.diff(z) + C*D_o-D_f*C
    K = -A.inv()*R_fo
    nil = sp.BlockMatrix([[sp.zeros(2), sp.zeros(2)], [K, sp.zeros(2)]]).as_explicit()
    C_of = sp.Matrix(2, 2, sp.symbols("p:4"))
    cross = sp.BlockMatrix([[sp.zeros(2), C_of], [C, sp.zeros(2)]]).as_explicit()
    afull = sp.diag(sp.zeros(2), A)
    B_diag = sp.diag(D_o, D_f)
    B = B_diag-cross*afull+afull*cross
    multiplier = sp.I*(cross*afull).diff(z)+sp.I*afull*cross.diff(z)+cross*B-B_diag*cross

    speed, m, o, V, j, J = [sp.Function(s)(t, z) for s in ("v", "m", "o", "V", "j", "J")]
    # Pullback along z_t=-v and J_t=-v_z J.
    dt = lambda f: sp.diff(f,t)-speed*sp.diff(f,z)
    J_rate = -sp.diff(speed,z)*J
    mm, oo = m/sp.sqrt(J), o/sp.sqrt(J)
    potential = V/J
    point = {J:1}
    def at_rate(f):
        return sp.diff(f,t).subs(sp.diff(J,t),J_rate).subs(point)-speed*sp.diff(
            f.subs(point),z
        )
    x = sp.Rational(22,7)
    p2_bound_sq = 2*(x**2/6+x**4/90)
    return {
        "left_primitive_reverse_multiplier_uses_both_registered_rows": (
            multiplier[2:, :2] - R_fo
        ).applyfunc(sp.expand) == sp.zeros(2),
        "second_reverse_multiplier_cancels_for_the_actual_force_block": (
            A*K + R_fo
        ).applyfunc(sp.cancel) == sp.zeros(2),
        "one_way_change_and_inverse_annihilate_second_composition": (
            (sp.eye(4)+nil)*(sp.eye(4)-nil)
        ).applyfunc(sp.simplify) == sp.eye(4),
        "pullback_both_graph_norm_weights_keep_Jacobian": (
            sp.simplify(at_rate(mm)-dt(m)-m*sp.diff(speed,z)/2) == 0
            and sp.simplify(at_rate(oo)-dt(o)-o*sp.diff(speed,z)/2) == 0
        ),
        "pullback_divergence_and_potential_use_different_Jacobian_weights": (
            sp.simplify(at_rate(potential)-dt(V)-V*sp.diff(speed,z)) == 0
            and sp.simplify(at_rate(j)-dt(j)) == 0
        ),
        "L1_to_H1_norm_of_two_primitives_has_finite_explicit_bound": (
            p2_bound_sq < sp.Rational(25,4)
        ),
    }, {
        "scope": "CONDITIONAL_REGISTERED_MIXED_PRINCIPAL_AND_FAST_TRANSPORT",
        "mixed_perturbation_space": "ORDINARY_L2_FAST_H1",
        "ordinary_to_fast_multiplication": "CANCELLED_WITH_PERIODIC_MEANS_RETAINED",
        "full_generator_and_background_persistence": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
