"""Check nonlinear physical charge, projected auxiliary sign and chart jets."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_compatible_galerkin_energy_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_COMPATIBLE_GALERKIN_ENERGY_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_REPORT_2026-11-25.md",
    "RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md",
    "RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md",
    "RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md",
))


def calculate():
    x, t = sp.symbols("x t")
    v, V, psi, Z = (sp.Function(name)(x, t) for name in ("v", "V", "psi", "Z"))
    N, Sigma, E, b, R = sp.symbols("N Sigma E b R")
    laplacian = (V * psi.diff(x)).diff(x) / v
    minus_aux = -v * Z - (V * psi.diff(x)).diff(x)
    regulator_current = b * N * v * (Z**2 / 2 + Z * laplacian)
    raw_charge = N * v * (Sigma - E) + regulator_current
    compensated = N * v * (Sigma - E - b * Z**2 / 2)
    off_range_charge = compensated - b * N * Z * minus_aux
    generalized_delta = minus_aux.diff(t) + v * Z.diff(t)
    expected_delta = -(v.diff(t) * Z + (V.diff(t) * psi.diff(x) + V * psi.diff(t, x)).diff(x))

    # Independent finite complement with nonlinear cross terms and full rank.
    s = sp.Symbol("s")
    g1, g2 = (sp.Function(name)(s) for name in ("g1", "g2"))
    equation = sp.Matrix([2*g1 + g2 + s**2 + s*g2, -g1 + 3*g2 + 2*s**2 + g1**2])
    base = {s: 0, g1: 0, g2: 0}
    linear = sp.Matrix([[2, 1], [-1, 3]])
    first = sp.Matrix([0, 0])
    curvature = -linear.inv() * sp.Matrix([2, 4])
    witness = {**base, g1.diff(s): 0, g2.diff(s): 0,
               g1.diff(s, 2): curvature[0], g2.diff(s, 2): curvature[1]}

    return {
        "nonlinear_original_current_keeps_the_off_auxiliary_product": (
            sp.expand(raw_charge - off_range_charge) == 0
            and sp.expand(raw_charge - compensated) != 0
        ),
        "measure_multiplied_auxiliary_variation_keeps_metric_rate_and_source_sign": (
            sp.expand(generalized_delta - expected_delta) == 0
            and sp.expand(minus_aux.diff(t)).has(Z.diff(t))
        ),
        "old_auxiliary_row_convention_for_positive_unit_weighted_probe": (
            sp.expand(minus_aux.subs({Z: (1 - (V * psi.diff(x)).diff(x)) / v})) == -1
            and (compensated - b*N*Z*R).diff(R) == -b*N*Z
        ),
        "kernel_parameter_has_no_first_order_complement_correction": (
            equation.diff(s).subs({**base, g1.diff(s): first[0], g2.diff(s): first[1]})
            == sp.zeros(2, 1)
        ),
        "nonlinear_complement_acceleration_required_by_second_constraint_derivative": (
            equation.diff(s, 2).subs(witness) == sp.zeros(2, 1)
            and curvature != sp.zeros(2, 1)
        ),
    }, {
        "scope": "NONLINEAR_LOCAL_PROJECTED_AND_COMPATIBLE_CONSTRAINT_CHART_AT_TWO_SOBOLEV_TIERS",
        "nonlinear_evolution": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
