"""Check the subtracted flux and its prepared advection work."""

from fractions import Fraction
from pathlib import Path

import sympy as sp

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_PREPARED_SOURCE_ADVECTION_WORK_V1_REPORT_2026-12-04.md"
PARENT = ordinary.OUT + "rtau_prepared_green_geometry_work_v1_20261204/receipt.json"
LOW_ORDER = ordinary.OUT + "rtau_prepared_low_order_work_v1_20261204/receipt.json"


def calculate():
    o, lh, lo, uo, rh, rq, ru, nh, vs, e, v, bc = sp.symbols(
        "o Lh Lo Uo rh rq ru Nh Vs e v Bc"
    )
    metric_flux = vs * nh
    principal = (v * bc * lo + metric_flux * (uo - e * lh)) * o
    original = (metric_flux * (uo * o + ru) - e * metric_flux * (lh * o + rh)
                + v * bc * (lo * o + rq))
    reduced = metric_flux * ru - e * metric_flux * rh + v * bc * rq

    # Separate first and second spatial coefficient budgets.
    high = 10**82
    product = 4
    j_tail = (product**2 * 10**2 * 10**4 * high + 10**10
              + product * 10**10 * 10**8 + 3 * product * high * 10**4
              + 2 * product**2 * 10**3 * high * 10**5
              + 2 * product**2 * 10**2 * high * 10**5)
    r_tail = (2 * 10**4 * 10**3 + 10**3 * 10**4 + 10**7
              + 4 * product * high * 10**4 * 10**2 + 10**2 * 10**16)
    clock_terms = 16 * high * (10**4 + 10**3 + 10**2 + 1)
    raw_source = clock_terms + r_tail + 10**2 * j_tail
    adapted_source = 16 * raw_source

    second = Fraction(ordinary.details(LOW_ORDER)["second_change_and_inverse_state_cap"])
    first = Fraction(ordinary.details(ordinary.FIRST)["first_change_mixed_norm_upper"])
    inverse_gain = (33 + 20 * (8 + 33 * 10**37)) * second
    lift = ordinary.details(ordinary.LIFT)["native_reconstructed_weak_fields_gain"]
    physical_input_gain = 2 * (128 * lift + 1000) * 10**4 + 10**6
    advection = 10**4 * 10**96 * 10**21 * 10**142
    work = 4 * 10**8 * first * second * 480 * advection

    x = sp.symbols("x")
    drift, source = sp.Function("b")(x), sp.Function("f")(x)
    advective_identity = sp.diff(drift * source, x) - sp.diff(drift, x) * source
    return {
        "original_reverse_flux_subtraction_keeps_all_three_tails": (
            sp.expand(original - principal - reduced) == 0 and not reduced.has(o)
        ),
        "spatial_tail_and_clock_terms_fit_L2_source_budget": (
            max(j_tail, r_tail, clock_terms) < 10**91 and adapted_source < 10**96
        ),
        "prepared_inverse_and_lift_cover_augmented_physical_input": (
            inverse_gain < 10**142 and physical_input_gain < 10**21
        ),
        "advection_in_original_weighted_Green_work": (
            sp.expand(advective_identity - drift * sp.diff(source, x)) == 0
            and work < 10**377 < 10**401
        ),
    }, {
        "scope": "PREPARED_SUBTRACTED_MATERIAL_SOURCE_ADVECTION_ONLY",
        "subtracted_source_L2_gain_relative_to_physical_input": "1e96",
        "advection_Hminus1_gain_relative_to_ZT": "1e263",
        "advection_relative_energy_rate_upper": "1e377",
        "source_partial_time_work_and_chart_transition": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        LOW_ORDER,
        *(ordinary.GATE + f"RES001_RTAU_{name}.md" for name in (
            "ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30",
            "AUXILIARY_CLOCK_LIFT_V1_REPORT_2026-11-29",
            "PREPARED_AFFINE_POTENTIAL_GAIN_V1_REPORT_2026-12-04",
            "UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01",
        )),
    ))
