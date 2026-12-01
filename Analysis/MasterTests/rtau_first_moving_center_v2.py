from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_FIRST_MOVING_CENTER_V2_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_joint_clock_drift_audit_v1_20261201/receipt.json"
RATE = OUT + "rtau_prepared_strong_rate_v1_20261130/receipt.json"
TRACE = OUT + "rtau_scalar_trace_radius_v1_20261130/receipt.json"
GRAPH = OUT + "rtau_joint_shape_radius_v1_20261201/receipt.json"


def details(rel):
    return json.loads((ROOT/rel).read_bytes())["details"]


def calculate():
    rate, trace, graph = map(details, (RATE, TRACE, GRAPH))
    source_speed = 2*Q(rate["strong_reference_rate_cap_numerator"], rate["cap_denominator"])
    trace_lipschitz = Q(trace["uniform_trace_source_to_H3_Lipschitz_cap"])
    speed = 10**90
    inverse = Q(graph["joint_inverse_bound_at_anchor_on_chosen_complement"])
    curvature = 10**121
    radius = Q(graph["joint_tangent_radius"])
    parameter_step = Q("1e-401")
    center = parameter_step*speed
    overlap = radius/2
    inverse_defect = inverse*curvature*2*radius
    correction = inverse*curvature*center**2/(2*(1-inverse_defect))
    first_derivative_shift = inverse*curvature*(center+correction)/(1-inverse_defect)

    return {
        "exact_prepared_velocity_caps_joint_trace_and_shape_predictor": (
            source_speed<34 and source_speed*(1+trace_lipschitz)<speed
        ),
        "registered_first_center_and_shared_kernel_neighborhood_are_admissible": (
            center==radius/10 and center+overlap<radius
        ),
        "new_center_keeps_same_complement_and_certified_inverse": (
            inverse_defect<Q(1,4) and inverse/(1-inverse_defect)<2*inverse
        ),
        "center_correction_and_tangent_drift_are_bounded": (
            correction<Q("1e-330") and first_derivative_shift<Q("1e-19")
        ),
    }, {
        "scope": "CONSTRAINT_EXACT_ACTION_JET_PREDICTOR_AND_OVERLAP",
        "original_time_parameter_for_first_predictor": "1e-401",
        "common_kernel_overlap_radius": "5e-311",
        "center_correction_upper": "1e-330",
        "flow_defect_and_new_domain_coverage": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        RATE, TRACE, GRAPH,
        OUT+"rtau_first_moving_center_v1_20261201/receipt.json",
        GATE+"RES001_RTAU_PREPARED_STRONG_RATE_V1_REPORT_2026-11-30.md",
        GATE+"RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md",
        GATE+"RES001_RTAU_JOINT_CLOCK_DRIFT_V1_REPORT_2026-12-01.md",
    ))
