"""Enclose the chart-composed secant on the original predictor direction."""

from fractions import Fraction
from pathlib import Path

import sympy as sp

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_MIXED_SECANT_BUDGET_V1_REPORT_2026-12-05.md"
PARENT = ordinary.OUT + "rtau_higher_ordinary_forcing_budget_v1_20261205/receipt.json"
OVERLAP = ordinary.OUT + "rtau_prepared_forcing_overlap_v1_20261205/receipt.json"
DERIVATIVE = ordinary.OUT + "rtau_direct_reference_defect_v1_20261204/receipt.json"
STATIC = ordinary.OUT + "rtau_higher_static_predictor_v1_20261204/receipt.json"


def graph_chain_control():
    k, a, b, c, d = sp.symbols("k a b c d")
    trace_shape = k + a*k**2
    ambient_rate = b*trace_shape + c*trace_shape**2
    projected = d*ambient_rate
    rate_at_trace_z = b + 2*c*trace_shape
    action_term = d*2*c*trace_shape.diff(k)**2
    constraint_term = d*rate_at_trace_z*trace_shape.diff(k, 2)
    return (
        sp.expand(projected.diff(k, 2) - action_term - constraint_term) == 0
        and sp.expand(projected.diff(k, 2) - action_term) != 0
    )


def calculate():
    source_radius = Fraction("1e-310")
    analytic_radius = Fraction("1e-230")
    action_envelope = 10**70
    action_derivative = 2 * 10**300
    action_hessian = 16 * action_envelope / analytic_radius**2
    graph_derivative = 2
    graph_hessian = 8 * 10**291
    projection = 64 * 10**61
    first_limb = projection * action_hessian * graph_derivative**2
    second_limb = projection * action_derivative * graph_hessian
    kernel_direction = 10**3
    weak_secant = (first_limb + second_limb) * kernel_direction

    forward = Fraction(ordinary.details(OVERLAP)["prepared_forward_cap"])
    duration = Fraction(ordinary.details(STATIC)["static_predictor_segment_endpoint"])
    derivative_integral = Fraction(ordinary.details(DERIVATIVE)["integral_upper_cap"])
    mixed_secant_cap = 10**659 * forward
    return {
        "composition_includes_constraint_graph_curvature_term": graph_chain_control(),
        "kernel_interpolation_stays_inside_supplied_trace_analytic_domain": (
            2 * source_radius < analytic_radius / 2 and action_hessian < 10**532
        ),
        "fixed_coordinate_mixed_secant_has_lower_strong_source_input": (
            0 < first_limb < second_limb and weak_secant < 10**659
        ),
        "favorable_prepared_gain_still_leaves_large_separate_work_envelopes": (
            mixed_secant_cap * duration == 10**402 and forward * derivative_integral == 10**110
            and mixed_secant_cap * Fraction("1e-803") == 1
        ),
    }, {
        "scope": "LOWER_STRONG_KERNEL_TO_WEAK_SECANT_AND_CONDITIONAL_WORK_BUDGET",
        "weak_secant_relative_to_kernel_error_upper": "1e659",
        "hypothetical_mixed_secant_rate_times_segment": "1e402",
        "hypothetical_mixed_differentiated_defect_integral": "1e110",
        "common_domain_uniform_work_and_strong_error": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        OVERLAP, DERIVATIVE, STATIC,
        *(ordinary.GATE + f"RES001_RTAU_{name}.md" for name in (
            "JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01",
            "PREDICTOR_DEFECT_V1_REPORT_2026-12-01",
            "DIRECT_REFERENCE_DEFECT_V1_REPORT_2026-12-04",
            "COUPLED_ERROR_BOOTSTRAP_V1_REPORT_2026-12-04",
        )),
    ))
