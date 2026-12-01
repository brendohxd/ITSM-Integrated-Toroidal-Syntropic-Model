"""Quantitative strong inverse and source ball for the actual scalar trace row."""
from fractions import Fraction as Q
import json
from pathlib import Path

from r4c1_canonical_density_factory_v1 import prepare
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_SCALAR_TRACE_RADIUS_V1_SPEC_2026-11-30.md"
PARENT = OUT + "rtau_strong_clock_momentum_lift_audit_v1_20261130/receipt.json"
LIFT = OUT + "rtau_strong_clock_momentum_lift_v1_20261130/receipt.json"
MATERIAL = OUT + "rtau_fixed_coefficient_lift_v1_20261130/receipt.json"
SPATIAL = OUT + "rtau_prepared_sobolev_caps_v2_20261130/receipt.json"
CENTRE = OUT + "r4c1_rtau_periodic_numerical_v1_attempt_01/summary.json"
STRONG = OUT + "rtau_strong_projected_inverse_v1_20261130/receipt.json"


def ordinary_action_envelope():
    # All arguments here are multiplier norms, with unit norm one.
    # h, inverse h, volume and both gamma powers have bounds two.
    metric, volume, gamma = 2, 2, 2
    small = Q(1,50)
    gamma_spatial = 3*metric*3*small/2
    dv = small+3*gamma_spatial*small
    k, u = Q(1,2), 1
    kv = 3*k*small
    acceleration = u+3*metric*kv
    boost = max(3*small*3*metric*acceleration*gamma, acceleration,
                3*(3*metric*small)*dv*gamma+kv, dv+gamma*3*k*metric)
    i1 = 4**4*metric**2*boost**2
    tr_squared = 16*boost**2
    acc_squared = 16*metric*(4*boost*gamma)**2
    frame = (Q(2,3)/2)*(Q(1,5)*i1+Q(3,10)*tr_squared+Q(1,20)*acc_squared)
    # Two nonzero scalar derivative components. Current has two products.
    scalar_derivative = 1
    current = 2*2*scalar_derivative
    projected_inverse_metric = metric+gamma**2
    alignment = Q(1,26)*16*projected_inverse_metric*current**2
    canonical = Q(3,2)*16*metric*scalar_derivative**2
    scalar_potential = (
        8*Q(1,2)+8**2*Q(1,24)+8**3*Q(1,480)
        +4+16*Q(1,28)+8*4*Q(3,28)
    )
    kh = 3*k*metric
    adm = 9*kh**2
    local_curvature = 2*3**4*metric*gamma_spatial**2/2
    return volume*(frame+alignment+canonical+scalar_potential+adm+local_curvature)


def power_of_ten_below(bound):
    exponent = 0
    power = Q(1)
    while power > bound:
        exponent += 1
        power /= 10
    return power, exponent


