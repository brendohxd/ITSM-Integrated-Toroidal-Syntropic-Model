"""Compare the direct constrained differential and moving Schur rows."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_ORDINARY_MIXED_TANGENT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_nonlinear_ordinary_flux_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_STRONG_DENSITY_L2_SOURCE_V1_REPORT_2026-11-04.md",
))


def calculate():
    t = sp.Symbol("t")
    A = sp.Matrix([[4 + t, 1, -1], [1, 3, 1 - t], [-1, 1 - t, 5]])
    B = sp.Matrix([[2, 1 + t, 0], [0, -1, 2], [1, -1, 1]])
    G = sp.Matrix([[-2, 1, 0], [1, -3 - t, 2], [0, 2, 1]])
    J = sp.Matrix([1 + t, -2, 3])
    E = sp.eye(3)[:, :2]
    modulus_rate = sp.Matrix([0, 0, 2 - t])
    r, k = sp.Matrix([1, 2 + t, 4]), sp.Matrix([2, -1, 3 + t])
    P = sp.Matrix([sp.Rational(1, 2) + t, -3 + 2 * t])
    c = sp.Matrix([2 - t])
    g, F = 3 + t, 2 - t
    trace, current = sp.Matrix([[2 + t, 1]]), sp.Matrix([[0, 3 + t]])
    section = sp.Matrix([0, 1])
    kernel = sp.Matrix([1, -2 - t])
    X = kernel * F + section * (current.dot(P) + g)

    at_zero = lambda entry: entry.subs(t, 0)
    rate = lambda entry: at_zero(entry.diff(t))
    momentum_map = E.row_join(J).T
    velocity_map = E.row_join(J)
    rhs = P.col_join(c) - momentum_map * (A * modulus_rate + B * E * X + r)
    linear = momentum_map * A * velocity_map
    direct_initial = at_zero(linear).inv() * at_zero(rhs)
    direct_rate = at_zero(linear).inv() * (rate(rhs) - rate(linear) * direct_initial)
    momentum = sp.Matrix(sp.symbols("u1 u2 nu"))
    raw_flux = E.T * (B.T * (velocity_map * momentum + modulus_rate) + G * E * X + k)
    direct_flux_rate = rate(raw_flux).subs(dict(zip(momentum, direct_initial)))
    direct_flux_rate += at_zero(raw_flux.jacobian(momentum)) * direct_rate

    lift = J * (J.T * A * J).inv()
    offset = (sp.eye(3) - lift * J.T * A) * modulus_rate + lift * (c - J.T * r)
    M = E.T * (A - A * lift * J.T * A) * E
    C = E.T * (B - A * lift * J.T * B) * E
    H = E.T * (G - B.T * lift * J.T * B) * E
    p_offset = E.T * (A * offset + r)
    phi_offset = E.T * (B.T * offset + k)
    velocity = at_zero(M).inv() * at_zero(P - C * X - p_offset)
    moving_rate = at_zero(M).inv() * (rate(P - C * X - p_offset) - rate(M) * velocity)
    moving_flux_rate = rate(C.T) * velocity + at_zero(C.T) * moving_rate + rate(H * X + phi_offset)
    frozen_trace_rate = at_zero(kernel) * rate(F) + section * (at_zero(current).dot(rate(P)) + rate(g))

    return {
        "direct_gradient_satisfies_full_moving_curvature_constraint": (
            rate(trace.dot(X) - current.dot(P) - g) == 0
            and rate(trace).dot(at_zero(X)) != 0
        ),
        "direct_constrained_velocity_jet_matches_schur_jet": (
            direct_rate[:2, :] == moving_rate
        ),
        "direct_projected_flux_jet_matches_schur_jet": direct_flux_rate == moving_flux_rate,
        "frozen_trace_and_frozen_schur_mass_are_rejected": (
            frozen_trace_rate != rate(X)
            and rate(M) * velocity != sp.zeros(2, 1)
        ),
        "integrated_momentum_and_modulus_rate_affect_affine_jet": (
            E.T * at_zero(A * lift) * rate(c) != sp.zeros(2, 1)
            and E.T * at_zero(A * (sp.eye(3) - lift * J.T * A))
            * rate(modulus_rate) != sp.zeros(2, 1)
        ),
    }, {
        "scope": "ORDINARY_MIXED_TANGENT_CONDITIONAL_L2_FORCING",
        "fast_constraint_induced_H1_forcing": "OPEN",
        "compatible_evolution_and_residence": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
