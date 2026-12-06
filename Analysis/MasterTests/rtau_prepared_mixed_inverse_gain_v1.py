"""Prepared inverse work budget with the separated ordinary reverse flux."""

from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_MIXED_INVERSE_GAIN_V1_REPORT_2026-12-04.md"
PARENT = OUT + "rtau_prepared_affine_potential_gain_v1_20261204/receipt.json"
FIRST = OUT + "rtau_first_mixed_change_neighborhood_v1_20261201/receipt.json"
SECOND = OUT + "rtau_second_change_on_actual_ball_v2_20261201/receipt.json"
PRIMITIVE = OUT + "rtau_prepared_primitive_gains_v1_20261204/receipt.json"


def details(path):
    return json.loads((ROOT/path).read_bytes())["details"]


def calculate():
    raw_affine = details(PARENT)["raw_affine_potential_H1_from_adapted_source_gain"]
    inverse_changes = 4*Q(details(FIRST)["first_change_mixed_inverse_upper"])*Q(
        details(SECOND)["change_and_inverse_mixed_norm_upper"])
    trace = details(PRIMITIVE)["raw_local_coefficient_caps"]

    ordinary_material = 8*10**3+4*10**5
    reverse_flux_cap = 100*10**4*10**5+100*32*(ordinary_material+100*10**5)
    source_extract = 10**4
    reverse_correction = 10**5*100*reverse_flux_cap*source_extract
    adapted_affine = 16*(source_extract*raw_affine+reverse_correction)
    held_gain = 4*inverse_changes+1
    canonical_gain = 20*(inverse_changes+adapted_affine*held_gain)
    incoming_gain = held_gain+canonical_gain

    z = sp.symbols("z")
    j, ordinary, flux, local = [sp.Function(name)(z) for name in ("J_o", "o", "J_star", "R_star")]
    separated = local-j.diff(z)*ordinary-(flux-j*ordinary).diff(z)
    return {
        "reverse_source_restores_the_ordinary_derivative_without_dropping_coefficient_drift": (
            sp.expand(separated-(local-flux.diff(z))-j*ordinary.diff(z)) == 0
        ),
        "prepared_reverse_flux_and_affine_column_fit_numerical_caps": (
            trace["trace"]+trace["trace_Dz"] == 4 and reverse_flux_cap < 10**16 and adapted_affine < 10**37
        ),
        "periodic_inverse_and_held_original_input_gain": (
            inverse_changes == 8*10**174 and held_gain < 33*10**174
        ),
        "prepared_incoming_norm_recovers_with_both_weights_and_finite_inputs": (
            0 < incoming_gain < 10**214
        ),
    }, {
        "scope": "PREPARED_PHYSICAL_INCOMING_NORM_AFTER_PERIODIC_INVERSES",
        "prepared_native_reverse_flux_multiplier_cap": str(reverse_flux_cap),
        "prepared_adapted_affine_H1_gain_cap": "1e37",
        "prepared_incoming_mixed_inverse_upper": "1e214",
        "moving_domain_and_transported_energy_work": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        FIRST, SECOND, PRIMITIVE,
        GATE + "RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
    ))
