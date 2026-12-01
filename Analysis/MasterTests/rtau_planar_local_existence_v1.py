"""Verify relative nonlinear metric projection and time-rate bootstrap algebra."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_PLANAR_LOCAL_EXISTENCE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_full_schur_ordinary_energy_audit_v2_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_FULL_SCHUR_ORDINARY_ENERGY_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md",
))


def calculate():
    x = sp.Symbol("x", real=True)
    W = sp.Matrix([[3+x, 1+x], [1+x, 4]])
    F = sp.Matrix([2-x, 1+x**2])
    e = sp.Matrix([1, 0])
    precision = e.dot(W*e)
    velocity = e * (e.dot(W*F)/precision)
    W0, F0, v0 = (a.subs(x, 0) for a in (W, F, velocity))
    z = velocity-v0
    defect = velocity-F
    d0 = v0-F0
    relative = e.dot(W*(F-F0)) - e.dot(W*z + (W-W0)*d0)
    E = z.dot(W*z)
    exact_relative_rate = E.diff(x)*velocity[0]
    expected_rate = 2*z.dot(W*F.diff(x)*z[0]) + z.dot(W.diff(x)*z)*F[0]
    expected_rate += z.dot(W.diff(x)*z)*defect[0]
    expected_rate += 2*z.dot(W*F.diff(x)*v0[0])
    expected_rate -= 2*z.dot(W.diff(x)*defect)*velocity[0]

    # Jacobian of the reconstructed chart carries both base and path differences.
    r, s, dr, ds = sp.symbols("r s dr ds")
    chart = sp.Matrix([r, s, r+s+r*s])
    point = sp.Matrix([r, s])
    push = chart.jacobian(point)
    direction = sp.Matrix([dr, ds])

    return {
        "anchored_rate_is_projected_at_exact_prepared_state": (
            e.dot(W0*d0) == 0 and z.subs(x, 0) == sp.zeros(2, 1)
        ),
        "relative_fast_test_retains_change_from_initial_metric": (
            sp.cancel(relative) == 0 and sp.cancel(e.dot((W-W0)*d0)) != 0
        ),
        "relative_mixed_rate_keeps_prepared_velocity_and_projection_defect": (
            sp.cancel(exact_relative_rate-expected_rate) == 0
            and sp.cancel(2*z.dot(W*F.diff(x)*v0[0])) != 0
        ),
        "strong_anchor_reconstruction_has_actual_nonlinear_chain_rule": (
            push*direction == sp.Matrix([dr, ds, dr*(1+s)+ds*(1+r)])
        ),
    }, {
        "scope": "PREPARED_PLANAR_LOCAL_SOBOLEV_EXISTENCE_ON_A_NONZERO_INTERVAL",
        "quantified_physical_validity_window": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
