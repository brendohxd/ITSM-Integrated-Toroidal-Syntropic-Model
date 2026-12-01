"""Independent canonical-flow controls for the moving reconstruction."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_EVOLVING_COMPARISON_FRAME_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_evolving_comparison_frame_v1_20261130/receipt.json"


def calculate():
    t = sp.Symbol("t", real=True)
    q, r, s, p, b, c = u = sp.symbols("q r s p b c", real=True)
    j = sp.zeros(6)
    j[:3, 3:] = sp.eye(3)
    j[3:, :3] = -sp.eye(3)
    change = sp.Matrix([q, r, s, p+2*q*r, b+q*q, c])
    lift = change.jacobian(u)
    h = p+2*q*r+3*q*s+q*q*r
    flow = j*sp.Matrix([sp.diff(h, coordinate) for coordinate in u])
    reconstructed = lift*flow
    state = dict(zip(u, [t, 0, 0, 0, -t*t-t**3/3, -3*t*t/2]))
    columns = sp.eye(6)[:, [0, 3, 1, 4]]*sp.diag(1, 3, 1, 2)
    physical = lift.subs(state)*columns
    applied = reconstructed.jacobian(u).subs(state)*columns
    drift = physical.diff(t)
    actual = (applied-drift).applyfunc(sp.expand)
    push = lift.subs(state)*flow.jacobian(u).subs(state)*columns
    gram = physical.T*j*physical
    projector = physical*gram.inv()*physical.T*j
    full_pairing = physical.T*j*actual
    forward = full_pairing[2:, :2]
    reverse = full_pairing[:2, 2:]
    so, sf = gram[:2, :2], gram[2:, 2:]
    leakage = ((sp.eye(6)-projector)*actual).applyfunc(sp.expand)

    # The time derivative of the frame labels adds its own term, even
    # when its first-order change is completely outside the two planes.
    changing = columns.copy()
    changing[2, 0] = t
    moving = lift.subs(state)*changing
    moving_applied = reconstructed.jacobian(u).subs(state)*changing
    moving_defect = (moving_applied-moving.diff(t)).applyfunc(sp.expand)
    expected = lift.subs(state)*(flow.jacobian(u).subs(state)*changing-changing.diff(t))

    return {
        "background_rate_and_canonical_map": (
            flow.subs(state) == sp.Matrix(list(state.values())).diff(t)
            and lift.T*j*lift == j
        ),
        "actual_reconstruction_drift_cancels_only_after_differentiation": (
            actual == push and drift != sp.zeros(6, 4) and applied != actual
        ),
        "label_jet_retains_complementary_rate": (
            moving_defect == expected.applyfunc(sp.expand)
            and (moving_defect-expected-lift.subs(state)*changing.diff(t)).applyfunc(sp.expand)[2, 0] == -1
        ),
        "weighted_reverse_and_unweighted_transpose_rejection": (
            forward != sp.zeros(2) and reverse == forward.T
            and so.inv()*reverse != (sf.inv()*forward).T
        ),
        "nonzero_full_complement_with_exact_in_plane_reciprocity": (
            leakage[5, 0] == -3 and (physical.T*j*leakage).applyfunc(sp.expand) == sp.zeros(4)
        ),
    }, {
        "scope": "INDEPENDENT_FINITE_CANONICAL_CONTROLS",
        "physical_tangent_propagator": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
