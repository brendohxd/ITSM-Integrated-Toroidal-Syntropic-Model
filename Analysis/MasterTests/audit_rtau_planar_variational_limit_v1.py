"""Independent weak-limit and full canonical response fixtures."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_PLANAR_VARIATIONAL_LIMIT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_planar_variational_limit_v1_20261130/receipt.json"


def calculate():
    t, eps = sp.symbols("t eps", real=True)
    n = sp.Symbol("n", integer=True, positive=True)
    q1, q2, q3, p1, p2, p3 = coordinates = sp.symbols("q1 q2 q3 p1 p2 p3")
    j = sp.zeros(6)
    j[:3, 3:] = sp.eye(3)
    j[3:, :3] = -sp.eye(3)
    hamiltonian = -2*q1*q2+p3*q1+p2*q3
    field = j*sp.Matrix([sp.diff(hamiltonian, q) for q in coordinates])
    solution = sp.Matrix([1, t*t/2, t, 2*t**3/3, 2*t, -t*t])
    start = solution.subs(t, 0)
    frame = sp.eye(6)[:, [0, 3, 1, 4]]
    readout = frame[:, 2]
    projected_rate = field.jacobian(coordinates)*start
    projection = frame*(frame.T*j*frame).inv()*frame.T*j
    actual = field.subs(dict(zip(coordinates, solution)), simultaneous=True)
    weak_limit_trap = sp.sin(n*eps)/n

    return {
        "uniform_value_limit_does_not_commute_with_offset_derivative": (
            sp.Abs(weak_limit_trap).rewrite(sp.sin) == sp.Abs(sp.sin(n*eps))/n
            and sp.limit(1/n, n, sp.oo) == 0
            and weak_limit_trap.diff(eps).subs(eps, 0) == 1
        ),
        "signed_readout_recovers_actual_initial_defect": (
            solution.diff(t) == actual
            and (readout.T*j*(solution-start))[0] == 2*t
            and readout.dot(j*projected_rate) == 2
        ),
        "off_plane_rate_is_present_and_feeds_back_into_plane": (
            (sp.eye(6)-projection)*projected_rate == sp.eye(6)[:, 2]
            and (projection*(solution-start-t*projected_rate))[1] == t*t/2
        ),
        "first_order_dynamical_comparison_remainder_has_zero_initial_rate": (
            (solution-start-t*projected_rate).subs(t, 0) == sp.zeros(6, 1)
            and (solution-start-t*projected_rate).diff(t).subs(t, 0) == sp.zeros(6, 1)
        ),
    }, {
        "scope": "INDEPENDENT_LIMIT_ORDER_AND_CANONICAL_DYNAMICS_CONTROLS",
        "physical_validity_window": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
