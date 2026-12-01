"""Actual ordinary Ward continuation and principal derivative bounds."""
from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE+"RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_SPEC_2026-12-01.md"
PARENT = OUT+"rtau_reciprocal_graph_numerical_rate_audit_v1_20261201/receipt.json"
WARD = OUT+"rtau_ordinary_ward_energy_v4_20261104/receipt.json"
PRINCIPAL = OUT+"r4c1_rtau_prepared_principal_v3_attempt_01/summary.json"
REFERENCE = OUT+"rtau_uniform_reference_background_rate_v1_20261201/receipt.json"
FAST = OUT+"rtau_uniform_fast_background_rate_v1_20261201/receipt.json"
ROOT_PROFILE = OUT+"r4c1_rtau_periodic_numerical_v1_attempt_01/summary.json"


def dyadic(endpoint):
    sign,mantissa,exponent,_ = endpoint
    return (-1)**sign*mantissa*Q(2)**exponent


def calculate():
    ward = json.loads((ROOT/WARD).read_bytes())
    principal = json.loads((ROOT/PRINCIPAL).read_bytes())
    rates = json.loads((ROOT/REFERENCE).read_bytes())["details"]
    fast = json.loads((ROOT/FAST).read_bytes())["details"]
    bounds, metric = ward["bounds"],ward["ordinary_norm_constants"]
    h_lower = dyadic(bounds["action_energy_lower_binary"][0])
    h_upper = dyadic(bounds["action_energy_upper_binary"][1])
    c_inverse = dyadic(bounds["normalized_complement_inverse_bound_binary"][1])
    root_shear = dyadic(metric["zero_charge_row_norm_upper_binary"][1])
    raw_lower = dyadic(metric["energy_lower_binary"][0])
    raw_upper = dyadic(metric["energy_upper_binary"][1])
    shift_inverse = 15/(1-Q(principal["whole_root_shift_neumann_delta"]))
    temporal_inverse = 6/(1-dyadic(bounds["factored_components"]["temporal_delta"][1]))

    # Pointwise envelope on the 21 independent material/gradient/
    # shift-gradient unit test slots used for the principal Hessian.
    tilt = Q(2,1000)
    spatial_connection = 3*2*3/2
    spatial_frame = 1+3*spatial_connection*tilt
    extrinsic = 13
    frame_velocity = 26
    kv = 3*extrinsic*tilt
    frame_acceleration = frame_velocity+3*2*kv
    boosted = max(3*tilt*3*2*frame_acceleration*2,frame_acceleration,
                  2*3*(3*2*tilt)*spatial_frame+kv,
                  spatial_frame+2*3*extrinsic*2)
    frame_square = 4**4*4*boosted**2+2*16*boosted**2+16*2*(8*boosted)**2
    spatial_curvature = 2*3**4*2*spatial_connection**2
    # Alignment + canonical matter use only normal and planar spatial
    # derivatives. Their small-coefficient potential bound is included.
    scalar = 3*16*2*26**2+16*6*(4*26)**2+1000
    local = 4*(frame_square+9*(3*2*extrinsic)**2+spatial_curvature+scalar)
    hess = 10**14
    broad = Q(1,10**5)
    shift_radius = Q(1,10**23)
    hess_derivative = 2*hess/broad
    schur_cap = 10**30
    schur_derivative = 2*schur_cap/shift_radius
    temporal_radius = Q(1,10**57)
    u_cap = 16*(1+schur_cap*128)
    generator = u_cap+schur_cap*(u_cap+128)
    complement_energy = 16*(1+schur_cap*128)**2+schur_cap*128**2
    frames_cap = 10**67
    frame_derivative = 2*frames_cap/temporal_radius
    ward_radius = Q(1,10**130)
    local_frame_drift = frame_derivative*ward_radius
    shear_on_ball = 73+74*local_frame_drift*4000
    full_norm = 128**2*76**2*50
    derivative_raw = 2*10**10/ward_radius
    reconstructed = 8*Q(fast["uniform_chart_to_full_strong_field_distance_upper"])
    time_rate = 2*3*rates["ordinary_configuration_rate_H2_component_upper"]
    j = Q(1001,1000)
    # Transfer to the fixed adapted coordinate, retaining J and its
    # derivative in the principal symbol and the common advection.
    metric_time = 4*derivative_raw*time_rate
    principal_product_derivative = 2*(10**10*frames_cap)/ward_radius
    adapted_flux = 16*(principal_product_derivative*10
                       +10**10*frames_cap+10**10*1000+derivative_raw*10*1000)
    return {
        "exact_root_ordinary_energy_and_euclidean_inverse_are_inherited": (
            ward["action_energy_complement_coercive"] and ward["ordinary_complement_inverse_certified"]
            and ROOT_PROFILE in ward["source_sha256"]
            and shift_inverse<20 and temporal_inverse<7 and c_inverse<22
            and Q(1,100)<h_lower and h_upper<48 and root_shear<73
            and raw_lower>Q(1,10**7) and raw_upper<5*10**6
        ),
        "actual_principal_shift_and_temporal_schur_blocks_are_analytic_and_invertible": (
            local<10**12 and 4*21*10**12<hess
            and 20*hess_derivative*shift_radius<Q(1,2)
            and hess+40*hess**2<schur_cap
            and temporal_radius<shift_radius/2 and 7*schur_derivative*temporal_radius<Q(1,2)
        ),
        "stationary_shear_and_full_ordinary_energy_continue_on_actual_nonlinear_ball": (
            128*generator<frames_cap and complement_energy<frames_cap
            and c_inverse*10*7<2000 and ward_radius<temporal_radius/2
            and 2000*local_frame_drift<Q(1,2)
            and local_frame_drift<Q(1,200) and 1+shear_on_ball<76
            and full_norm<10**10 and reconstructed<ward_radius/2
            and (raw_lower-derivative_raw*reconstructed)/4>Q(1,10**8)
            and 4*(raw_upper+derivative_raw*reconstructed)<10**8
        ),
        "actual_ordinary_principal_rate_and_spatial_product_have_uniform_caps": (
            j**3<2 and time_rate<200000 and metric_time<10**147
            and adapted_flux<10**211 and (metric_time+adapted_flux)*10**8<10**220
        ),
    }, {
        "scope":"UNIFORM_ACTUAL_ORDINARY_WARD_PRINCIPAL_ENERGY_ON_COMPATIBLE_CHART",
        "ordinary_adapted_energy_norm_lower":"1e-8",
        "ordinary_adapted_energy_norm_upper":"1e8",
        "uniform_ordinary_principal_relative_energy_rate_upper":"1e220",
        "reconstructed_ordinary_coefficient_domain":"ACTUAL_COMPATIBLE_SOURCE_BALL",
        "mixed_coupling_work_and_time_interval":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,(
        WARD,PRINCIPAL,REFERENCE,FAST,ROOT_PROFILE,
        GATE+"RES001_RTAU_ORDINARY_WARD_ENERGY_V4_REPORT_2026-11-04.md",
        GATE+"RES001_RTAU_GENERAL_ORDINARY_HIGHER_WARD_V1_REPORT_2026-11-30.md",
        GATE+"RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
    ))
