"""Compose verified prepared ordinary gains in a single physical input norm."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_STATIC_ORDINARY_WORK_V1_REPORT_2026-12-04.md"
PARENT = OUT + "rtau_prepared_primitive_gains_v1_20261204/receipt.json"
LOCALS = OUT + "rtau_prepared_local_euler_gain_v1_20261204/receipt.json"
GAUGE = OUT + "rtau_prepared_weighted_shift_gain_v1_20261204/receipt.json"
STATIC = OUT + "rtau_prepared_high_static_v1_20261204/receipt.json"


def details(path):
    return json.loads((ROOT/path).read_bytes())["details"]


def calculate():
    primitive = details(PARENT)
    local = details(LOCALS)["value_then_spatial_derivative_caps"]
    gauge = details(GAUGE)
    material = gauge["raw_material_value_then_spatial_derivative_caps"]
    prepared = details(STATIC)
    geometry = {name: Q(value, prepared["denominator"])
                for name, value in prepared["static_caps_numerators"].items()}

    coordinate = 16
    momentum_adapted = primitive["adapted_weighted_momentum_primitive_H1_gain"]*(128+2*10)+9*(1+320)
    momentum_raw = coordinate*momentum_adapted
    gradient_raw = coordinate*primitive["raw_gradient_tail_H1_gain"]

    material_p = sum(material["momentum"])
    material_d = sum(material["gradient"])+2
    material_q = sum(material["configuration"])+8
    material_lower = coordinate*(material_p*momentum_raw+material_d*gradient_raw+material_q*coordinate)
    material_full = coordinate**2*max(material_p, material_d, material_q)
    metric_frobenius_input = 2
    gauge_input = material_full+metric_frobenius_input
    shift = 1+gauge["adapted_meanzero_shift_H1_gain"]*gauge_input
    weighted_constant = gauge["adapted_finite_modulus_parameter_gain"]*gauge_input
    gauge_gradient_lower = 3*(weighted_constant+material_lower+metric_frobenius_input)
    shift_raw = coordinate*shift
    shift_gradient_raw = coordinate*(2*gauge_input+shift)
    shift_gradient_lower_raw = coordinate*(gauge_gradient_lower+shift)

    full_inputs = {"canonical_momentum": coordinate, "configuration": coordinate,
                   "gradient": coordinate, "shift": shift_raw, "shift_gradient": shift_gradient_raw}
    lower_inputs = {"canonical_momentum": momentum_raw, "configuration": coordinate,
                    "gradient": gradient_raw, "shift": shift_raw, "shift_gradient": shift_gradient_lower_raw}
    local_source = sum(local["local_euler"][slot][0]*bound for slot, bound in full_inputs.items())
    flux_source = sum(sum(local["ordinary_flux"][slot])*bound for slot, bound in lower_inputs.items())
    assembled = local_source+flux_source
    return {
        "prepared_component_caps_support_weak_momentum_and_field_products": (
            geometry["ordinary_q_H4"] < Q(5, 2) and geometry["ordinary_pi_H3"] < 2
            and geometry["clock_q_H5"] < 1 and geometry["clock_pi_H4"] < 1
        ),
        "gradient_tail_retains_finite_weighted_constant_and_coordinate_derivative": (
            gauge_gradient_lower > 3*material_lower
            and shift_gradient_lower_raw > coordinate*gauge_gradient_lower
        ),
        "weak_physical_norm_bounds_prepared_static_ordinary_Euler_source": (
            0 < local_source < 10**7 and local_source < flux_source and assembled < 10**10
        ),
    }, {
        "scope": "PREPARED_STATIC_ORDINARY_EULER_SOURCE_IN_RAW_SLOTS",
        "raw_momentum_tail_H1_gain": momentum_raw,
        "raw_gradient_tail_H1_gain": gradient_raw,
        "raw_shift_gradient_tail_H1_gain": shift_gradient_lower_raw,
        "local_undifferentiated_Euler_gain": local_source,
        "differentiated_flux_gain": flux_source,
        "raw_ordinary_static_source_gain": assembled,
        "moving_basis_coupled_symmetric_work_and_chart_transition": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        LOCALS, GAUGE, STATIC,
        GATE + "RES001_RTAU_PREPARED_PRIMITIVE_GAINS_V1_REPORT_2026-12-04.md",
        GATE + "RES001_RTAU_PREPARED_WEIGHTED_SHIFT_GAIN_V1_REPORT_2026-12-04.md",
        GATE + "RES001_RTAU_PREPARED_LOCAL_EULER_GAIN_V1_REPORT_2026-12-04.md",
    ))
