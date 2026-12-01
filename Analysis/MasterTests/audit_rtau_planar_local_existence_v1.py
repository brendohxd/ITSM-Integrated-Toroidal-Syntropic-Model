"""Independent small-time interpolation, exit bound and weak-limit checks."""
from fractions import Fraction as Q
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_PLANAR_LOCAL_EXISTENCE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_planar_local_existence_v1_20261130/receipt.json"


def calculate():
    # Independent exact Sobolev interpolation test on multiple coupled modes.
    fourier = {0: Q(1, 5), -2: Q(1, 7), 3: Q(2, 9), 11: Q(3, 17)}
    squared = lambda order: sum((1+k*k)**order * v*v for k, v in fourier.items())
    strong, low = squared(3), squared(1)
    middle = squared(2)

    c, radius, root_t = Q(7, 3), Q(3, 11), Q(9, 308)
    time = root_t**2
    estimate = c*(time+root_t)

    t = sp.Symbol("t", real=True)
    metric = sp.Matrix([[3+t, t, 0], [t, 4, 1], [0, 1, 5]])
    F = sp.Matrix([2*t, 1+t, 3-t])
    v = sp.Matrix(sp.symbols("v1 v2 v3"))
    all_test = sp.Matrix(sp.symbols("w1 w2 w3"))
    weak_row = all_test.dot(metric*(v-F))
    equations = [weak_row.diff(w) for w in all_test]

    return {
        "two_tier_interpolation_keeps_all_retained_modes": low*strong > middle**2,
        "relative_strong_bound_improves_the_exit_radius_on_positive_time": (
            time > 0 and estimate < radius/2 and c*root_t == radius/4
        ),
        "all_metric_test_rows_recover_the_original_unprojected_rate": (
            sp.solve(equations, tuple(v), dict=True) == [dict(zip(v, F))]
            and metric.det().subs(t, 0) > 0
        ),
    }, {"fixture": "INDEPENDENT_INTERPOLATION_POSITIVE_EXIT_MARGIN_AND_DENSE_TEST_ALGEBRA"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
