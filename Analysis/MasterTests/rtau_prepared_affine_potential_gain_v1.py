"""Compose the spatial first-force potential at the prepared root."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_AFFINE_POTENTIAL_GAIN_V1_REPORT_2026-12-04.md"
PARENT = OUT + "rtau_prepared_weak_lift_gain_v1_20261204/receipt.json"
SHIFT = OUT + "rtau_prepared_weighted_shift_gain_v1_20261204/receipt.json"
RATE = OUT + "rtau_prepared_extra_rate_v1_20261204/receipt.json"
GRAPH = OUT + "rtau_reciprocal_graph_numerical_rate_v1_20261201/receipt.json"


def details(path):
    return json.loads((ROOT/path).read_bytes())["details"]


def calculate():
    material = details(SHIFT)["raw_material_value_then_spatial_derivative_caps"]
    force = details(GRAPH)
    physical = details(PARENT)["native_reconstructed_weak_fields_gain"]+1000

    l_operator = 100
    v_inverse = 100
    e, c, proper_gradient = 100, 1000, 1000
    clock_field = 10**4
    log_geometry, metric_flux = 32, 10**4
    theta, upsilon, stiffness_rate = 10**5, 10**5, 10**5
    log_rate_variation = 10**7
    drift_e, material_auxiliary_rate = 10**3, 10**3

    commutator = 2*l_operator*e
    lapse_clock = l_operator*c
    geometry_clock = theta*l_operator+v_inverse*stiffness_rate
    flux = (
        2*2*log_geometry*proper_gradient + 2*log_rate_variation
        + (theta+upsilon+drift_e)*2*metric_flux + e*metric_flux + 2*clock_field
    )
    local = (
        2*log_geometry*material_auxiliary_rate + e*log_geometry+log_rate_variation
        + (drift_e+theta)*16*v_inverse*metric_flux
    )
    source = commutator+lapse_clock+geometry_clock+v_inverse*flux+local
    potential = 10**5*source
    affine = potential*physical
    material_weak = max(material["momentum"][0], material["configuration"][0]+8, material["gradient"][0]+2)
    return {
        "prepared_material_and_legendre_caps_support_physical_potential_input": (
            material_weak < 32 and 10**5*(1+32) < log_rate_variation
            and force["cap_denominator"] >= 2**24
        ),
        "potential_source_keeps_diffusion_and_dual_stiffness_pieces": (
            source > v_inverse*flux and local > log_rate_variation and source < 10**13
        ),
        "affine_held_column_includes_weak_reconstruction_gain": (
            0 < physical < 6*10**13 and 0 < affine < 10**33
        ),
    }, {
        "scope": "PREPARED_SPATIAL_AFFINE_POTENTIAL_WITH_WEIGHTED_GREEN",
        "raw_force_potential_source_Hminus1_gain": source,
        "raw_potential_H1_from_physical_fields_gain": potential,
        "raw_affine_potential_H1_from_adapted_source_gain": affine,
        "transported_potential_work_and_chart_transition": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        SHIFT, RATE, GRAPH,
        GATE + "RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md",
    ))
