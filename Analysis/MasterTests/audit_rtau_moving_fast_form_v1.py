"""Independent weak-rate high/low and finite-range projection controls."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_MOVING_FAST_FORM_V1_SPEC_2026-11-29.md"
PARENT = "Analysis/MasterTests/outputs/rtau_moving_fast_form_v1_20261129/receipt.json"


def calculate():
    n = sp.Symbol("n", positive=True, integer=True)
    high = sp.sqrt(1 + (n + 3)**4)
    low = sp.sqrt(1 + 3**4)
    multiplier = (high + low) / 2 + (high**2 + low**2 - 2) / (2 * (high + low))
    z = sp.Symbol("z", real=True)
    a, psi, xi, W = (sp.Function(name)(z) for name in ("a", "psi", "xi", "W"))
    long_row = 2 * a * sp.diff(a * (W / a), z) - sp.diff(psi, z) * xi
    compatibility = sp.Matrix([[1, 2, 0, 3], [0, 1, 1, -1]])
    selected_smooth_slots = sp.Matrix([[1, 0], [0, 0], [0, 1], [0, 0]])
    right_inverse = selected_smooth_slots * (compatibility * selected_smooth_slots).inv()
    projection = sp.eye(4) - right_inverse * compatibility
    return {
        "all_three_Fourier_slots_are_mean_free": all(
            sp.integrate(sp.sin(k * z), (z, -sp.pi, sp.pi)) == 0 for k in (3, n, n + 3)
        ),
        "fixed_low_and_unit_graph_high_control_has_quadratic_growth": sp.limit(
            n * multiplier / (n**2 * sp.sqrt(high * low)), n, sp.oo
        ) == 1 / sp.sqrt(low),
        "high_low_spectral_remainder_decays_at_order_two": sp.limit(
            n**2 * (multiplier - high), n, sp.oo
        ) == low**2 - 1,
        "Hminus1_rate_control_stays_bounded": sp.limit(
            n / sp.sqrt(1 + n**2), n, sp.oo
        ) == 1,
        "pure_momentum_original_row_includes_integrating_factor": sp.expand(
            long_row.subs(sp.diff(W, z), sp.diff(psi, z) * xi / (2 * a))
        ) == 0,
        "smooth_finite_rank_correction_preserves_homogeneous_range": (
            compatibility * projection == sp.zeros(2, 4)
            and projection**2 == projection
        ),
    }, {
        "control": "NONZERO_MODE_FOURIER_AND_LINEAR_RANGE",
        "actual_constraint_argument": "ANALYTIC_IN_OWNING_REPORT",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
