"""Exact control of the range order and the kernel-residual identity."""

from fractions import Fraction as Q
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_STRONG_CHART_RATE_GAP_V1_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_chart_error_budget_v1_20261204/receipt.json"


def calculate():
    # Squared gain of D on an integer Fourier mode in the same norm
    # and across a one-order gain in input regularity.
    modes = (1, 8, 64)
    same_order = [n * n for n in modes]
    one_extra_order = [Q(n * n, 1 + n * n) for n in modes]

    # z(k)=(k,k^2) with fixed kernel extraction (x,y)->x.
    # An independent nonlinear constraint row is y-x^2=0.
    k, v, speed = Q(2, 3), Q(7, 4), Q(3, 5)
    actual = (speed, 2 * k * speed)
    predictor = (v, 2 * k * v)
    raw_defect = tuple(p - a for p, a in zip(predictor, actual))
    kernel_defect = v - actual[0]
    lifted_defect = (kernel_defect, 2 * k * kernel_defect)
    return {
        "same_order_symbol_has_no_frequency_independent_bound": (
            same_order == [1, 64, 4096] and 64**2 > 8**2
        ),
        "one_extra_input_derivative_controls_the_same_symbol": (
            all(0 < gain < 1 for gain in one_extra_order)
        ),
        "projected_defect_recovers_the_full_compatible_tangent": (
            raw_defect == lifted_defect and lifted_defect[1] == 2 * k * lifted_defect[0]
        ),
        "dropping_complement_motion_breaks_constraint_tangency": (
            lifted_defect[1] != 0 and -2 * k * kernel_defect != 0
        ),
    }, {
        "scope": "FROZEN_SYMBOL_AND_CURVED_CONSTRAINT_GRAPH_CONTROLS",
        "strong_defect_bound_on_actual_predictor": "OPEN",
        "physical_trajectory_counterexample": "NOT_TESTED",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_PREDICTOR_DEFECT_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md",
    ))
