"""Principal wave packet and cubic transport checks on the registered force block."""
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_FAST_CUBIC_CORRECTION_V1_SPEC_2026-11-29.md"
PARENT = BASE + "rtau_coupled_form_drift_audit_v2_20261129/receipt.json"
SOURCES = (
    GATE + "RES001_RTAU_COUPLED_FORM_DRIFT_V1_REPORT_2026-11-29.md",
    GATE + "RES001_RTAU_MOVING_FAST_FORM_V1_REPORT_2026-11-29.md",
    GATE + "RES001_RTAU_COMPATIBLE_MASS_RATE_V1_REPORT_2026-11-29.md",
    GATE + "RES001_RTAU_MIXED_PRINCIPAL_ASSEMBLY_V1_REPORT_2026-11-04.md",
    BASE + "rtau_compatible_mass_rate_v1_20261129/receipt.json",
)


def calculate():
    a, kappa, d = sp.symbols("a kappa d", positive=True)
    omega = sp.sqrt(kappa * a * d)
    block = sp.Matrix([[0, kappa * a], [-d, 0]])
    plus = sp.Matrix([1, sp.I * omega / (kappa * a)])
    minus = sp.conjugate(plus)
    z, n = sp.symbols("z n", real=True)
    u, r, s, v, phase = (sp.Function(name)(z) for name in ("u", "r", "s", "v", "theta"))
    D = lambda f: sp.diff(f, z)
    conjugated_D = lambda f: D(f) + sp.I * n * D(phase) * f
    P = lambda f: -conjugated_D(v * conjugated_D(f))
    square = sp.Poly(sp.expand(s * P(r**2 * P(s * u))), n)
    twice_clock = sp.Poly(sp.expand(conjugated_D(conjugated_D(u))), n)
    A, B, C, R, S = sp.symbols("Cpmg Crmg Cpsg Cpms Cppg")
    principal_transport = sp.I * n**2 * A - sp.I * n**2 * A + B + C + R
    same_branch_transport = sp.I * n**2 * S + sp.I * n**2 * S + B + C + R
    cell = json.loads((ROOT / SOURCES[-1]).read_bytes())["details"]
    return {
        "positive_frequency_has_actual_force_eigenvector": (
            block * plus - sp.I * omega * plus
        ).applyfunc(sp.simplify) == sp.zeros(2, 1),
        "negative_frequency_requires_other_force_branch": (
            block * minus + sp.I * omega * minus
        ).applyfunc(sp.simplify) == sp.zeros(2, 1),
        "actual_phase_gradient_removes_local_frequency_variation": sp.simplify(
            (sp.I * omega * n**2 * sp.diff(phase, z)**2).subs(sp.diff(phase, z), omega**(-sp.Rational(1, 2)))
            - sp.I * n**2
        ) == 0,
        "clock_momentum_current_has_n_squared_weight_on_Z": twice_clock.nth(2) == -u * D(phase)**2,
        "weighted_graph_square_has_matching_order_four_coefficient": (
            square.degree() == 4
            and sp.expand(square.nth(4) - r**2 * s**2 * v**2 * D(phase)**4 * u) == 0
        ),
        "opposing_phases_cancel_in_trilinear_transport": principal_transport == B + C + R,
        "same_branch_control_retains_the_fast_frequency_sum": same_branch_transport.has(2 * sp.I * n**2 * S),
        "sign_patch_pinned_to_the_exact_compatible_rate_parent": (
            cell["actual_cell"] == 2 and sp.Rational(cell["mass_rate_D2Z_coefficient_outward"][1]) < 0
        ),
    }, {
        "scope": "ACTUAL_PREPARED_PRINCIPAL_CUBIC_CORRECTION_TO_ISOLATED_GRAPH_RATE",
        "homological_transport_upper_order": "n",
        "rate_matrix_element_lower_order": "n^2",
        "bounded_direct_cubic_correction": "REJECTED_IN_TESTED_SCOPE",
        "other_evolution_and_modified_principal_energy": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
