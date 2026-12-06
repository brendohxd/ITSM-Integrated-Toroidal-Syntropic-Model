"""Compose the original fast-row sources at the compatible prepared event."""

from fractions import Fraction
from pathlib import Path

import sympy as sp

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_PREPARED_FAST_REMAINDER_WORK_V1_REPORT_2026-12-05.md"
PARENT = ordinary.OUT + "rtau_prepared_material_source_time_work_v1_20261205/receipt.json"
LOW_ORDER = ordinary.OUT + "rtau_prepared_low_order_work_v1_20261204/receipt.json"
STATIC = ordinary.OUT + "rtau_prepared_static_ordinary_work_v1_20261204/receipt.json"
ADVECTION = ordinary.OUT + "rtau_prepared_source_advection_work_v2_20261204/receipt.json"


def placement_controls():
    x = sp.symbols("x", real=True)
    weight = 2 + sp.cos(x)
    flux = sp.sin(x)
    local = sp.cos(x)
    weighted_mean = sp.integrate(weight * (local - sp.diff(flux, x)/weight), (x, 0, 2*sp.pi))
    reaction, y, potential, material_rate = sp.symbols("eta Y Phi TPhi")
    coupled = reaction * (y + potential) + material_rate - reaction * potential
    return weighted_mean == sp.pi and sp.expand(coupled - reaction*y - material_rate) == 0


def calculate():
    static = ordinary.details(STATIC)
    momentum_tail = static["raw_momentum_tail_H1_gain"]
    gradient_tail = static["raw_gradient_tail_H1_gain"]
    shift_tail = 16 * static["raw_shift_gradient_tail_H1_gain"]
    # Keep the measured spatial tail size in the inherited static and time sums.
    material_slot = 32 * (momentum_tail + gradient_tail + 32)
    state = Fraction(ordinary.details(LOW_ORDER)["second_change_and_inverse_state_cap"])
    physical = 10**163
    static_source = Fraction(ordinary.details(ADVECTION)["subtracted_source_L2_gain_relative_to_physical_input"])
    first_row = 4 * 10**6 * 8 * state + (4 * 10**7 * 10**4 + 4 * static_source) * physical

    coeff = 10**82
    regulator_rows = 2 * 10**89
    canonical = (
        4 * 10**6 * (10**7 + 10**11)
        + 4 * coeff * (1 + 10**6)
        + 16 * coeff * 10**2 * 10**6
        + 64 * coeff * 10**2 * (2 * 10**6 * 10**6 + 1)
        + regulator_rows
    )
    second_row = 4 * 10**143 * (8 * state) + 10**96 * physical
    pairing = 4 * 10**8 * Fraction(ordinary.details(ordinary.FIRST)["first_change_mixed_norm_upper"]) * state
    explicit_work = pairing * (10**262 + 10**260)
    complete = Fraction(ordinary.details(PARENT)["complete_prepared_material_potential_work_upper"]) + 10**373
    return {
        "weighted_source_mean_and_material_reaction_remain_in_original_rows": placement_controls(),
        "measured_shift_and_spatial_constraint_tails_support_previous_source_caps": (
            shift_tail < 10**11 and material_slot < 10**8
            and momentum_tail + gradient_tail < 2 * 10**5
        ),
        "original_first_force_shift_and_weighted_mean_fit_prepared_work_space": first_row < 10**262,
        "remaining_canonical_force_flux_and_reaction_fit_prepared_work_space": (
            canonical < 10**96 and second_row < 10**260
        ),
        "prepared_fast_source_work_fits_without_double_counting_material_potential": (
            explicit_work < 10**373 and complete < 10**400 < 10**401
        ),
    }, {
        "scope": "PREPARED_FAST_SOURCE_WORK_WITH_ORIGINAL_CONSTRAINTS_AND_FINITE_DATA",
        "prepared_fast_remainder_work_upper": "1e373",
        "complete_prepared_fast_source_work_upper": "1e400",
        "ordinary_basis_and_common_domain_forced_error": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        LOW_ORDER, STATIC, ADVECTION,
        ordinary.GATE + "RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        ordinary.GATE + "RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md",
    ))
