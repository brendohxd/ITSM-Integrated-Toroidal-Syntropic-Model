from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).relative_to(ROOT).as_posix()
OUT = "Analysis/MasterTests/outputs/"
GATE = "Theory/Gates/RES-001/"
SPEC = GATE+"RES001_RTAU_PREDICTOR_DEFECT_V1_SPEC_2026-12-01.md"
PARENT = OUT+"rtau_first_moving_center_audit_v2_20261201/receipt.json"
RATE = OUT+"rtau_prepared_strong_rate_v1_20261130/receipt.json"
DRIFT = OUT+"rtau_joint_clock_drift_v1_20261201/receipt.json"
SHAPE = OUT+"rtau_joint_shape_radius_v1_20261201/receipt.json"
FINITE = OUT+"rtau_finite_compatible_radius_v1_20261130/receipt.json"


def details(p):
    return json.loads((ROOT/p).read_bytes())["details"]


def calculate():
    rate, drift, shape, finite = map(details, (RATE, DRIFT, SHAPE, FINITE))
    den = rate["cap_denominator"]
    q_rate = Q(rate["rate_norm_caps_numerators"]["ordinary_q_rate_H3"], den)
    source_rate = 2*Q(rate["strong_reference_rate_cap_numerator"], den)
    speed = 10**3
    r = Q(shape["joint_tangent_radius"])
    graph_inverse = Q(shape["joint_inverse_bound_at_anchor_on_chosen_complement"])
    graph_hess = 10**121
    graph_slope = 2
    graph_curvature = 2*graph_inverse*graph_hess*graph_slope**2
    reconstruction_disk = Q("1e-65")
    q_first = Q("2e61")
    charge_floor = Q(drift["anchor_charge_strict_lower"])
    charge_change = q_first*reconstruction_disk
    spatial_lipschitz = 4*3000000
    chart_envelope = 1
    recon_first = 2*chart_envelope/reconstruction_disk
    recon_second = 16*chart_envelope/reconstruction_disk**2

    rate_disk = Q("1e-230")
    field_delta = spatial_lipschitz*rate_disk
    proper_delta = 32*8*(1+200)**3*10**4*(8/Q(finite["clock_input_radius"]))**4*field_delta
    hessian = 48*10**6
    point_inverse = 64
    anchor_inverse = 12*16*(
        point_inverse+2*point_inverse**2*(2*hessian)
        +2*point_inverse**3*(2*hessian)**2+point_inverse**2*12*hessian
    )
    material_delta = 2*anchor_inverse*(16+2*10**11+128*2*hessian*10**5)*field_delta
    weak_rate_envelope = 10**70
    rate_first = 2*weak_rate_envelope/rate_disk
    predictor_first = speed*graph_slope
    defect_slope = ((recon_second*graph_slope**2+recon_first*graph_curvature)*speed**2
                    +rate_first*predictor_first)
    time = Q("1e-401")
    bound = 10**368
    return {
        "direct_trace_and_shape_rate_caps": source_rate+32*2*q_rate<speed,
        "retains_positive_complex_charge_branch_and_spatial_reconstruction": (
            charge_change<charge_floor/2
            and spatial_lipschitz*reconstruction_disk+40*charge_change/charge_floor<chart_envelope
        ),
        "unreduced_complex_rate_disk_keeps_clock_and_material_maps_bounded": (
            proper_delta<1 and material_delta<1 and 2*field_delta<Q(finite["clock_input_radius"])
        ),
        "weak_rate_and_graph_curvature_bound_the_original_predictor_defect": (
            2*time*speed<min(r,rate_disk/2,reconstruction_disk/2)
            and 2*graph_inverse*graph_hess*r<Q(1,4) and defect_slope<bound
        ),
        "integrated_residual_cap": bound*time<Q("2e-33") and bound*time**2/2<Q("1e-434"),
    }, {
        "scope":"ORIGINAL_WEAK_EQUATION_DEFECT_OF_CONSTRAINT_EXACT_PREDICTOR",
        "parameter_interval_upper":"1e-401",
        "weak_defect_upper":"1e368*t",
        "integrated_weak_defect_upper":"1e-434",
        "stability_transfer_and_new_spatial_coverage":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(RATE, DRIFT, SHAPE, FINITE,
        GATE+"RES001_RTAU_STRONG_CLOCK_MOMENTUM_LIFT_V1_REPORT_2026-11-30.md",
        GATE+"RES001_RTAU_UNIFORM_FAST_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE+"RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE+"RES001_RTAU_FIRST_MOVING_CENTER_V2_REPORT_2026-12-01.md",
        GATE+"RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_REPORT_2026-12-01.md",
    ))
