"""Verify exact full-fast and separated-band Schur identities."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_BUFFERED_FAST_PROJECTION_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_actual_cutoff_correction_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_ACTUAL_CUTOFF_CORRECTION_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_ORDINARY_EDGE_SCHUR_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_REPORT_2026-11-30.md",
))


def calculate():
    fast_metric = sp.Matrix([[4, 1, -1], [1, 3, 1], [-1, 1, 5]])
    ordinary_metric = sp.Matrix([[8, 1], [1, 7]])
    cross = sp.Matrix([[2, 1, -2], [-1, 0, 1]])
    trial = sp.eye(3)[:, :2]
    mass = trial.T*fast_metric*trial
    projection = trial*mass.inv()*trial.T*fast_metric
    Q = sp.eye(3)-projection
    lift = fast_metric.inv()*cross.T
    schur_full = ordinary_metric-cross*lift
    schur_finite = ordinary_metric-cross*trial*mass.inv()*trial.T*cross.T
    g = sp.Matrix([1, 2, -3])
    r = sp.Matrix([2, -1])
    rhs_fast = cross*Q*g
    direct = schur_finite.inv()*(schur_finite*r+rhs_fast)
    baseline = r

    return {
        "fast_elimination_uses_metric_orthogonality_with_omitted_modes": (
            trial.T*fast_metric*Q == sp.zeros(2, 3)
            and Q != sp.diag(0, 0, 1)
        ),
        "finite_schur_mass_defect_is_the_square_of_the_omitted_lift": (
            schur_finite-schur_full == (Q*lift).T*fast_metric*(Q*lift)
            and schur_finite != schur_full
        ),
        "fast_forcing_keeps_both_orthogonal_residuals": (
            rhs_fast == (Q*lift).T*fast_metric*Q*g
            and rhs_fast != sp.zeros(2, 1)
        ),
        "ordinary_velocity_difference_is_carried_by_schur_inverse": (
            direct-baseline == schur_finite.inv()*rhs_fast
        ),
    }, {
        "scope": "ACTUAL_COMPATIBLE_BUFFERED_FAST_TO_ORDINARY_H2_TRANSFER_AND_MASS",
        "ordinary_ward_density_energy_and_uniform_lifespan": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
