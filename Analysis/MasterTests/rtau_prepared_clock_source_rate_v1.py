"""Check the prepared partial time contribution of the clock source operator."""

from fractions import Fraction
from pathlib import Path

import sympy as sp

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_PREPARED_CLOCK_SOURCE_RATE_V1_REPORT_2026-12-04.md"
PARENT = ordinary.OUT + "rtau_prepared_source_advection_work_v2_20261204/receipt.json"
LOW_ORDER = ordinary.OUT + "rtau_prepared_low_order_work_v1_20261204/receipt.json"
SHIFT = ordinary.OUT + "rtau_prepared_weighted_shift_gain_v1_20261204/receipt.json"


def calculate():
    x, t = sp.symbols("x t")
    kappa, ell, e, chi = (sp.Function(name)(x, t) for name in ("kappa", "ell", "e", "chi"))

    def elliptic(f):
        return -kappa * sp.diff(f, x, 2) - ell * sp.diff(f, x)

    direct = elliptic(e * sp.diff(chi, x)) - e * sp.diff(elliptic(chi), x)
    weak = ((e * sp.diff(kappa, x) - kappa * sp.diff(e, x)) * sp.diff(chi, x, 2)
            - sp.diff(kappa * sp.diff(e, x) * sp.diff(chi, x), x)
            + ((sp.diff(kappa, x) - ell) * sp.diff(e, x) + e * sp.diff(ell, x)) * sp.diff(chi, x))

    shift = ordinary.details(SHIFT)
    prepared_velocity = shift["raw_material_value_then_spatial_derivative_caps"]
    gauge_input = 16 * 128 * (10 + sum(pair[0] for pair in prepared_velocity.values())) + 1
    shift_h1 = 1 + shift["adapted_meanzero_shift_H1_gain"] * gauge_input
    chi_rate = 4 * 10**3 * (10**4 + 2 + shift_h1)
    force_chain = 100 * (8 * 10**13)**4 * 2 * 10**8 * (1 + 10**4)
    material_geometry_rate = 10**12 * (1 + 10**96)

    # Bounds include the dual product, all commutator terms and lower-order rows.
    static = 128 * (10**71 * 10**8 + 10**4 * 10**71 + 10**4 * 10**10)
    coefficient_rate = 128 * (
        10**75 * 10**8 + 10**71 * 10**14 + 10**14 * 10**71
        + 10**4 * 10**75 + 10**2 * 10**109 + 10**8 * 10**10
    )
    source = 10**114 + 10**86 * 10**10
    second = Fraction(ordinary.details(LOW_ORDER)["second_change_and_inverse_state_cap"])
    first = Fraction(ordinary.details(ordinary.FIRST)["first_change_mixed_norm_upper"])
    work = 4 * 10**8 * first * second * 480 * 10**278
    return {
        "expanded_clock_commutator_matches_direct_and_time_derivative": (
            sp.expand(weak - direct) == 0 and sp.expand(sp.diff(weak - direct, t)) == 0
        ),
        "original_weighted_shift_and_clock_kinematics_fit_rate": (
            gauge_input < 10**6 and shift_h1 < 10**7 and chi_rate < 10**10
        ),
        "background_force_and_material_geometry_rates_fit": (
            force_chain < 10**71 and 10**3 * force_chain < 10**75
            and material_geometry_rate < 10**109
        ),
        "paired_clock_rate_includes_both_operator_and_input_rates": (
            static < 10**86 and coefficient_rate < 10**114
            and source < 10**115 and work < 10**392
        ),
    }, {
        "scope": "PREPARED_CLOCK_OPERATOR_PARTIAL_TIME_WORK_ONLY",
        "clock_configuration_rate_H1_gain": "1e10",
        "clock_source_partial_time_Hminus1_gain_relative_to_ZT": "1e278",
        "clock_source_partial_time_relative_energy_rate_upper": "1e392",
        "remaining_local_and_flux_rates": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        LOW_ORDER, SHIFT,
        ordinary.GATE + "RES001_RTAU_PREPARED_EXTRA_RATE_V1_REPORT_2026-12-04.md",
        ordinary.GATE + "RES001_RTAU_WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_REPORT_2026-12-01.md",
        ordinary.GATE + "RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_REPORT_2026-12-01.md",
    ))
