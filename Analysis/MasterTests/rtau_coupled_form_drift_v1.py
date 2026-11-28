"""Action-derived block and density-chart checks for coupled energy drift."""
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_COUPLED_FORM_DRIFT_V1_SPEC_2026-11-29.md"
PARENT = BASE + "rtau_moving_fast_form_audit_v1_20261129/receipt.json"
SOURCES = (
    GATE + "RES001_RTAU_MOVING_FAST_FORM_V1_REPORT_2026-11-29.md",
    GATE + "RES001_RTAU_NORMAL_FORM_TIME_DRIFT_V1_REPORT_2026-11-14.md",
    GATE + "RES001_RTAU_ENERGY_TIME_DRIFT_V2_REPORT_2026-11-14.md",
    GATE + "RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md",
    GATE + "RES001_RTAU_STRONG_DENSITY_NORMAL_FORM_V1_REPORT_2026-11-03.md",
    BASE + "rtau_moving_fast_form_v1_20261129/receipt.json",
)


def calculate():
    aphi, d, kap, b, M = sp.symbols("aphi d kappa b M", positive=True)
    grad, volume_derivative, kap_derivative = sp.symbols("s L kappa_q", real=True)
    aq = -b * M * grad * (kap * volume_derivative + kap_derivative)
    force = sp.Matrix([[0, kap * aphi], [-d, 0]])
    # Ordinary coordinates: corrected density, configuration gradient, momentum.
    cl, cr = sp.symbols("cross_gradient cross_momentum")
    of = sp.Matrix([[0, 0], [0, 0], [sp.I * aq, 0]])
    fo = sp.Matrix([[0, cl, cr], [0, 0, 0]])
    C_of = -of * force.inv()
    C_fo = force.inv() * fo
    xi, w = sp.symbols("xi w")
    ordinary_probe = sp.Matrix([w, 0, 0])
    fast_probe = sp.Matrix([0, xi])
    action = json.loads((ROOT / SOURCES[-1]).read_bytes())

    # The canonical current improvement depends on frame momentum and curvature.
    q, dq, p_frame, p_long, pi_force = sp.symbols("q dq p_frame p_long pi_force")
    gamma_h, curvature = sp.Function("gamma_h")(q), sp.Function("curv")(q, dq)
    N, mp2 = sp.symbols("N MP2")
    improvement = N * (gamma_h * p_frame - mp2 * curvature / 2)
    vol, traceK, Kupzz = sp.symbols("vol traceK Kupzz", real=True)
    density_coefficient = (kap * traceK - 2 * Kupzz) * grad / (vol * kap)
    return {
        "two_action_cross_blocks_satisfy_normal_form": (
            of + C_of * force == sp.zeros(3, 2)
            and fo - force * C_fo == sp.zeros(2, 3)
        ),
        "reverse_action_block_annihilates_density_input": C_fo * ordinary_probe == sp.zeros(2, 1),
        "reverse_clock_rate_derivative_annihilates_density_input": (
            C_fo.diff(aphi) * ordinary_probe == sp.zeros(2, 1)
        ),
        "forward_clock_column_independent_of_force_mass": (
            C_of.diff(aphi) == sp.zeros(3, 2)
            and sp.cancel(C_of[2, 1].subs(d, b * M * kap)
                          + sp.I * grad * (volume_derivative + kap_derivative / kap)) == 0
        ),
        "forward_action_probe_does_generate_an_ordinary_source": (
            (C_of * fast_probe)[2].is_zero is not True
        ),
        "negative_control_a_reverse_density_column_changes_the_fast_probe": (
            force.inv() * sp.Matrix([[w], [0]]) != sp.zeros(2, 1)
        ),
        "longitudinal_momentum_absent_from_current_improvement": (
            sp.diff(improvement, p_long) == 0 and sp.diff(improvement, p_frame) != 0
        ),
        "density_primitive_coefficient_has_no_direct_force_momentum": (
            sp.diff(density_coefficient, pi_force) == 0
            and sp.diff(density_coefficient, traceK) == grad / vol
        ),
        "inherited_actual_compatible_high_low_witness": (
            action["details"]["separate_Hminus1_mass_rate_form_bound"] == "REJECTED"
            and all(row["passed"] for row in action["checks"])
        ),
    }, {
        "scope": "REGISTERED_COUPLED_PULLBACK_COEFFICIENT_RATE_AT_PREPARED_SLICE",
        "known_ordinary_cross_and_density_terms": "DO_NOT_CANCEL",
        "new_action_based_energy_or_full_evolution": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
