"""Check the frozen reciprocal graph principal form and compatible test."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_nonlinear_galerkin_rate_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_COMPATIBLE_GALERKIN_ENERGY_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_REPORT_2026-11-28.md",
    "RES001_RTAU_TIME_TANGENT_FAST_RECOVERY_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_REPORT_2026-11-25.md",
))


def calculate():
    z = sp.Symbol("z", real=True)
    m, o, V, u = (sp.Function(name)(z) for name in ("m", "o", "V", "u"))
    divergence = lambda stiffness, f: -(stiffness * f.diff(z)).diff(z)
    fourth = u + m * divergence(V, o**2 * divergence(V, m * u))
    principal = m * o * V
    second = lambda f: f + divergence(principal, f)
    difference = sp.expand(fourth - second(second(u)))
    top = sp.expand(fourth).coeff(u.diff(z, 4))
    weight = sp.expand(principal * (u/m).diff(z)**2).coeff(u.diff(z)**2)

    c1, c2, f, p = sp.symbols("c1 c2 f p", real=True)
    rotation = sp.Matrix([[0, -1], [1, 0]])
    rates = sp.Matrix([-c1*p, c2*f])
    test = rotation * sp.Matrix([f, p])
    matrix = sp.Matrix([[1, 2, 0, 1], [2, 0, 3, 0]])
    complement = sp.eye(4)[:, :2]
    repair = sp.eye(4) - complement*(matrix*complement).inv()*matrix
    return {
        "fast_graph_squared_reference_agrees_at_fourth_and_third_order": (
            top == principal**2
            and difference.coeff(u.diff(z, 4)) == difference.coeff(u.diff(z, 3)) == 0
        ),
        "difference_has_lower_derivatives_to_control": (
            difference != 0 and weight == o*V/m
        ),
        "signed_reciprocal_rows_align_with_constant_rotated_second_derivative": (
            rates == sp.diag(c1, c2)*test and test.dot(rates) == c1*p**2+c2*f**2
        ),
        "finite_band_repair_imposes_reference_constraint_with_fixed_complement": (
            matrix*repair == sp.zeros(2, 4) and repair*repair == repair
            and repair*complement == sp.zeros(4, 2)
        ),
    }, {
        "scope": "CONDITIONAL_DISCRETE_H3_FAST_RECOVERY_AT_FIXED_ORDINARY_HIGH_BOUND",
        "uniform_nonlinear_lifespan": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
