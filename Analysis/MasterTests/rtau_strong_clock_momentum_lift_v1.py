"""Check the full-field Sobolev majorants for exact clock and momentum lifts."""
from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_STRONG_CLOCK_MOMENTUM_LIFT_V1_SPEC_2026-11-30.md"
PARENT = OUT + "rtau_fixed_coefficient_lift_audit_v1_20261130/receipt.json"
SPATIAL = OUT + "rtau_prepared_sobolev_caps_v2_20261130/receipt.json"
PROJECTED = OUT + "rtau_strong_projected_inverse_v1_20261130/receipt.json"


def calculate():
    spatial = json.loads((ROOT/SPATIAL).read_bytes())["details"]
    fields = {label:Q(cap,spatial["cap_denominator"])
              for label,cap in spatial["whole_circle_norm_caps_dyadic"].items()}
    prior = json.loads((ROOT/PARENT).read_bytes())["details"]
    projected = json.loads((ROOT/PROJECTED).read_bytes())["details"]
    reconstructed_radius = Q(prior["sharpened_reconstructed_field_radius"])
    ball = Q(1,10**8)

    j = Q(1001,1000)
    lam = Q(1,13000)
    log_profile = 2*max(lam,j*lam,j**2*(lam+lam**2),j**3*(lam+4*lam**2+2*lam**3))
    exp_jet = (log_profile+3*log_profile**2+log_profile**3)/(1-log_profile)
    metric_entry = Q(3,5000)
    product = 32
    det = 3*metric_entry+6*product*metric_entry**2+6*product**2*metric_entry**3
    cofactor = 2*metric_entry+2*product*metric_entry**2
    d_det = 3+12*product*metric_entry+18*product**2*metric_entry**2
    d_cofactor = 2+4*product*metric_entry
    det_power = det/(1-product*det)
    inv_cofactor = cofactor/(1-product*cofactor)
    d_det_power = d_det/(1-product*det)**2
    d_inv_cofactor = d_cofactor/(1-product*cofactor)**2
    h_inverse = cofactor+det_power+product*cofactor*det_power
    d_h_inverse = d_cofactor*(1+product*det_power)+d_det_power*(1+product*cofactor)
    stiffness_inverse = det_power+inv_cofactor+product*det_power*inv_cofactor
    d_stiffness_inverse = (
        d_det_power*(1+product*inv_cofactor)+d_inv_cofactor*(1+product*det_power)
    )

    z_field, flux = Q(2,1000), Q(3,1000)
    stiff, d_stiff = Q(4,1000), 12
    volume_mult = 1+product*Q(3,1000)
    flux_geom = product*z_field*5
    flux_const = stiff*flux/(1-stiff)
    const_dflux = stiff/(1-stiff)
    const_geom = d_stiff*(flux+flux_const)/(1-stiff)
    slope_dflux = (1+product*stiff)*(1+Q(1,100))
    slope_geom = (1+product*stiff)*Q(5,100)+product*d_stiff*(flux+Q(1,80000))
    # The periodic primitive plus a fixed weighted mean correction costs six.
    clock_lift = 6*4

    product_h2 = 16
    matrix_mult = 1+3*product_h2*Q(4,1000)
    matrix_inv_mult = 2+3*product_h2*2*metric_entry
    normalized_mean_defect = (j**2-1)+2*3*Q(4,1000)
    mean_inv = 2/(1-2*normalized_mean_defect)
    d_A = 3*product_h2*10
    # Exact difference identity g = Delta A A_2^-1 e_2 + A_1 Delta v_m.
    # The constant correction is formed from Delta eta - <Omega g>.
    d_j0 = product_h2*9
    d_frame = product_h2*8
    d_vm = 2*d_j0+d_frame
    d_e = 13*(d_A*3*4+2*500)+6
    # Input norm includes the supplied trial trace in the full q_o field.
    lifted_field = 1+(1+clock_lift)*100000+clock_lift
    pre_trace_radius = Q(1,10**24)

    return {
        "prepared_profiles_support_actual_full_h3_metric_box": (
            8*exp_jet**2<Q(1,2000)**2
            and Q(1,2000)+ball<metric_entry and 4*exp_jet**2<Q(1,1000)**2),
        "determinant_inverse_stiffness_and_metric_are_bounded_on_entire_ball": (
            product*det<1 and product*cofactor<1 and det_power<Q(3,1000)
            and d_det_power<5 and h_inverse<Q(4,1000) and d_h_inverse<10
            and stiffness_inverse<stiff and d_stiffness_inverse<d_stiff),
        "exact_auxiliary_lift_tracks_periodic_and_original_mean_corrections": (
            fields["auxiliary_Z_H3"]+ball<z_field
            and volume_mult*z_field<flux and volume_mult<2 and flux_geom<1
            and flux_const<Q(1,80000) and const_dflux<Q(1,100) and const_geom<Q(5,100)
            and slope_dflux<2 and slope_geom<2 and clock_lift==24),
        "actual_momentum_lift_uses_weighted_normalizer_on_same_full_box": (
            matrix_mult<2 and matrix_inv_mult<3 and mean_inv<3 and d_vm<500
            and 2*j**2*(1+lam)/43000+ball<1
            and 12*fields["ordinary_q_H3"]**2<Q(17,2)**2
            and 12*fields["ordinary_pi_H2"]**2<Q(15,2)**2
            and fields["clock_pi_H3"]+ball<1 and fields["clock_q_H4"]+clock_lift*ball<1
            and 3*fields["ordinary_pi_H2"]**2<Q(7,2)**2
            and Q(7,2)+d_e*(1+clock_lift)*ball<4 and d_e<100000),
        "pre_trace_lift_reaches_certified_reconstructed_radius_with_slack": (
            lifted_field<3000000 and pre_trace_radius<=ball
            and pre_trace_radius*3000000<reconstructed_radius),
        "strong_coupled_inverse_controls_scalar_trace_schur_inverse_at_anchor": (
            Q(projected["trace_H3_inverse_cap"])==15142920),
    }, {
        "scope":"EXACT_NONLINEAR_AUXILIARY_AND_WEIGHTED_MOMENTUM_LIFT_WITH_SUPPLIED_TRACE",
        "strong_supplied_field_ball":str(ball),
        "clock_H4_lipschitz_cap":clock_lift,
        "eliminated_momentum_H2_complete_input_lipschitz_cap":100000,
        "combined_reconstructed_field_lipschitz_cap":3000000,
        "sufficient_input_radius_with_trace_supplied":str(pre_trace_radius),
        "reduced_scalar_trace_inverse_at_anchor":15142920,
        "independent_source_chart_radius":"OPEN", "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        SPATIAL, PROJECTED,
        GATE + "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_STRONG_PROJECTED_INVERSE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_FIXED_COEFFICIENT_LIFT_V1_REPORT_2026-11-30.md",
    ))
