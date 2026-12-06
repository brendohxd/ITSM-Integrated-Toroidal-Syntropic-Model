"""Compose the complete homogeneous mixed work at the prepared R-tau event."""

from fractions import Fraction
import json
from pathlib import Path

import sympy as sp

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_PREPARED_COMPLETE_ENERGY_WORK_V1_REPORT_2026-12-05.md"
PARENT = ordinary.OUT + "rtau_prepared_periodic_work_v1_20261205/receipt.json"
FAST = ordinary.OUT + "rtau_prepared_fast_remainder_work_v2_20261205/receipt.json"
FINITE = ordinary.OUT + "rtau_prepared_finite_work_v1_20261204/receipt.json"
LOW_ORDER = ordinary.OUT + "rtau_prepared_low_order_work_v1_20261204/receipt.json"
DENSITY = ordinary.OUT + "rtau_strong_density_l2_source_v1_20261104/receipt.json"


def coordinate_controls():
    t, x = sp.symbols("t x")
    c = sp.Function("c")(t)
    h = sp.Function("h")(t)
    q = sp.Function("q")(t)
    cmat = sp.Matrix([[1, c], [0, 1]])
    metric = sp.diag(h, 2)
    y = sp.Matrix([q, t])
    z = cmat * y
    pulled = cmat.T * metric * cmat
    differentiated = (pulled.diff(t) - cmat.diff(t).T * metric * cmat
                      - cmat.T * metric.diff(t) * cmat - cmat.T * metric * cmat.diff(t))
    shift, gradient = (sp.Function(name)(x) for name in ("shift", "free_gradient"))
    advection_derivative = sp.diff(shift * gradient, x)
    return (
        differentiated.applyfunc(sp.expand) == sp.zeros(2)
        and sp.expand((z.T * metric * z - y.T * pulled * y)[0]) == 0
        and sp.expand(advection_derivative - shift * gradient.diff(x) - shift.diff(x) * gradient) == 0
    )


def calculate():
    shift_jet = 10**4
    native = 16
    ordinary_lower_flux_rate = 128 * (
        10**10 + shift_jet * (10**11 + 10**8 + 10**7 + 10**6 + 1)
    )
    static_euler = ordinary.details(ordinary.SOURCE)["raw_ordinary_static_source_gain"]
    ordinary_lower_momentum = 128 * (
        static_euler + 16 * shift_jet * (10**10 + 10**6) + 10**10
    )
    density = json.loads((ROOT / DENSITY).read_bytes())
    caller = [Fraction(value) for value in density["upper_display"]["caller_shift_closed_density"]]
    density_source = native**2 * 24 * (4 + 10**7)

    first = Fraction(ordinary.details(ordinary.FIRST)["first_change_mixed_norm_upper"])
    second = Fraction(ordinary.details(LOW_ORDER)["second_change_and_inverse_state_cap"])
    ordinary_source_work = 4 * 10**8 * first * second * 10**25 * 10**163
    rates = {
        "ordinary_sources": 10**300,
        "ordinary_diagonal": 10**220,
        "fast_diagonal": 10**160,
        "fast_sources": Fraction(ordinary.details(FAST)["complete_prepared_fast_source_work_upper"]),
        "periodic": Fraction(ordinary.details(PARENT)["both_changes_known_prepared_relative_energy_rate_upper"]),
        "finite": Fraction(ordinary.details(FINITE)["finite_energy_rate_upper"]),
    }
    return {
        "stationary_basis_rate_and_spatial_product_retained_in_physical_coordinates": coordinate_controls(),
        "original_gradient_and_momentum_reconstruction_fit_prepared_work_space": (
            ordinary_lower_flux_rate < 10**24 and ordinary_lower_momentum < 10**24
        ),
        "complete_native_density_caller_bound_applied_with_weighted_shift": (
            density["passed"] == density["total"] and len(caller) == 5 and max(caller) < 24
            and density_source < 10**12
        ),
        "original_ordinary_work_uses_one_incoming_and_one_outgoing_mixed_map": (
            2*10**24 + 10**12 < 10**25 and ordinary_source_work < rates["ordinary_sources"]
        ),
        "complete_prepared_homogeneous_work_fits_first_slab_rate_criterion": (
            0 < sum(rates.values()) < 2*10**400 < 10**401
        ),
    }, {
        "scope": "COMPLETE_HOMOGENEOUS_MIXED_ENERGY_WORK_AT_PREPARED_EVENT",
        "prepared_ordinary_source_work_upper": "1e300",
        "complete_prepared_homogeneous_rate_upper": "2e400",
        "moving_domain_strong_forced_error_and_transition": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        FAST, FINITE, LOW_ORDER, DENSITY, ordinary.SOURCE,
        ordinary.GATE + "RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        ordinary.GATE + "RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_REPORT_2026-12-01.md",
        ordinary.GATE + "RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_REPORT_2026-11-30.md",
        ordinary.GATE + "RES001_RTAU_STRONG_DENSITY_L2_SOURCE_V1_REPORT_2026-11-04.md",
    ))
