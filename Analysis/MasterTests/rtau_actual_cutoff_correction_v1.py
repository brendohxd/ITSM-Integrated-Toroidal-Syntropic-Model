"""Check the compatible projected fast inverse and exact Schur correction identities."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_ACTUAL_CUTOFF_CORRECTION_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_ordinary_edge_schur_audit_v2_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_ORDINARY_EDGE_SCHUR_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
))


def calculate():
    metric = sp.Matrix([[6, 1, -1, 1], [1, 4, 1, 0], [-1, 1, 3, 1], [1, 0, 1, 5]])
    ordinary = sp.eye(4)[:, :1]
    fast = sp.eye(4)[:, 1:3]
    trial = ordinary.row_join(fast)
    principal = sp.Matrix([[0, 0], [0, 2], [-3, 0], [2, -1]])
    remainder = sp.Matrix([2, -1, 4, 1])
    f = sp.Matrix(sp.symbols("f1 f2"))
    v = (trial.T*metric*trial).inv()*trial.T*metric*(principal*f+remainder)
    mass = fast.T*metric*fast
    H = mass.inv()*fast.T*metric*ordinary
    D_f = mass.inv()*fast.T*metric
    lift = ordinary-fast*H
    B_o = (lift.T*metric*lift).inv()*lift.T*metric
    L = D_f*principal
    B = B_o*principal
    correction = B*L.inv()
    observed = v[1:, :] + H*v[:1, :]
    difference = v[:1, :]-correction*observed-(B_o-correction*D_f)*remainder

    t = sp.Symbol("t")
    oo, ff, hh, kk = (sp.Function(name)(t) for name in ("o", "f", "h", "k"))
    tilde = ff+hh*oo
    corrected = oo-kk*tilde
    weak_schur = oo.diff(t)-kk*(ff.diff(t)+hh*oo.diff(t))
    rate = corrected.diff(t)
    return {
        "compressed_fast_and_ordinary_responses_use_different_schur_rows": (
            lift.T*metric*fast == sp.zeros(1, 2)
            and L.det() != 0 and B != sp.zeros(1, 2)
        ),
        "actual_observed_rate_contains_fast_mass_cross_coefficient": (
            (observed-D_f*(principal*f+remainder)).applyfunc(sp.expand) == sp.zeros(2, 1)
            and H != sp.zeros(2, 1)
        ),
        "exact_schur_correction_eliminates_high_fast_principal": (
            difference.applyfunc(sp.expand) == sp.zeros(1, 1)
        ),
        "both_moving_correction_terms_survive_the_state_rate": (
            sp.expand(rate-weak_schur+kk.diff(t)*tilde+kk*hh.diff(t)*oo) == 0
            and sp.expand(rate-weak_schur).coeff(kk.diff(t)) == -ff-hh*oo
            and sp.expand(rate-weak_schur).coeff(hh.diff(t)) == -kk*oo
        ),
    }, {
        "scope": "ACTUAL_HIGH_FAST_COMPRESSED_INVERSE_AND_FROZEN_SCHUR_CUTOFF_CORRECTION",
        "moving_high_norm_rate_and_uniform_lifespan": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
