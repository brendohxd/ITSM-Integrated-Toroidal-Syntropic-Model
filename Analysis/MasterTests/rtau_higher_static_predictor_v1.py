"""Exact majorants for the original higher-order static predictor chart."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_HIGHER_STATIC_PREDICTOR_V1_REPORT_2026-12-04.md"
PARENT = OUT + "rtau_prepared_high_static_v1_20261204/receipt.json"
JOINT = OUT + "rtau_prepared_high_joint_cap_v1_20261204/receipt.json"
RATE = OUT + "rtau_prepared_extra_rate_v1_20261204/receipt.json"


def details(path):
    return json.loads((ROOT / path).read_bytes())["details"]


def calculate():
    anchor = details(PARENT)
    high = {k: Q(v, anchor["denominator"])
            for k, v in anchor["static_caps_numerators"].items()}
    k_inverse = Q(details(JOINT)["prepared_higher_joint_inverse_upper"])
    rates = details(RATE)
    rate_den = rates["cap_denominator"]
    kernel_rate = (100 * Q(rates["rate_norm_caps_numerators"]["ordinary_q_rate_H4"], rate_den)
                   + 3 * Q(rates["strong_reference_rate_cap_numerator"], rate_den))
    R = Q("1e-60")
    r = Q("1e-398")
    coefficient_input = 10**5
    geom = 100
    clock_flux = 2 * 32 * geom * coefficient_input
    clock = 3 * 2 * 50 * geom * (1+2*geom) * clock_flux + 1
    momentum_source = 32 * (coefficient_input**2 + coefficient_input * 10**16)
    weighted_primitive = 4 * momentum_source + 32*coefficient_input**2
    momentum = coefficient_input + 32*geom * (
        weighted_primitive + 6*(coefficient_input+32*geom**2*weighted_primitive)
    )
    inverse_disk = Q("1e-24")
    inverse_q = 64*2*10**18*inverse_disk
    ordinary = 10**6 * 10**12 * 10**18 * coefficient_input**3
    ordinary_inverse = 10**6 * 128 * inverse_disk**-3 * coefficient_input**3
    ordinary_density = 16 * geom * (
        10**55 + 32**2*10**100*(10**55+10**40)**2
        + 32*10**55*10**40 + 10**55
    )
    envelope = 10**230
    hessian = 16*envelope/R**2
    hessian_cap = 10**352
    contraction = 2*k_inverse*hessian_cap*r
    offset = k_inverse*hessian_cap*r*r/2
    return {
        "higher_anchor_and_kernel_fit_frozen_input_caps": (
            max(high.values()) < 10 and kernel_rate < 1000
            and kernel_rate * Q("1e-401") < r and 2*r < R/2
        ),
        "clock_and_momentum_products_retain_their_weighted_corrections": (
            clock < 10**16 and momentum < 10**40
        ),
        "higher_ordinary_trace_has_the_stated_complex_envelope": (
            inverse_q < Q(1, 2) and ordinary < 10**55 and ordinary_inverse < 10**100
            and 2*ordinary_density + 10**20 + 10**4 < envelope
        ),
        "first_segment_fits_same_higher_constraint_graph_with_inverse_margin": (
            hessian < hessian_cap and contraction == Q("4e-22")
            and offset == Q("1e-22")*r and contraction*r+offset < r
            and k_inverse/(1-contraction) < 3*10**24
        ),
    }, {
        "scope": "HIGHER_STATIC_FIXED_COMPLEMENT_ON_REGISTERED_FIRST_PREDICTOR_SEGMENT",
        "higher_Hessian_upper": "1e352",
        "static_predictor_segment_endpoint": "1e-401",
        "higher_complement_inverse_upper": "3e24",
        "propagated_strong_defect_chart_renewal_and_physical_interval": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        JOINT, RATE,
        GATE + "RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_FINITE_COMPATIBLE_RADIUS_V1_REPORT_2026-11-30.md",
    ))
