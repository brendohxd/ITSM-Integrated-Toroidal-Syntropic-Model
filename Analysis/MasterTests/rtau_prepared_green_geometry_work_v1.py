"""Enclose the prepared geometric part of material Green work."""

from fractions import Fraction
from pathlib import Path

import rtau_prepared_ordinary_energy_budget_v1 as ordinary
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = ordinary.GATE + "RES001_RTAU_PREPARED_GREEN_GEOMETRY_WORK_V1_REPORT_2026-12-04.md"
PARENT = ordinary.OUT + "rtau_prepared_finite_work_v1_20261204/receipt.json"
LOW_ORDER = ordinary.OUT + "rtau_prepared_low_order_work_v1_20261204/receipt.json"


def calculate():
    force_derivative = 100 * (8 * 10**13)**4
    spatial_jets = 10**4
    coefficient_spatial = force_derivative * (2 * spatial_jets + 2 * spatial_jets**2)
    advective_cap = 10**71
    log_a_spatial_cap = 10**71
    geometry_space, geometry_time = 10**4, 10**8
    product = 4
    density_weight_rate = (product * geometry_time * geometry_space
                           + product * advective_cap * geometry_space + advective_cap)
    stiffness_rate = geometry_time + 2 * product * advective_cap * geometry_space
    mass = 8 * 10**6 + product * advective_cap * log_a_spatial_cap + advective_cap
    geometric_gain = (12 * (5 * product * density_weight_rate * 2 + 2 * stiffness_rate)
                      + 4 * advective_cap + product * mass)

    second = Fraction(ordinary.details(LOW_ORDER)["second_change_and_inverse_state_cap"])
    first = Fraction(ordinary.details(ordinary.FIRST)["first_change_mixed_norm_upper"])
    potential_per_state = (8 + 20 * (8 + 33 * 10**37)) * second
    pairing = 4 * 10**8 * first * second
    source_target = 10**285
    return {
        "force_spatial_chain_and_quotient_budget": 10**3 * coefficient_spatial + 10**4 < advective_cap,
        "material_density_stiffness_and_mass_enclosed": (
            max(density_weight_rate, stiffness_rate) < 10**81 and mass < 10**143
        ),
        "prepared_exact_potential_recovery_feeds_geometric_pairing": (
            potential_per_state < 10**142 and geometric_gain < 10**145
            and pairing * 10**142 * 10**145 < 10**398
        ),
        "source_target_leaves_room_for_prepared_geometric_rate": (
            pairing * 480 * source_target < 10**399
            and 10**399 + 10**398 + 10**286 + 10**180 < 10**401
        ),
    }, {
        "scope": "PREPARED_MATERIAL_GREEN_GEOMETRY_AND_NORMALIZATION_ONLY",
        "geometric_work_upper": "1e398",
        "sufficient_differentiated_source_gain_relative_to_ZT": "1e285",
        "differentiated_source_gain_measured": False,
        "common_domain_and_propagated_strong_error": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        LOW_ORDER,
        *(ordinary.GATE + f"RES001_RTAU_{name}.md" for name in (
            "MATERIAL_GREEN_WORK_V1_REPORT_2026-12-01",
            "FINITE_COMPATIBLE_RADIUS_V1_REPORT_2026-11-30",
            "FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01",
            "RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_REPORT_2026-12-01",
            "PROJECTED_GREEN_ON_ACTUAL_BALL_V1_REPORT_2026-12-01",
            "WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_REPORT_2026-12-01",
        )),
    ))
