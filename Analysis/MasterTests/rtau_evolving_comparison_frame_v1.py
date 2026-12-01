"""Exact controls for a moving, initially jet-matched comparison frame."""
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_EVOLVING_COMPARISON_FRAME_V1_SPEC_2026-11-30.md"
OUTPUTS = "Analysis/MasterTests/outputs/"
PARENT = OUTPUTS + "rtau_planar_local_existence_audit_v1_20261130/receipt.json"
ANCHOR = OUTPUTS + "rtau_a_column_reverse_v1_20261128/receipt.json"
SOURCES = (
    ANCHOR,
    GATE + "RES001_RTAU_A_COLUMN_REVERSE_V1_REPORT_2026-11-28.md",
    GATE + "RES001_RTAU_PLANAR_LOCAL_EXISTENCE_V1_REPORT_2026-11-30.md",
    GATE + "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
    GATE + "RES001_R4C1_RTAU_SYMPLECTIC_CHARGE_FRAME_V1_REPORT_2026-11-01.md",
)


def calculate():
    t = sp.Symbol("t", real=True)
    j = sp.Matrix([[0, 1], [-1, 0]])
    omega = sp.diag(j, j, j)
    e = [sp.eye(6)[:, k] for k in range(6)]
    ordinary = sp.Matrix.hstack(e[0], (1+t)*e[1]+t*e[4])
    fast = sp.Matrix.hstack(e[2]+t**2*e[0], (1+2*t)*e[3]+t**2*e[1]+t*e[5])
    so, sf, cross = ordinary.T*omega*ordinary, fast.T*omega*fast, ordinary.T*omega*fast
    fast_perp = fast-ordinary*so.inv()*cross
    perp_gram = fast_perp.T*omega*fast_perp
    corrected = sf+cross.T*so.inv()*cross
    changed = sf-cross.T*so.inv()*cross
    frame = sp.Matrix.hstack(
        ordinary*sp.diag(1, so[0, 1].subs(t, 0)/so[0, 1]),
        fast_perp*sp.diag(1, perp_gram[0, 1].subs(t, 0)/perp_gram[0, 1]),
    )
    gram = sp.diag(j, j)
    projector = (frame*gram.inv()*frame.T*omega).applyfunc(sp.cancel)
    raw = sp.Matrix.hstack(ordinary, fast)
    jet_change = (frame.diff(t)-raw.diff(t)).subs(t, 0)
    anchor = json.loads((ROOT/ANCHOR).read_bytes())
    sign, mantissa, exponent, _ = anchor["details"]["forward_pairing"][0][1]["endpoints"][0]
    lower = (-1)**sign * mantissa * sp.Integer(2)**exponent
    guard = sp.Rational("0.00008469")

    return {
        "schur_sign_and_nontrivial_correction": (
            (perp_gram-corrected).applyfunc(sp.cancel) == sp.zeros(2)
            and (perp_gram-changed).applyfunc(sp.cancel) != sp.zeros(2)
        ),
        "full_gram_fixed_with_changing_planes": (
            (frame.T*omega*frame).applyfunc(sp.cancel) == gram
            and cross != sp.zeros(2) and projector.diff(t).subs(t, 0) != sp.zeros(6)
        ),
        "block_scaling_leaves_initial_cross_jets_unchanged": (
            frame.subs(t, 0) == raw.subs(t, 0)
            and cross.diff(t).subs(t, 0) == sp.zeros(2)
            and jet_change != sp.zeros(6, 4)
            and (raw.subs(t, 0).T*omega*jet_change)[:2, 2:] == sp.zeros(2)
            and (raw.subs(t, 0).T*omega*jet_change)[2:, :2] == sp.zeros(2)
        ),
        "symplectic_projection_and_split": (
            (projector**2-projector).applyfunc(sp.cancel) == sp.zeros(6)
            and (frame.T*omega*(sp.eye(6)-projector)).applyfunc(sp.cancel) == sp.zeros(4, 6)
        ),
        "actual_prepared_signed_entry_supports_positive_margin": (
            2*guard < lower and anchor["physics_pass"] is False
        ),
    }, {
        "scope": "EVOLVING_CANONICAL_COMPARISON_FRAME_WITH_ANCHORED_CROSS_PAIRINGS",
        "allowed_entry_drift": str(guard),
        "tangent_initial_value_evolution": "OPEN",
        "numerical_time_window": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
