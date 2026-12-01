"""Verify the constrained ordinary material flux identities."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_general_ordinary_higher_ward_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md",
    "RES001_RTAU_NORMAL_FORM_TIME_DRIFT_V1_REPORT_2026-11-14.md",
    "RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md",
))


def zero(matrix):
    return all(sp.expand(entry) == 0 for entry in matrix)


def calculate():
    A = sp.Matrix([[4, 1, -1], [1, 3, 1], [-1, 1, 4]])
    B = sp.Matrix([[2, 1, 1], [0, -1, 2], [1, -1, 1]])
    G = sp.Matrix([[-2, 1, 0], [1, -3, 2], [0, 2, 1]])
    J = sp.Matrix([1, -2, 3])
    E = sp.eye(3)[:, :2]
    w = sp.Matrix([0, 0, 2])
    r, k = sp.Matrix([1, 2, 4]), sp.Matrix([2, -1, 3])
    x, u = sp.Matrix(sp.symbols("x1 x2")), sp.Matrix(sp.symbols("u1 u2"))
    c, g = sp.symbols("c g")
    nu = sp.Symbol("nu")
    U = E * u + w + J * nu
    pi = A * U + B * E * x + r
    phi = B.T * U + G * E * x + k
    recovered_nu = sp.solve((J.T * pi)[0] - c, nu)[0]
    direct_p = E.T * pi.subs(nu, recovered_nu)
    direct_flux = E.T * phi.subs(nu, recovered_nu)

    lift = J * (J.T * A * J).inv()
    material_offset = (sp.eye(3) - lift * J.T * A) * w + lift * (sp.Matrix([c]) - J.T * r)
    M = E.T * (A - A * lift * J.T * A) * E
    C = E.T * (B - A * lift * J.T * B) * E
    H = E.T * (G - B.T * lift * J.T * B) * E
    p_offset = E.T * (A * material_offset + r)
    flux_offset = E.T * (B.T * material_offset + k)

    p = sp.Matrix(sp.symbols("p1 p2"))
    trace, current = sp.Matrix([[2, 1]]), sp.Matrix([[0, 3]])
    kernel, section = sp.Matrix([-1, 2]), sp.Matrix([sp.Rational(1, 2), 0])
    f = sp.Symbol("f")
    gradient = kernel * f + section * (current * p + sp.Matrix([g]))
    velocity_rhs = M.inv() * (p - C * gradient - p_offset)
    direct_velocity = sp.Matrix(list(sp.linsolve(
        direct_p.subs(dict(zip(x, gradient)), simultaneous=True) - p, tuple(u)
    ))[0])
    reconstructed_flux = direct_flux.subs(dict(zip(x, gradient)), simultaneous=True)
    reconstructed_flux = reconstructed_flux.subs(dict(zip(u, direct_velocity)), simultaneous=True)
    flux_rhs = C.T * velocity_rhs + H * gradient + flux_offset

    return {
        "direct_legendre_and_constraint_solve_matches_affine_schur": zero(
            direct_p - M * u - C * x - p_offset
        ),
        "direct_flux_matches_dual_schur_with_affine_terms": zero(
            direct_flux - C.T * u - H * x - flux_offset
        ),
        "curvature_reconstruction_retains_momentum_and_trace_current": zero(
            trace * gradient - current * p - sp.Matrix([g])
        ),
        "direct_two_constraint_reconstruction_matches_velocity_and_flux": (
            zero(direct_velocity - velocity_rhs) and zero(reconstructed_flux - flux_rhs)
        ),
        "dropping_integrated_momentum_or_trace_current_changes_flux": (
            not zero(flux_rhs.diff(c)) and not zero(flux_rhs.diff(g))
        ),
        "mixed_blocks_and_nonzero_modulus_rate_are_exercised": (
            A * B != B * A and C != C.T and not zero(
                p_offset - E.T * (A * lift * (sp.Matrix([c]) - J.T * r) + r)
            )
        ),
    }, {
        "scope": "EXACT_AFFINE_SCHUR_AND_CONDITIONAL_NONLINEAR_ORDINARY_H2_ESTIMATE",
        "full_coupled_interval": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
