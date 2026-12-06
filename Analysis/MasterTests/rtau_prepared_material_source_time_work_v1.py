"""Verify exact split controls and compose the full prepared material work."""

from fractions import Fraction
from pathlib import Path

import sympy as sp

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_PREPARED_MATERIAL_SOURCE_TIME_WORK_V1_REPORT_2026-12-05.md"
PARENT = ordinary.OUT + "rtau_prepared_curvature_tail_rate_v1_20261204/receipt.json"
MOMENTUM = ordinary.OUT + "rtau_prepared_momentum_tail_rate_v1_20261204/receipt.json"
LOW_ORDER = ordinary.OUT + "rtau_prepared_low_order_work_v1_20261204/receipt.json"
CLOCK = ordinary.OUT + "rtau_prepared_clock_source_rate_v1_20261204/receipt.json"
ADVECTION = ordinary.OUT + "rtau_prepared_source_advection_work_v2_20261204/receipt.json"
GEOMETRY = ordinary.OUT + "rtau_prepared_green_geometry_work_v1_20261204/receipt.json"


def exact_rate_controls():
    t, x = sp.symbols("t x")
    s, r, v, j, local, density = (
        sp.Function(name)(t, x) for name in ("s", "r", "v_inverse", "Jo", "R1", "density")
    )
    original = local - v * sp.diff(s, x)
    recomposed = sp.diff(local, t) - sp.diff(v, t) * sp.diff(s, x) - v * sp.diff(s, x, t)
    ordinary = sp.Matrix([r, density])
    reverse = sp.Matrix([[j, 0]])
    reverse_rate = sp.diff(reverse, x, t) * ordinary + sp.diff(reverse, x) * ordinary.diff(t)
    return (
        sp.expand(sp.diff(original, t) - recomposed) == 0
        and reverse_rate == (sp.diff(reverse, x) * ordinary).diff(t)
        and not reverse_rate.has(density)
        and reverse_rate.has(sp.diff(j, x, t))
        and reverse_rate.has(sp.diff(r, t))
    )


def calculate():
    momentum_l2_rate = 128 * Fraction(ordinary.details(MOMENTUM)["adapted_momentum_tail_rate_L2_gain"])
    curvature_l2_rate = Fraction(ordinary.details(PARENT)["curvature_gradient_tail_rate_L2_gain"])
    local_material_map_rate = (
        128 * (10**15)**2 * (2 * 10**8 * 10**5 * 10**6) * (1 + 2 * 10**8 * 10**5)
        + 128 * 10**15 * 16 * 10**8 * 10**10 * 10**6
    )
    material_tangent_rate = 128 * (
        10**4 * (momentum_l2_rate + curvature_l2_rate + 128 * 10**12)
        + 10**70 * (2 * 10**5 + 1)
    )
    reverse_input = 128 * (10**12 + 10**13)
    static_uo = 128 * 10**26 * (10**9 + 10**14 * 10**9)
    rate_uo = 128 * (10**70 * 2 * 10**9 + 2 * 10**4 * 10**40)
    static_reverse = 128 * (10**4 * 10**76 * 10**9 + 10**8 * (10**54 + 10**76 * 10**9))
    rate_reverse = 128 * (
        10**2 * 10**76 * 10**5 + 10**2 * 10**4 * 10**40
        + 10**8 * (10**83 + 10**76 * 10**5 + 10**3 * 10**40)
    )
    flux_rate = 128 * (10**8 * 10**88 + 10**82 * (10**8 + 10**4) + 10**82 * 10**12)
    local_rate = 128 * (
        10**94 + 10**4 * 10**70 + 10**82 * 10**12
        + 10**2 * (10**100 + 10**96 * 10**16) + 10**8 * 10**16
    )
    remaining_source = 16 * (10**117 + 10**8 * 10**93 + 10**2 * 10**108)
    first = Fraction(ordinary.details(ordinary.FIRST)["first_change_mixed_norm_upper"])
    second = Fraction(ordinary.details(LOW_ORDER)["second_change_and_inverse_state_cap"])
    remaining_work = 4 * 10**8 * first * second * 480 * 10**283
    material_sum = (
        10**397
        + Fraction(ordinary.details(CLOCK)["clock_source_partial_time_relative_energy_rate_upper"])
        + Fraction(ordinary.details(ADVECTION)["advection_relative_energy_rate_upper"])
        + Fraction(ordinary.details(GEOMETRY)["geometric_work_upper"])
    )
    return {
        "exact_local_flux_derivative_has_both_reverse_rates_without_density_column": exact_rate_controls(),
        "material_map_and_constraint_tail_derivatives_fit": (
            local_material_map_rate < 10**70 and material_tangent_rate < 10**88
        ),
        "reverse_coefficient_and_weak_ordinary_rate_fit_without_density_rate": (
            reverse_input < 10**16 and static_uo < 10**54 and rate_uo < 10**83
            and static_reverse < 10**96 and rate_reverse < 10**100
        ),
        "remaining_local_and_flux_time_work_fits": (
            flux_rate < 10**108 and local_rate < 10**117
            and remaining_source < 10**120 and remaining_work < 10**397
        ),
        "complete_prepared_material_sum_fits_first_slab_rate": material_sum < 10**399 < 10**401,
    }, {
        "scope": "COMPLETE_PREPARED_TRANSPORTED_MATERIAL_POTENTIAL_WORK",
        "remaining_local_flux_partial_time_work_upper": "1e397",
        "complete_prepared_material_potential_work_upper": "1e399",
        "common_domain_full_work_and_strong_forced_error": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        MOMENTUM, LOW_ORDER, CLOCK, ADVECTION, GEOMETRY,
        ordinary.GATE + "RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md",
        ordinary.GATE + "RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_REPORT_2026-12-01.md",
        ordinary.GATE + "RES001_RTAU_WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_REPORT_2026-12-01.md",
    ))