def calculate():
    lift = json.loads((ROOT/LIFT).read_bytes())["details"]
    material = json.loads((ROOT/MATERIAL).read_bytes())["details"]
    spatial = json.loads((ROOT/SPATIAL).read_bytes())["details"]
    centre = json.loads((ROOT/CENTRE).read_bytes(),parse_float=Q)["results"][-1]
    strong = json.loads((ROOT/STRONG).read_bytes())["details"]
    coefficients = prepare()["env"]["env"]["exact"]
    expected = {"MP2":1,"MU2":Q(2,3),"c1":Q(1,5),"c2":Q(1,10),"c3":-Q(1,5),
                "c4":Q(1,20),"zeta":Q(1,13),"m2":1,"lambda4":Q(1,3),"lambda6":Q(1,5),
                "Lambda":2,"mr2":2,"lambda_r":Q(1,7),"g_r":Q(3,7),"rho_Lambda":0}
    shifts = [Q(n,spatial["cap_denominator"]) for n in spatial["shift_component_sup_derivative_caps_dyadic"]]
    theta = Q(1,13000)
    j = Q(1001,1000)
    g_cap = j**3*(8+3*theta*8+(theta+2*theta**2)*8)/37000
    frame_h3 = 3*g_cap*(1+32*Q(1,1000))
    broad = Q(1,10**5)
    ordinary_envelope = ordinary_action_envelope()
    ordinary = 10**6
    hessian = 48*ordinary
    slots = 12
    point_inverse = 64
    root_inverse_multiplier = slots*16*(
        point_inverse+2*point_inverse**2*(2*hessian)
        +2*point_inverse**3*(2*hessian)**2+point_inverse**2*slots*hessian
    )
    config_to_pair = 4
    derivative_hessian = 2*hessian/broad
    analytic_radius, analytic_exponent = power_of_ten_below(
        min(broad/8, Q(lift["strong_supplied_field_ball"])/8,
            Q(1, 8*config_to_pair*root_inverse_multiplier*derivative_hessian)))

    momenta_mult = 32
    # Local Legendre density and the un-diverged curvature/frame flux.
    local = ordinary+slots*(momenta_mult+ordinary)**2*root_inverse_multiplier
    improvement = 3*2*2*momenta_mult+2*3**2*2*Q(18,100)
    # H^2 controls the derivative of the flux in H^1. Multiplication by
    # v^-1 costs at most sixteen in H^1. Include the anchor subtraction.
    t_xi_alpha = 10000
    trace_envelope = 2*16*(local+improvement)+t_xi_alpha
    trace_first = 2*trace_envelope/analytic_radius
    trace_second = 16*trace_envelope/analytic_radius**2
    anchor = lift["reduced_scalar_trace_inverse_at_anchor"]
    trial, trial_exponent = power_of_ten_below(min(
        analytic_radius/4, Q(1,8*anchor*trace_second),
        Q(lift["sufficient_input_radius_with_trace_supplied"])/8))
    source, source_exponent = power_of_ten_below(min(trial, trial/(8*anchor*trace_first)))

    # c=(trace K-2Kzz)D_z psi/v at the actual raw anchor,
    # transported as a scalar with a derivative factor below j.
    h_t = abs(centre["H"])+Q(1139,10**8)+Q(1,31000)
    hc = 2*(h_t+shifts[0]*theta+shifts[1])
    hc_d = 2*(Q(2,31000)+shifts[1]*theta+shifts[0]*theta+shifts[2])+Q(1,1000)*hc
    c_cap = hc*Q(1,1000)*2
    c_d_cap = j*(hc_d*Q(1,1000)*2+hc*Q(1,1000)*2+hc*Q(1,1000)*Q(1,1000))
    volume_diff = Q(4,1000)
    return {
        "actual_prepared_geometry_allows_complex_multiplier_ball": (
            Q(1,2000)+broad<Q(3,5000)
            and 16*(frame_h3+broad)<Q(1,50)
            and 16*(Q(1,2000)+broad)<Q(1,50)
            and 16*volume_diff<1
            and 9*2*Q(1,50)**2<1
        ),
        "original_affine_action_lapse_normalization_and_multiplier_inverse_caps": (
            ordinary_envelope<ordinary
            and all(Q(str(coefficients[key]))==value for key,value in expected.items())
            and material["ordinary_temporal_inverse_upper"]<7*material["dyadic_denominator"]
            and 7*j**5/Q(9,10)<point_inverse
            and root_inverse_multiplier*derivative_hessian*4*analytic_radius<=Q(1,8)
        ),
        "actual_anchor_source_compensation_caps_and_full_momentum_bounds": (
            h_t<1 and max(c_cap,c_d_cap)<1
            and max(strong["adapted_local_value_and_first_derivative_caps_numerators"]["alpha"])
            <strong["cap_denominator"]
            and Q(spatial["whole_circle_norm_caps_dyadic"]["ordinary_pi_H2"],
                  spatial["cap_denominator"])+4*3000000*analytic_radius<2
        ),
        "quantitative_scalar_trace_contraction_on_independent_source_ball": (
            anchor==15142920 and trial+source<=analytic_radius/2
            and 2*anchor*trace_second*trial<=Q(1,4)
            and anchor*trace_first*source<=trial/8
            and 4*(trial+source)<=Q(lift["sufficient_input_radius_with_trace_supplied"])
        ),
    }, {
        "scope":"UNIFORM_NONLINEAR_PROJECTED_TRACE_SOLVE_AND_RECONSTRUCTED_FIELD_ALLOWANCE",
        "complex_majorant_ball":f"1e-{analytic_exponent}",
        "trace_solution_ball":f"1e-{trial_exponent}",
        "independent_projected_source_ball":f"1e-{source_exponent}",
        "root_trace_inverse_H1_to_H3":anchor,
        "uniform_trace_inverse_H1_to_H3":2*anchor,
        "uniform_trace_source_to_H3_Lipschitz_cap":str(2*anchor*trace_first),
        "original_finite_compatible_source_ball":"OPEN",
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        LIFT,MATERIAL,SPATIAL,CENTRE,STRONG,
        GATE + "RES001_RTAU_STRONG_CLOCK_MOMENTUM_LIFT_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md",
        GATE + "RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md",
        GATE + "RES001_RTAU_STRONG_PROJECTED_INVERSE_V1_REPORT_2026-11-30.md",
    ))
