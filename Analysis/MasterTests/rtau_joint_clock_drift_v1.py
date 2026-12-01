from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).relative_to(ROOT).as_posix()
OUT = "Analysis/MasterTests/outputs/"
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_JOINT_CLOCK_DRIFT_V1_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_joint_shape_radius_audit_v1_20261201/receipt.json"
RADIUS = OUT + "rtau_joint_shape_radius_v1_20261201/receipt.json"
FAST = OUT + "rtau_uniform_fast_background_rate_v1_20261201/receipt.json"
FINITE = OUT + "rtau_finite_compatible_radius_v1_20261130/receipt.json"
LIFT = OUT + "rtau_strong_clock_momentum_lift_v1_20261130/receipt.json"
SPATIAL = OUT + "rtau_prepared_sobolev_caps_v2_20261130/receipt.json"


def details(path):
    return json.loads((ROOT/path).read_bytes())["details"]


def calculate():
    chart, fast, finite, lift, spatial = map(details, (RADIUS, FAST, FINITE, LIFT, SPATIAL))
    radius = Q(chart["joint_tangent_radius"])
    beta = Q(2, 5)
    volume_min = 1 - 2*Q("0.003")
    charge_min = Q("0.99")*volume_min*Q("0.188")
    charge_change = Q("2e61")*2*radius
    mean_change = 2*charge_change/(beta*Q(1, 6))
    field_change = 4*lift["combined_reconstructed_field_lipschitz_cap"]*2*radius

    nh, b = 48*10**6, 64
    anchor_inverse = 12*16*(b+2*b**2*(2*nh)+2*b**3*(2*nh)**2+b**2*12*nh)
    material_change = 2*anchor_inverse*(16+2*10**11+128*2*nh*10**5)*field_change
    clock_cauchy = 10**4*(8/Q(finite["clock_input_radius"]))**4
    clock_change = 32*8*(1+200)**3*clock_cauchy*field_change
    root = {k: Q(n, spatial["cap_denominator"])
            for k, n in spatial["whole_circle_norm_caps_dyadic"].items()}
    clock_h4 = root["clock_q_H4"] + field_change + mean_change
    slope = Q("1.001")*(Q(1,29000)+Q(2,31000)) + 2*field_change
    proper = (Q(1,5)-Q(1,47000)-Q("1e-6"))/Q("1.01") - 2*clock_change
    shift = 2*fast["shift_H3_component_upper"]
    rate_lo = Q(1, 12)
    charge_rate_lo = beta*Q(1, 6)*rate_lo
    residence = charge_change/charge_rate_lo
    return {
        "original_positive_anchor_charge_exceeds_one_sixth": charge_min > Q(1,6),
        "exact_charge_mean_and_supplied_trace_control_full_clock": (
            charge_change < Q(1,12) and mean_change < Q("1e-246")
            and field_change < Q("1e-302") and clock_h4 < Q("0.001")
        ),
        "original_material_and_proper_maps_keep_their_uniform_bounds": (
            material_change < 1 and clock_change < Q("1e-90")
            and root["clock_pi_H3"]+field_change < 1
            and root["auxiliary_Z_H3"]+field_change < Q("0.002")
            and 2*field_change < Q(finite["clock_input_radius"])
            and fast["material_U_H2_component_upper"] == 26 and shift == 1042
        ),
        "actual_shift_corrected_clock_rate_is_positive_on_joint_graph": (
            Q("0.99")*proper-shift*slope > rate_lo
        ),
        "original_charge_drift_excludes_target_residence_in_joint_certificate": (
            charge_rate_lo == Q(1,180) and residence < Q("1e-246")
            and charge_change < charge_rate_lo/20
        ),
    }, {
        "scope": "ACTUAL_CLOCK_KINEMATICS_AND_CHARGE_WIDTH_OF_STATIC_JOINT_GRAPH",
        "anchor_charge_strict_lower": "1/6",
        "normalized_charge_rate_strict_lower": "1/180",
        "maximum_residence_in_static_joint_graph_upper": "1e-246",
        "physical_evolution_lifetime_and_dynamical_coupling_error": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        RADIUS, FAST, FINITE, LIFT, SPATIAL,
        GATE + "RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_CLOCK_MEAN_ELIMINATION_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_UNIFORM_FAST_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_STRONG_CLOCK_MOMENTUM_LIFT_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_FIXED_BALL_CLOCK_EXIT_V1_REPORT_2026-12-01.md",
    ))
