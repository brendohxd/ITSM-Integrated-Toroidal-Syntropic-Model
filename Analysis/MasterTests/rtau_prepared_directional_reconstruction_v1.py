"""Verify the lower-order trace and finite-shape inverse and secant budget."""

from fractions import Fraction
from pathlib import Path

import sympy as sp

import rtau_mixed_secant_budget_v1 as secant
import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_PREPARED_DIRECTIONAL_RECONSTRUCTION_V1_REPORT_2026-12-05.md"
PARENT = ordinary.OUT + "rtau_mixed_secant_budget_v1_20261205/receipt.json"
HIGH_JOINT = ordinary.GATE + "RES001_RTAU_PREPARED_HIGH_JOINT_CAP_V1_REPORT_2026-12-04.md"


def block_control():
    a, c, r, g, displaced = sp.symbols("a c r g displaced", nonzero=True)
    correction = sp.Matrix([r / a, g - c * r / a])
    triangular = sp.Matrix([[a, 0], [c, 1]])
    target = sp.Matrix([r, g])
    displaced_block = sp.Matrix([[a, displaced], [c, 1]])
    return (
        (triangular * correction - target).applyfunc(sp.simplify) == sp.zeros(2, 1)
        and sp.simplify((displaced_block * correction - target)[0]) != 0
    )


def calculate():
    radius = Fraction("1e-310")
    trace_inverse = 145_000_000
    finite_columns = 2 * 10**5 * 450_000
    finite_trace = 20
    anchor_inverse = trace_inverse + finite_columns * (1 + finite_trace * trace_inverse)
    inverse_cap = 10**21
    constraint_hessian = 10**121
    neumann_ratio = inverse_cap * constraint_hessian * 2 * radius
    graph_hessian = 2 * inverse_cap * constraint_hessian * 2**2

    weak_projection = 64 * 10**61
    predictor = 10**3
    ambient = weak_projection * (16 * 10**530) * 2**2 * predictor
    reconstruction = weak_projection * (2 * 10**300) * graph_hessian * predictor
    secant_cap = 10**598
    forward = Fraction(ordinary.details(secant.OVERLAP)["prepared_forward_cap"])
    duration = Fraction(ordinary.details(secant.STATIC)["static_predictor_segment_endpoint"])
    differentiated = Fraction(ordinary.details(secant.DERIVATIVE)["integral_upper_cap"])

    return {
        "anchor_block_solve_and_displaced_rejection": block_control(),
        "anchor_lower_inverse_below_1e21": 0 < anchor_inverse < inverse_cap,
        "displaced_inverse_via_neumann": (
            neumann_ratio == Fraction("2e-168")
            and inverse_cap / (1 - neumann_ratio) < 2 * inverse_cap
        ),
        "graph_curvature_by_twice_differentiating_constraints": (
            secant.graph_chain_control() and graph_hessian == 8 * 10**142
        ),
        "reconstruction_no_longer_dominates_the_secant_majorant": (
            0 < reconstruction < 10**511 < ambient and ambient + reconstruction < secant_cap
        ),
        "conditional_work_budgets_keep_distinct_forcing": (
            secant_cap * forward * duration == 10**341 and forward * differentiated == 10**110
        ),
    }, {
        "scope": "PREPARED_LOWER_JOINT_INVERSE_AND_DISPLACED_GRAPH_CURVATURE",
        "anchor_joint_inverse_upper": "1e21",
        "displaced_joint_inverse_upper": "2e21",
        "graph_hessian_upper": "8e142",
        "projected_reconstruction_secant_upper": "1e511",
        "weak_secant_relative_to_kernel_error_upper": "1e598",
        "hypothetical_mixed_secant_rate_times_segment": "1e341",
        "hypothetical_mixed_differentiated_defect_integral": "1e110",
        "first_chart_transition_and_strong_error": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (HIGH_JOINT,))
