"""Separate exact transport and mean-width checks."""

from fractions import Fraction as Q
from pathlib import Path
import json

import sympy as s

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FIXED_BALL_CLOCK_EXIT_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_fixed_ball_clock_exit_v1_20261201/receipt.json"


def calculate():
    x, t = s.symbols("x t", real=True)
    rho = 1 + s.cos(x) / 6
    # Manufacture a kinematic field with a nonconstant velocity and
    # nonzero shift work. Integrate the transported scalar mean directly.
    clock = s.sin(x) + t * (s.Rational(1, 5) + s.cos(x) / 10)
    shift = s.Rational(1, 10)
    proper = s.diff(clock, t) - shift * s.diff(clock, x)

    def mean(value):
        return s.integrate(s.expand(value), (x, 0, 2 * s.pi)) / (2 * s.pi)

    actual = s.diff(mean(rho * clock), t)
    flux = mean(rho * shift * s.diff(clock, x))
    details = json.loads((ROOT / PARENT).read_bytes())["details"]
    lower = Q(details["original_weighted_clock_mean_rate_strict_lower"])
    width = Q(details["original_weighted_clock_mean_displacement_upper"])
    upper = Q(details["residence_upper_from_exact_prepared_root"])
    return {
        "transported_weight_and_full_shift_reproduce_original_scalar_mean_rate": (
            mean(rho) == 1 and actual == mean(rho * proper) + flux
            and flux.subs(t, 0) != 0 and actual != mean(s.diff(clock, t))
        ),
        "integrated_positive_rate_exhausts_width_before_target": (
            lower * upper == width and lower / 20 > width and upper < Q(1, 20)
        ),
        "result_is_scoped_to_fixed_chart_and_preserves_physical_hold": (
            details["scope"] == "UPPER_RESIDENCE_BOUND_IN_CURRENT_FIXED_CERTIFIED_CHART_ONLY"
            and details["physical_time_window_and_coupling_error"] == "OPEN"
        ),
    }, {"scope": "EXACT_WEIGHTED_CLOCK_RATE_AND_FIXED_BALL_EXIT_COMPARISON"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
