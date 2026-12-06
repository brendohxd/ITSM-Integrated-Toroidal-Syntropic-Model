"""Quantify the higher ordinary forcing on the registered predictor."""

from fractions import Fraction
from pathlib import Path

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_HIGHER_ORDINARY_FORCING_BUDGET_V1_REPORT_2026-12-05.md"
PARENT = ordinary.OUT + "rtau_prepared_forcing_overlap_v1_20261205/receipt.json"
STATIC = ordinary.OUT + "rtau_higher_static_predictor_v1_20261204/receipt.json"
DEFECT = ordinary.OUT + "rtau_ordinary_defect_order_v1_20261204/receipt.json"


def calculate():
    outer, inner = Fraction("1e-60"), Fraction("1e-280")
    active_interval = Fraction(ordinary.details(STATIC)["static_predictor_segment_endpoint"])
    kernel = 10**3 * active_interval
    proper_map_high = 10**6 * 10**4 * (8 * 10**48)**3 * (1 + 10**17)**3
    basic_drift = 2 * 10**41 * inner / outer
    proper_first_jet_drift = 32 * 10**103 * (1 + 10**6) * basic_drift
    force_first_partial = 10**6 * 100 * (8 * 10**13)**4 * (1 + 10**6)**3
    force_second_partial = 10**6 * 100 * (8 * 10**13)**5 * (1 + 10**6)**3
    proper_gradient = 48 * 10**98 * (10**6 + 1)
    high_output = 128 * (10**106 * 10**6 + 10**20 * 10**84 + 10**98)

    derivative = 4 * 10**116 / inner
    finite_projection = 1 + 9 * 10**10 * 10**50
    work_map = 10**20
    integrated_from_caps = 10**3 * work_map * 10**397 * finite_projection * active_interval**2
    return {
        "registered_predictor_lies_inside_inner_analytic_disk": (
            2 * kernel < inner / 2 and proper_map_high < 10**208
            and 2 * 10**208 * inner / outer < Fraction("1e-11")
        ),
        "local_implicit_first_jet_drift_is_smaller_than_high_norm_drift": (
            proper_first_jet_drift < Fraction("1e-68")
        ),
        "higher_original_rate_rows_preserve_required_derivative_orders": (
            force_first_partial < 10**84 and force_second_partial < 10**98
            and proper_gradient < 10**106 and high_output < 10**116
        ),
        "finite_corrected_ordinary_defect_retains_quadratic_integral": (
            derivative < 10**397 and 0 < integrated_from_caps < Fraction("1e-320")
        ),
    }, {
        "scope": "INTEGRATED_HIGHER_ORDINARY_FORCING_ON_REGISTERED_PREDICTOR",
        "inner_complex_supplied_trace_radius": "1e-280",
        "ordinary_and_weak_action_rate_derivative_cap": "1e397",
        "integrated_higher_ordinary_forcing_in_work_norm_upper": "1e-320",
        "mixed_secant_propagation_and_first_transition": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        STATIC, DEFECT,
        *(ordinary.GATE + f"RES001_RTAU_{name}.md" for name in (
            "HIGHER_STATIC_PREDICTOR_V1_REPORT_2026-12-04",
            "ORDINARY_DEFECT_ORDER_V1_REPORT_2026-12-04",
            "PREDICTOR_DEFECT_V1_REPORT_2026-12-01",
            "UNIFORM_FAST_BACKGROUND_RATE_V1_REPORT_2026-12-01",
            "DIRECT_REFERENCE_DEFECT_V1_REPORT_2026-12-04",
            "COUPLED_ERROR_BOOTSTRAP_V1_REPORT_2026-12-04",
        )),
    ))
