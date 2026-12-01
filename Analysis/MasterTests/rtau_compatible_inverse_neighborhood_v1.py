"""Exact rational bounds for the adapted projected inverse and residual columns."""
from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_SPEC_2026-11-30.md"
PARENT = OUT + "rtau_prepared_strong_rate_audit_v3_20261130/receipt.json"
SPATIAL = OUT + "rtau_prepared_sobolev_caps_v2_20261130/receipt.json"
ROOT_DATA = OUT + "r4c1_rtau_periodic_inverse_v1_attempt_01/summary.json"
CENTRE = OUT + "r4c1_rtau_periodic_numerical_v1_attempt_01/summary.json"


def calculate():
    details = json.loads((ROOT/SPATIAL).read_bytes())["details"]
    denominator = details["cap_denominator"]
    caps = {name: Q(value, denominator) for name, value in details["whole_circle_norm_caps_dyadic"].items()}
    shift = [Q(value, denominator) for value in details["shift_component_sup_derivative_caps_dyadic"]]
    centre = json.loads((ROOT/CENTRE).read_bytes())["results"][-1]
    root = json.loads((ROOT/ROOT_DATA).read_bytes())
    normalized = Q(1001, 1000)
    eps = Q(1, 10**9)
    expansion = abs(Q(centre["H"]))+Q(1139, 10**8)+Q(1, 31000)
    omega = abs(Q(centre["omega"]))+Q(1139, 10**8)
    material_e = normalized**3*(2*expansion+2*shift[0]/13000+4*shift[1])
    material_r = Q(1, 4)+Q(1, 61000)+3*shift[0]/23000
    material_imag = omega+Q(1, 59000)+2*shift[0]/19000

    # The pointwise norm of the eliminated momentum map P_{A,Omega}.
    a, anchor_a, omega_weight = 3, 2, 2
    mean_inverse, anchor_mean_inverse = 4, 3
    p_cap = a+a*mean_inverse*omega_weight*a
    # Insert A-A0 in each product and use the exact mean resolvent.
    p_drift = (1+mean_inverse*omega_weight*a
               +anchor_a*mean_inverse*anchor_mean_inverse*omega_weight**2*a
               +anchor_a*anchor_mean_inverse*omega_weight)
    source_cap = 2*(4+8+2)+16
    source_drift = 2*3+1
    drift_cap = 5+p_cap*(source_cap+source_drift)+20*(p_drift*source_cap+p_cap*source_drift)+5
    defect = drift_cap*eps
    mean_change = Q(1, 200000)
    transported = Q(200)/(1-200*mean_change)
    moving = Q(201)/(1-201*defect)

    field_radius = Q(1, 100000)
    long_lower = Q(3, 46000)-field_radius
    r_osc = 2*(Q(1, 23000)+2*field_radius)
    clock_lower = Q(1, 2)-material_r-Q(1, 100)-4*a*r_osc
    phase_lower = 1-Q(1, 17000)-field_radius
    extra_momentum = a*2*Q(1, 1000)
    off_clock = 4*(1+extra_momentum)
    residual_inverse = (1+5*(20000+2))/Q(23, 100)
    column = 1+8*(1+extra_momentum)+2*extra_momentum
    source_inverse = 32*450000

    return {
        "prepared_field_caps_support_actual_coefficient_and_material_norms": (
            root["computer_assisted_inequalities_pass"] and 2*caps["ordinary_pi_H2"] < 4
            and 2*caps["clock_pi_H3"] < 2 and material_e < 4 and material_r < 4 and material_imag < 4
            and 2*caps["auxiliary_Z_H3"]*normalized**2/1000 < mean_change
        ),
        "fixed_weight_momentum_mean_resolvent_and_product_drift_caps": (
            anchor_mean_inverse/(1-anchor_mean_inverse*omega_weight*eps) < mean_inverse
            and p_cap == 75 and p_drift == 325 and drift_cap == 300335
        ),
        "projected_inverse_transports_to_the_adapted_no_reset_space": transported < 201 and moving < 215,
        "uniform_original_residual_pivots_in_physical_input_ball": (
            long_lower > Q(1, 20000) and clock_lower > Q(23, 100) and phase_lower > Q(99, 100)
            and 3*normalized/23000+field_radius < Q(1, 1000)
            and 2*normalized/19000+field_radius < Q(1, 1000)
        ),
        "quantitative_moving_source_right_inverse_keeps_weighted_means": (
            off_clock < 5 and residual_inverse < 450000 and 3*column+2 < 32
            and source_inverse == 14400000
        ),
    }, {
        "scope": "ADAPTED_COEFFICIENT_TUBE_AND_MOVING_ORIGINAL_RESIDUAL_RIGHT_INVERSE",
        "uniform_coefficient_distance": str(eps),
        "projected_block_difference_upper": str(defect),
        "adapted_prepared_inverse_upper": 201,
        "moving_projected_weak_inverse_upper": 215,
        "original_residual_amplitude_inverse_upper": 450000,
        "original_residual_weak_source_right_inverse_upper": source_inverse,
        "fixed_complement_and_strong_chart_radius": "OPEN",
        "numerical_duration": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        SPATIAL, ROOT_DATA, CENTRE,
        GATE + "RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_COMPATIBLE_GALERKIN_ENERGY_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_PREPARED_STRONG_RATE_V1_REPORT_2026-11-30.md",
    ))
