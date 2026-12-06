"""Check the prepared canonical curvature-tail rate and energy contribution."""

from fractions import Fraction
from pathlib import Path

import sympy as sp

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_PREPARED_CURVATURE_TAIL_RATE_V1_REPORT_2026-12-04.md"
PARENT = ordinary.OUT + "rtau_prepared_momentum_tail_rate_v1_20261204/receipt.json"
LOW_ORDER = ordinary.OUT + "rtau_prepared_low_order_work_v1_20261204/receipt.json"
PRIMITIVE = ordinary.OUT + "rtau_prepared_primitive_gains_v1_20261204/receipt.json"


def canonical_controls():
    n, dn, c, dc, cq, dq, cd, tau = sp.symbols("N dN C dC Cq dq Cd tau", nonzero=True)
    raw_tail = tau * ((dn*c + n*dc) - (dn*c + n*cq*dq)) / (n*cd*tau)
    normalized_tail = tau * (dc - cq*dq) / (cd*tau)

    h, p, p0, dh, dp, dp0, dl0, t = sp.symbols("H pi P0 dH dpi dP0 dL0 t", nonzero=True)
    energy = t*dl0 - (p + t*dp - p0 - t*dp0)**2 / (2*(h+t*dh))
    u = (p-p0)/h
    differential = dl0 - u*dp + u*dp0 + u**2*dh/2
    return (sp.simplify(raw_tail - normalized_tail) == 0
            and sp.simplify(energy.diff(t).subs(t, 0) - differential) == 0)


def calculate():
    rho_and_auxiliary = 2 * 10**32
    energy_rate = 128 * (10**41 + 4 * 10**8 * 10**45 + 10**31 * (10**12 + 10**10))
    density_rate = rho_and_auxiliary + energy_rate

    envelope = 10**8
    radius_inverse = 10**5
    first_partial = 2 * envelope * radius_inverse
    second_partial = 16 * envelope * radius_inverse**2
    background_rate = 10**6
    inverse = 10**15
    velocity_rate = 16 * inverse * (background_rate + first_partial * background_rate * (1 + 10**4))
    local_rate = 128 * (second_partial * background_rate * (1 + 10**4)**2
                        + first_partial * velocity_rate * (1 + 10**4))

    weak_rates = 128 * (10**12 + 10**13)
    differentiated_current = 128 * (2 * 10**70 + 10**21 * weak_rates + 10**4 * 10**58)
    original_mean = 128 * (10**40 + 10**5 * weak_rates)
    flux_rate = 2 * differentiated_current + original_mean
    trace_rate = 128 * (4 * 10**76 + 10**40 * (10**5 + 1) + 10**5 * weak_rates)
    primitive = ordinary.details(PRIMITIVE)

    second = Fraction(ordinary.details(LOW_ORDER)["second_change_and_inverse_state_cap"])
    first = Fraction(ordinary.details(ordinary.FIRST)["first_change_mixed_norm_upper"])
    source = 16 * 10**2 * 10**8 * 10**81 * 10**163
    work = 4 * 10**8 * first * second * 480 * 10**257
    return {
        "normalization_preserves_raw_trace_tail_and_canonical_energy_differential": canonical_controls(),
        "original_conserved_density_and_auxiliary_rates_land_in_weak_space": density_rate < 10**58,
        "moving_local_legendre_coefficients_fit_prepared_rate_budget": (
            velocity_rate < 10**41 and local_rate < 10**70
        ),
        "original_mean_and_differentiated_trace_ratio_retained": (
            primitive["raw_local_coefficient_caps"]["trace"] < 4
            and 0 < original_mean < flux_rate < 10**76 and trace_rate < 10**81
        ),
        "isolated_curvature_tail_fits_weighted_mixed_work": source < 10**257 and work < 10**371,
    }, {
        "scope": "PREPARED_ORIGINAL_CURVATURE_GRADIENT_TAIL_TIME_WORK_ONLY",
        "native_density_rate_Hminus1_gain": "1e58",
        "curvature_gradient_tail_rate_L2_gain": "1e81",
        "isolated_curvature_tail_time_work_relative_rate": "1e371",
        "remaining_local_flux_rates_and_chart_transition": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        LOW_ORDER, PRIMITIVE,
        *(ordinary.GATE + f"RES001_{name}.md" for name in (
            "RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30",
            "R4C1_RTAU_CLOCK_FLUX_V1_REPORT_2026-11-01",
            "RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01",
            "RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30",
        )),
    ))
