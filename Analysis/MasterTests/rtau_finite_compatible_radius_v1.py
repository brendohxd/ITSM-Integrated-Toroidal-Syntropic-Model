"""Positive-branch clock inversion and quantitative four-residual correction."""
from fractions import Fraction as Q
import json
from pathlib import Path

from r4c1_canonical_density_factory_v1 import prepare
from rtau_component_record_v1 import ROOT, run
from rtau_scalar_trace_radius_v1 import power_of_ten_below


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_FINITE_COMPATIBLE_RADIUS_V1_SPEC_2026-11-30.md"
PARENT = OUT + "rtau_scalar_trace_radius_audit_v1_20261130/receipt.json"
TRACE = OUT + "rtau_scalar_trace_radius_v1_20261130/receipt.json"
LIFT = OUT + "rtau_strong_clock_momentum_lift_v1_20261130/receipt.json"
SPATIAL = OUT + "rtau_prepared_sobolev_caps_v2_20261130/receipt.json"
COMPLEMENT = OUT + "rtau_fixed_complement_v1_20261130/receipt.json"
MOVING = OUT + "rtau_compatible_inverse_neighborhood_v1_20261130/receipt.json"


def calculate():
    trace = json.loads((ROOT/TRACE).read_bytes())["details"]
    lift = json.loads((ROOT/LIFT).read_bytes())["details"]
    spatial = json.loads((ROOT/SPATIAL).read_bytes())["details"]
    fixed = json.loads((ROOT/COMPLEMENT).read_bytes())["details"]
    moving = json.loads((ROOT/MOVING).read_bytes())["details"]
    coefficients = prepare()["env"]["env"]["exact"]
    kq = Q(str(coefficients["K_Q"]))
    force = Q(str(coefficients["A"]))
    regulator = Q(str(coefficients["b"]))
    beta = Q(str(coefficients["beta"]))
    force_floor = Q(27,10**12)
    density_floor = Q(188,1000)

    broad = Q(1,1000)
    clock_box = Q(1,10**13)
    # Max component complex bounds on the broad pointwise geometry box.
    frame = slope = Q(2,1000)
    metric = inverse_metric = 2
    p_cap = 2
    gamma_squared_offset = 9*metric*frame**2
    r_cap = p_cap*frame+slope*(inverse_metric+frame**2)
    y_cap = 9*metric*r_cap**2
    y_gradient = 2*Q(1,500)/broad
    # Use the root real Cauchy-Schwarz inequality for both cubic-Hessian terms.
    f_pp_root = kq-6*force*Q(1,20)*(9*metric*Q(1,1000)**2)
    g_root_inverse = 1
    gamma = 2
    root_y_cap = Q(1,20)
    linear_force = p_cap*gamma+frame*slope
    projected_pair = 9*metric*r_cap*frame
    f_p_cap = kq*linear_force*gamma+3*force*root_y_cap*projected_pair
    f_cap = kq*linear_force**2/2+force*Q(1,500)*root_y_cap
    e_cap = p_cap*f_p_cap+f_cap
    clock_residual = 100
    clock_first = 2*clock_residual/clock_box
    clock_second = 16*clock_residual/clock_box**2
    p_radius,p_exp = power_of_ten_below(min(
        clock_box/4,Q(1,8*g_root_inverse*clock_second)))
    clock_inputs,input_exp = power_of_ten_below(min(
        p_radius,p_radius/(8*g_root_inverse*clock_first)))

    projected = Q(trace["independent_projected_source_ball"])
    trace_trial = Q(trace["trace_solution_ball"])
    field_offset = 4*lift["combined_reconstructed_field_lipschitz_cap"]*(projected+trace_trial)
    clock_input_offset = 2*(projected+field_offset)
    # Sigma* = rho* + E* + b Z*^2/2 and the anchored target on the graph.
    sigma = 103
    aux = Q(1,50)
    charge = 4*(sigma+100+1)+2*regulator*Q(1,100)*aux
    total_residual = 10000
    density_envelope = sigma+100+1+2*regulator*Q(1,100)*aux

    # Use the actual fixed root columns, in the componentwise source norm.
    root_matrix_inverse = moving["original_residual_amplitude_inverse_upper"]
    columns = 10**5
    finite_first = 2*total_residual/projected
    finite_second = 16*total_residual/projected**2
    amplitude, amplitude_exp = power_of_ten_below(min(
        projected/(4*columns), Q(1,8*root_matrix_inverse*finite_second*columns**2)))
    kernel_radius = columns*amplitude
    kernel_exp = amplitude_exp-5
    gamma_norm = 2*kernel_radius
    density_change = finite_first*gamma_norm

    return {
        "actual_force_branch_and_clock_legendre_anchor_have_strict_margins": (
            kq==3 and force==Q(2,7) and regulator==Q(5,11) and beta==Q(2,5)
            and Q(spatial["rounded_force_Y_lower"])>force_floor
            and Q(spatial["rounded_rho_interval_minimum"])>density_floor
            and gamma_squared_offset<Q(1,100) and y_cap<Q(1,500)
            and y_gradient*clock_box<force_floor/2 and Q(9,10)*f_pp_root>2
        ),
        "clock_legendre_contraction_covers_entire_projected_source_ball": (
            p_radius+clock_inputs<=clock_box/2
            and g_root_inverse*clock_second*(p_radius+clock_inputs)<=Q(1,4)
            and g_root_inverse*clock_first*clock_inputs<=p_radius/8
            and clock_input_offset<clock_inputs and 2*f_p_cap+2<clock_residual
        ),
        "integrated_original_residuals_and_density_are_analytic_on_projected_ball": (
            e_cap<100 and 2*charge<total_residual and density_envelope<total_residual
            and 12*4*6+2<total_residual and 2*2*6*4<total_residual
        ),
        "quantified_full_compatible_kernel_contraction_keeps_quadratic_anchor_defect": (
            2*fixed["fixed_strong_source_columns_upper"]<columns
            and root_matrix_inverse==450000 and gamma_norm<=projected/2
            and root_matrix_inverse*finite_second*gamma_norm*columns<=Q(1,4)
            and root_matrix_inverse*finite_second*kernel_radius**2/2<=amplitude/16
            and 1+2*columns*root_matrix_inverse*finite_second*gamma_norm<2
        ),
        "full_compatible_chart_retains_actual_positive_dust_density": (
            density_floor-density_change>Q(18,100)
        ),
    }, {
        "scope":"EXPLICIT_FULL_SPATIAL_CONSTRAINT_AND_FIXED_CHARGE_CHART",
        "clock_positive_branch_box": "1e-13",
        "clock_proper_rate_trial_radius":f"1e-{p_exp}",
        "clock_input_radius":f"1e-{input_exp}",
        "finite_amplitude_trial_radius":f"1e-{amplitude_exp}",
        "independent_compatible_kernel_radius":f"1e-{kernel_exp}",
        "uniform_finite_amplitude_inverse_upper":2*root_matrix_inverse,
        "compatible_source_embedding_first_derivative_upper":2,
        "compatible_reconstructed_dust_density_lower":"9/50",
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        TRACE,LIFT,SPATIAL,COMPLEMENT,MOVING,
        GATE + "RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_FIXED_COMPLEMENT_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
    ))
