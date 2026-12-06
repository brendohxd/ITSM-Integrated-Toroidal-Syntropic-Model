"""Check the registered rate's anchor split and the original reconstruction formulas."""

from fractions import Fraction as Q
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run
from rtau_predictor_defect_v1 import details


SOURCE = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
REPORT = GATE + "RES001_RTAU_DIRECTIONAL_WORK_SPLIT_V1_REPORT_2026-12-06.md"
PARENT = OUT + "rtau_prepared_directional_reconstruction_v1_20261205/receipt.json"
OVERLAP = OUT + "rtau_prepared_forcing_overlap_v1_20261205/receipt.json"
STATIC = OUT + "rtau_higher_static_predictor_v1_20261204/receipt.json"


def quotient_control():
    s, t = sp.symbols("s t")
    numerator = sp.Function("n")(s, t)
    denominator = sp.Function("i")(s, t)
    lapse = numerator / denominator
    mixed = (
        (numerator.diff(s, t) - lapse * denominator.diff(s, t))
        - lapse.diff(s) * denominator.diff(t)
        - lapse.diff(t) * denominator.diff(s)
    ) / denominator
    return (
        sp.simplify(lapse.diff(s, t) - mixed) == 0
        and sp.simplify(lapse.diff(s, t) - mixed - lapse.diff(s) * denominator.diff(t) / denominator) != 0
    )


def weighted_shift_control():
    s, t = sp.symbols("s t")
    h = [2 + s + 3*t + s*t, 3 + 2*s - t + 2*s*t]
    b = [1 + 2*s - 4*t + 3*s*t, 2 + s + 3*t - 2*s*t]
    inv = [1 / item for item in h]
    d = sum(k * item for k, item in zip(inv, b)) / sum(inv)
    gradient = [(d - item) / metric for item, metric in zip(b, h)]
    source = [
        item.diff(s, t) + metric.diff(s, t) * grad
        + metric.diff(s) * grad.diff(t) + metric.diff(t) * grad.diff(s)
        for item, metric, grad in zip(b, h, gradient)
    ]
    d_mixed = sum(k * item for k, item in zip(inv, source)) / sum(inv)
    rebuilt = [k * (d_mixed - item) for k, item in zip(inv, source)]
    return (
        sp.simplify(sum(rebuilt)) == 0
        and all(sp.simplify(grad.diff(s, t) - row) == 0 for grad, row in zip(gradient, rebuilt))
        and d_mixed.subs({s: 0, t: 0}) != 0
    )


def calculate():
    prev = details(PARENT)
    radius = Q("1e-310")
    disk = Q("1e-230")
    action_hessian = 16 * 10**530
    action_third = Q(10**70) / (disk / 8)**3
    graph_hessian = Q(prev["graph_hessian_upper"])
    projection = 64 * 10**61
    speed = 10**3
    # Difference of ambient Hessians, plus the two differences of first graph jets.
    drift = projection * speed * (
        4 * action_third * 2 * radius + 3 * action_hessian * graph_hessian * radius
    )
    reconstruction = Q(prev["projected_reconstruction_secant_upper"])
    anchor_remainder = drift + reconstruction
    duration = Q(details(STATIC)["static_predictor_segment_endpoint"])
    forward = Q(details(OVERLAP)["prepared_forward_cap"])
    secant = Q(prev["weak_secant_relative_to_kernel_error_upper"])
    varying_defect = secant * speed * duration**2 / 2
    affine_initial = 2 * 10**300 * projection * speed * duration

    return {
        "lapse_mixed_quotient_and_omitted_drift_rejection": quotient_control(),
        "weighted_periodic_shift_retains_finite_mixed_modulus": weighted_shift_control(),
        "three_direction_cauchy_polydisk_is_inside_rate_domain": (
            2 * radius + 3 * disk / 8 < disk and action_third == 512 * 10**760
        ),
        "anchor_ambient_hessian_split_has_controlled_weak_remainder": 0 < anchor_remainder < 10**520,
        "affine_defect_keeps_anchor_and_varying_parts": (
            varying_defect == Q("5e-202") and Q("1e-35") < affine_initial < Q("1e-34")
        ),
        "conditional_work_comparison_is_still_insufficient": (
            10**520 * forward * duration == 10**263
            and forward * varying_defect == Q("5e-58")
            and forward * (affine_initial + varying_defect) > 1
        ),
    }, {
        "scope": "ORIGINAL_RATE_ANCHOR_SPLIT_AND_RECONSTRUCTION_MIXED_DERIVATIVE",
        "weak_secant_remainder_after_anchor_hessian_upper": "1e520",
        "conditional_remainder_rate_times_segment_upper": "1e263",
        "weak_affine_defect_nonconstant_derivative_integral_upper": "5e-202",
        "conditional_forward_nonconstant_defect_integral_upper": "5e-58",
        "actual_anchor_mixed_action_contraction_in_work_norm": "OPEN",
        "compatible_differentiated_forcing_lift": "OPEN",
        "first_chart_transition": "NOT_CERTIFIED",
    }


if __name__ == "__main__":
    run(calculate, SOURCE, REPORT, PARENT, (
        OVERLAP, STATIC,
        GATE + "RES001_RTAU_DIRECTIONAL_WORK_V1_CONTRACT_2026-12-06.md",
        GATE + "RES001_RTAU_RECONSTRUCTED_SOURCE_DIFFERENCE_V1_REPORT_2026-12-04.md",
    ))
