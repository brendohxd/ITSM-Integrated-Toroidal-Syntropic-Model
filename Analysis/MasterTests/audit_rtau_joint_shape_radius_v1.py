from fractions import Fraction as Q
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run
from rtau_joint_shape_radius_v1 import SPEC, OUT

SELF = Path(__file__).relative_to(ROOT).as_posix()
PARENT = OUT + "rtau_joint_shape_radius_v1_20261201/receipt.json"


def calculate():
    a, b1, b2, b3, c1, c2, c3 = s.symbols("a b1 b2 b3 c1 c2 c3", nonzero=True)
    b, c = s.Matrix([[b1, b2, b3]]), s.Matrix([c1, c2, c3])
    block = s.BlockMatrix([[s.Matrix([[a]]), b], [c, s.eye(3) + c*b/a]]).as_explicit()
    inverse = s.BlockMatrix([[s.eye(1)/a + b*c/a**2, -b/a], [-c/a, s.eye(3)]]).as_explicit()
    product = block * inverse
    r = Q("1e-310")
    bnd, second = Q("1e170"), Q("1e121")
    return {
        "full_schur_inverse_replays_both_orders": (
            (product - s.eye(4)).applyfunc(s.simplify) == s.zeros(4)
            and (inverse*block - s.eye(4)).applyfunc(s.simplify) == s.zeros(4)
        ),
        "frozen_trace_gives_wrong_solution_for_nonzero_couplings": (
            (block*s.Matrix([0, 1, 0, 0]))[0] == b1
        ),
        "joint_graph_ball_is_invariant_and_contractive": (
            bnd*second*r**2/2 + (2*bnd*second*r)*r < r
            and 2*bnd*second*r < Q(1, 4)
        ),
        "charge_control_keeps_a_positive_margin_above_half_anchor": (
            2*Q("2e61")*r < Q("2e-248")/2
        ),
    }, {"scope": "EXACT_BLOCK_INVERSE_AND_RATIONAL_CONTRACTION_CONTROL"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
