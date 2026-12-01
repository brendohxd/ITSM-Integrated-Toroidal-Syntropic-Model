"""Exact controls for the adapted modulus and original weighted means."""

import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_MIXED_FINITE_PARTNER_ENERGY_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_mixed_finite_partner_energy_v1_20261201/receipt.json"


def calculate():
    w = s.diag(1, 1, 2)
    r = w.inv()
    h = [
        s.Matrix([[2, 0, 1], [0, 3, 0], [1, 0, 2]]),
        s.Matrix([[3, 1, 0], [1, 2, 1], [0, 1, 3]]),
    ]
    h_delta = [
        s.Matrix([[2, 0, 0], [0, 0, 1], [0, 1, 0]]),
        s.Matrix([[1, 0, 1], [0, -1, 0], [1, 0, 2]]),
    ]
    b = [s.Matrix([1, 3, 5]), s.Matrix([4, -2, 3])]
    b_delta = [s.Matrix([2, 4, -1]), s.Matrix([2, -3, 7])]
    inverse = [matrix.inv() for matrix in h]
    normalizer = (inverse[0] + inverse[1]).inv()
    constant = normalizer * sum((k * r * rate for k, rate in zip(inverse, b)), s.zeros(3, 1))
    slopes = [k * (constant - r * rate) for k, rate in zip(inverse, b)]
    constant_delta = normalizer * sum((
        k * (r * rate_delta + metric_delta * slope)
        for k, rate_delta, metric_delta, slope in zip(inverse, b_delta, h_delta, slopes)
    ), s.zeros(3, 1))
    slopes_delta = [
        k * (constant_delta - r * rate_delta - metric_delta * slope)
        for k, rate_delta, metric_delta, slope in zip(inverse, b_delta, h_delta, slopes)
    ]
    actual_moduli = [
        rate_delta + w * (metric_delta * slope + metric * slope_delta)
        for rate_delta, metric_delta, slope, metric, slope_delta
        in zip(b_delta, h_delta, slopes, h, slopes_delta)
    ]

    x = s.symbols("x", real=True)

    def average(function):
        return s.integrate(s.expand_trig(function), (x, 0, 2 * s.pi)) / (2 * s.pi)

    omega, local, flux = 1 + s.cos(x) / 4, s.cos(x)**2, s.sin(x)
    raw_euler_mean = average(omega * (local - s.diff(flux, x)))
    by_weight = average(omega * local) + average(s.diff(omega, x) * flux)
    jacobian_weight = 1 + s.cos(x) / 5
    clock_rate = s.cos(x) + s.sin(x) / 3
    details = json.loads((ROOT / PARENT).read_bytes())["details"]
    return {
        "nonconformal_metric_and_shift_variations_give_same_spatially_constant_modulus_rate": (
            slopes[0] + slopes[1] == slopes_delta[0] + slopes_delta[1] == s.zeros(3, 1)
            and actual_moduli == [w * constant_delta] * 2
            and any(metric_delta * slope != s.zeros(3, 1) for metric_delta, slope in zip(h_delta, slopes))
        ),
        "differentiated_weighted_euler_mean_includes_nonzero_flux_pairing": (
            raw_euler_mean == by_weight and raw_euler_mean != average(omega * local)
        ),
        "original_clock_mean_rate_differs_from_unweighted_adapted_rate": (
            average(jacobian_weight * clock_rate) == s.Rational(1, 10)
            and average(clock_rate) == 0
        ),
        "energy_certificate_is_conditional_and_excludes_an_unknown_gauge_driver": (
            details["extended_energy_relative_rate_upper"] == "1e28202"
            and details["nonautonomous_gauge_source_included"] is False
            and details["higher_cutoff_recovery_residence_and_coupling_error"] == "OPEN"
        ),
    }, {"scope": "NONCONFORMAL_MODULUS_AND_WEIGHTED_EULER_CLOCK_MEAN_RATE_CONTROLS"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
