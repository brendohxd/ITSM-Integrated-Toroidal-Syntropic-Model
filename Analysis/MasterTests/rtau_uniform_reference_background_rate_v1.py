"""Uniform original ordinary, corrected-density and compatible reference rates."""
from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE+"RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_SPEC_2026-12-01.md"
PARENT = OUT+"rtau_uniform_fast_background_rate_audit_v1_20261201/receipt.json"
FAST = OUT+"rtau_uniform_fast_background_rate_v1_20261201/receipt.json"
COMPAT = OUT+"rtau_finite_compatible_radius_v1_20261130/receipt.json"
WEAK = OUT+"rtau_compatible_inverse_neighborhood_v1_20261130/receipt.json"
FIXED = OUT+"rtau_fixed_complement_v1_20261130/receipt.json"


def calculate():
    fast = json.loads((ROOT/FAST).read_bytes())["details"]
    compat = json.loads((ROOT/COMPAT).read_bytes())["details"]
    weak = json.loads((ROOT/WEAK).read_bytes())["details"]
    fixed = json.loads((ROOT/FIXED).read_bytes())["details"]
    u = fast["material_U_H2_component_upper"]
    shift = fast["shift_H3_component_upper"]
    shift_gradient = 10*u
    psi_t = fast["clock_configuration_time_rate_H3_upper"]
    z_t = fast["auxiliary_time_rate_H1_upper"]
    pi_t = fast["clock_momentum_time_rate_H1_upper"]
    beta, z_small, slope_small = Q(2,5), Q(2,1000), Q(1,1000)
    # H^2 multiplication norm of the entire quadratic normalized action.
    affine_envelope = 10**6*(1+12*144)+6*144**2*48*10**6
    action_partial = 2*10**13*10**5
    curvature_partial = 4*10**6
    frame_lift_partial = 8*10**5
    force_pointwise_radius = Q(compat["clock_positive_branch_box"])
    force_partial = 32*8*(1+200)**3*100*(8/force_pointwise_radius)**3
    force_cap = 10**60
    configuration = u+16*shift*3+4*shift_gradient
    h_t = u+16*shift+4*shift_gradient
    # Retain q-dependence of the shift Lie map and frame lapse lift.
    lie_source = 12*16**2*2*(6*shift_gradient+2*frame_lift_partial)
    local_euler = 2*action_partial+2*curvature_partial+lie_source+2*10**6+4*force_cap+10**7
    ordinary_flux = 2*action_partial+2*curvature_partial+16*shift*2
    ordinary = 10**62

    # The general K tensor enters the original normal-clock current.
    trace_k_times_kappa_minus_2_kzz = (3*2*u)*2+2*4*u
    fz = 2*(2*16*(z_small*2+2*z_small)+16**2*z_small*slope_small*trace_k_times_kappa_minus_2_kzz)
    measure_log = 3*h_t+beta*psi_t
    density = 140
    i_rate = 8*4*density*shift+4*fz
    rho_rate = 4*i_rate+8*density*measure_log
    energy_rate = 8*4*pi_t+8**2*4*(3*h_t)+8*12*force_cap*configuration+8*2*psi_t
    corrected_density = rho_rate+energy_rate+8*z_small*z_t+16*pi_t+2*psi_t
    w_cap = 10**67
    # Component sum: up to twelve free configurations (with their
    # linear fixed trace projection), nine free momenta and three
    # original weighted eliminated means. Include the clock mean.
    full_ambient = 16*configuration+9*ordinary+2*3*ordinary+2*psi_t+z_t+pi_t+w_cap

    # Weak residual derivative at the prepared root, for arbitrary
    # free sources. This bounds the fixed kernel extraction in the
    # same weak norm used for the generator, with no cutoff factor.
    external_momentum = 13*(128+2*(2*8+8))+6
    external_projected = 2*(4*action_partial+18*(1+4096)+10**8+4*(1+4096))+10**4
    weak_trace = weak["moving_projected_weak_inverse_upper"]*10**22
    weak_fields = 1000*weak_trace+10000
    pointwise_force_partial = 2*100/force_pointwise_radius
    full_residual = (10**8+16*pointwise_force_partial)*10**30
    ell = 10**50
    kernel_extraction = 1+10**5*weak["original_residual_amplitude_inverse_upper"]*ell
    return {
        "actual_action_and_general_geometry_control_all_ordinary_euler_rows": (
            affine_envelope<10**13 and force_partial<force_cap
            and configuration<30000 and local_euler+ordinary_flux<ordinary
        ),
        "general_normal_clock_current_and_anchored_density_rate_are_bounded": (
            fz<2 and corrected_density<w_cap and full_ambient<10**68
        ),
        "general_prepared_weak_residual_derivative_and_original_kernel_extraction": (
            external_momentum<4096 and external_projected<10**22 and weak_fields<10**30
            and full_residual<ell and 2*fixed["fixed_strong_source_columns_upper"]<10**5
            and kernel_extraction<10**61
        ),
        "uniform_actual_background_reference_rate_precedes_trial_projection": (
            kernel_extraction*full_ambient<10**129
            and compat["independent_compatible_kernel_radius"]=="1e-441"
        ),
    }, {
        "scope":"UNIFORM_ACTUAL_BACKGROUND_VECTOR_FIELD_ON_COMPATIBLE_SOURCE_BALL",
        "ordinary_configuration_rate_H2_component_upper":30000,
        "ordinary_canonical_momentum_rate_H1_component_upper":"1e62",
        "anchored_corrected_density_rate_L2_upper":"1e67",
        "weak_prepared_original_residual_derivative_upper":"1e50",
        "weak_reference_kernel_extraction_upper":"1e61",
        "uniform_actual_reference_mixed_rate_upper":"1e129",
        "uniform_mixed_energy_and_fast_recovery_constants":"OPEN",
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,(
        FAST,COMPAT,WEAK,FIXED,
        GATE+"RES001_RTAU_UNIFORM_FAST_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE+"RES001_R4C1_RTAU_CLOCK_FLUX_V1_REPORT_2026-11-01.md",
        GATE+"RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_REPORT_2026-11-30.md",
        GATE+"RES001_RTAU_FIXED_COMPLEMENT_V1_REPORT_2026-11-30.md",
    ))
