"""Check the weighted momentum tail rate and its prepared work contribution."""

from fractions import Fraction
from pathlib import Path

import sympy as sp

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_PREPARED_MOMENTUM_TAIL_RATE_V1_REPORT_2026-12-04.md"
PARENT = ordinary.OUT + "rtau_prepared_clock_source_rate_v1_20261204/receipt.json"
LOW_ORDER = ordinary.OUT + "rtau_prepared_low_order_work_v1_20261204/receipt.json"
FINITE = ordinary.OUT + "rtau_prepared_finite_work_v1_20261204/receipt.json"
SHIFT = ordinary.OUT + "rtau_prepared_weighted_shift_gain_v1_20261204/receipt.json"
LOCAL = ordinary.OUT + "rtau_prepared_local_euler_gain_v1_20261204/receipt.json"


def weighted_mean_rate_control():
    t = sp.symbols("t")
    weights = (sp.diag(2, 1), sp.diag(1, 3))
    inverse_metric = (sp.Matrix([[2+t, 1], [1, 3]]), sp.diag(1, 2-t))
    y = (sp.Matrix([1+t, 2]), sp.Matrix([2, 1-t]))
    finite = sp.Matrix([3+t, 1-t])

    def mean(items):
        return (weights[0] * items[0] + weights[1] * items[1]) / 2

    normalizer = mean(inverse_metric).inv()
    shifted_mean = finite - mean(tuple(u * r for u, r in zip(inverse_metric, y)))
    outputs = tuple(u * (r + normalizer * shifted_mean) for u, r in zip(inverse_metric, y))
    rates = tuple(r.diff(t).subs(t, 0) for r in outputs)
    h = normalizer.subs(t, 0)
    h_t = -h * mean(tuple(u.diff(t) for u in inverse_metric)) * h
    return (mean(rates) == finite.diff(t)
            and (normalizer.diff(t).subs(t, 0) - h_t).applyfunc(sp.simplify) == sp.zeros(2))


def calculate():
    finite = ordinary.details(FINITE)
    shift = ordinary.details(SHIFT)
    values = shift["raw_material_value_then_spatial_derivative_caps"]
    material = sum(pair[0] for pair in values.values())
    gauge_input = 16 * 128 * (material + 10) + 1
    native_shift = 256 * (1 + 2 * shift["adapted_meanzero_shift_H1_gain"] * gauge_input)
    coordinate = 128 * (128 * material + native_shift * (
        finite["raw_coordinate_velocity_shift_cap"] + finite["raw_coordinate_velocity_shift_gradient_cap"]
    ))
    local = ordinary.details(LOCAL)["value_then_spatial_derivative_caps"]
    euler = 128 * sum(
        128 * sum(local[row][slot][0] for slot in ("canonical_momentum", "configuration", "gradient"))
        + native_shift * sum(local[row][slot][0] for slot in ("shift", "shift_gradient"))
        for row in ("local_euler", "ordinary_flux")
    )
    force = 100 * (8 * 10**13)**2
    clock = 128 * (4 * 10**4 * (2 * 10**4 * force + 10**7) + 16 * 10**12)
    current = 128 * 10**4 * (10**45 + 10**13 + 10**12 + 10**10 + 1)
    lie_current = 128 * 10**4 * (10**12 + 1)
    tail = (10**12 * (10**5 + 1 + 10**4)
            + 39 * (lie_current + 2 * 10**52)
            + 9 * (10**12 + 2 * 10**12 + 10**4 * 10**13))

    second = Fraction(ordinary.details(LOW_ORDER)["second_change_and_inverse_state_cap"])
    first = Fraction(ordinary.details(ordinary.FIRST)["first_change_mixed_norm_upper"])
    source = 16 * 10**2 * 10**6 * 10**57
    work = 4 * 10**8 * first * second * 480 * 10**230
    return {
        "momentum_rates_keep_actual_weighted_Euler_mean": (
            weighted_mean_rate_control() and finite["finite_output_rate_gain"] < 10**12
        ),
        "original_weak_ordinary_and_clock_rates_enclosed": (
            coordinate < 10**12 and euler < 10**13 and force < 10**31 and clock < 10**45
        ),
        "differentiated_momentum_primitive_fits_with_original_finite_terms": (
            current < 10**52 and tail < 10**54 and 128 * tail < 10**57
        ),
        "isolated_momentum_tail_rate_fits_weighted_Green_work": source < 10**67 and work < 10**344,
    }, {
        "scope": "PREPARED_ORIGINAL_WEIGHTED_MOMENTUM_TAIL_TIME_WORK_ONLY",
        "adapted_momentum_tail_rate_L2_gain": "1e54",
        "isolated_momentum_tail_time_work_relative_rate": "1e344",
        "curvature_tail_and_remaining_time_work": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        LOW_ORDER, FINITE, SHIFT, LOCAL,
        ordinary.GATE + "RES001_RTAU_PHYSICAL_TANGENT_RATE_LIFT_V1_REPORT_2026-12-01.md",
        ordinary.GATE + "RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md",
    ))
