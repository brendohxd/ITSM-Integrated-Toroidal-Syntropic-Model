"""Quantitative first periodic mixed change for both actual cross directions."""
from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE+"RES001_RTAU_FIRST_MIXED_CHANGE_NEIGHBORHOOD_V1_SPEC_2026-12-01.md"
PARENT = OUT+"rtau_ordinary_ward_neighborhood_audit_v1_20261201/receipt.json"
CORE = OUT+"rtau_reciprocal_mixed_core_v1_20261129/receipt.json"
WARD = OUT+"rtau_ordinary_ward_neighborhood_v1_20261201/receipt.json"
GRAPH = OUT+"rtau_reciprocal_graph_numerical_rate_v1_20261201/receipt.json"
FAST = OUT+"rtau_uniform_fast_background_rate_v1_20261201/receipt.json"
COMPAT = OUT+"rtau_finite_compatible_radius_v1_20261130/receipt.json"


def calculate():
    root = json.loads((ROOT/CORE).read_bytes())["details"]
    ward = json.loads((ROOT/WARD).read_bytes())["details"]
    graph = json.loads((ROOT/GRAPH).read_bytes())["details"]
    fast = json.loads((ROOT/FAST).read_bytes())["details"]
    compatible = json.loads((ROOT/COMPAT).read_bytes())["details"]
    j = Q(1001,1000)
    raw_root_cross = Q(root["prepared_cross_norm_strict_upper"])
    adapted_root_cross = j**5*raw_root_cross

    # Same pure quadratic ordinary derivative-sector envelope as the
    # Ward calculation, before eliminating the three metric momenta.
    ordinary_joint = 10**14
    raw_material_inverse = 16
    lq, lp = 128,2
    material_lift = 2*raw_material_inverse*(lp+ordinary_joint*lq)
    force_disc = Q(compatible["clock_positive_branch_box"])
    analytic_radius = Q(1,10**60)
    force_first_partial_change = 100*(8/force_disc)**3*analytic_radius
    b_chi, e, n_h = 64,4,16
    s = Q(2,1000)
    # D_fo = -j/V_volume times the reverse leading metric flux;
    # D_of keeps the original regulator gradient at fixed ordinary q.
    reverse = 4*2*(b_chi*lq+s*n_h*(material_lift+e*lq))
    forward = 64*s*5
    local_reciprocal_inverse = 32
    local_cross_envelope = max(reverse,forward)*local_reciprocal_inverse
    cross_analytic = 10**21
    cross_derivative = 2*cross_analytic/analytic_radius
    cross_second = 16*cross_analytic/analytic_radius**2
    displacement = 2*Q(1,10**129)
    actual_cross = adapted_root_cross+cross_derivative*displacement

    # Bounds on the complete mixed Hilbert norm from the periodic
    # primitive, with its original zero mode kept in the identity.
    first_neumann = 2*actual_cross
    time_input_sup = 2*10**6*2
    transform_rate = 2*cross_derivative*time_input_sup
    directional_rate = 2*cross_derivative*2*53
    mixed_metric_lower = Q(ward["ordinary_adapted_energy_norm_lower"])
    mixed_metric_upper = Q(ward["ordinary_adapted_energy_norm_upper"])
    transform_work = 2*10**8*2*transform_rate
    # Upper spatial and time rates of the cross-coefficient as a
    # Frobenius-valued field, using input H^3 sum at most 100.
    cross_h2 = 20*(cross_analytic+200*cross_derivative+cross_second*200*100)
    cross_t_h1 = 20*(2*cross_derivative+cross_second*200)*10**7
    return {
        "prepared_two_direction_bound_transforms_with_canonical_density_and_slope": (
            raw_root_cross==Q(201,1000) and adapted_root_cross<Q(21,100)
            and displacement<analytic_radius/2
        ),
        "actual_general_metric_forward_and_reverse_cross_continue_with_margin": (
            material_lift<10**18 and force_first_partial_change<Q(1,100)
            and j**5*local_cross_envelope<cross_analytic and actual_cross<Q(1,4)
        ),
        "first_change_has_uniform_inverse_on_the_mixed_sobolev_space": (
            first_neumann<Q(1,2)
            and 1/(1-first_neumann)<2 and 1+first_neumann<Q(3,2)
            and mixed_metric_lower/4>Q(1,10**9)
            and Q(9,4)*mixed_metric_upper<10**9
            and Q(graph["doubled_energy_over_physical_H1_squared_lower"])>mixed_metric_lower
            and graph["doubled_energy_over_physical_H1_squared_upper"]<mixed_metric_upper
        ),
        "actual_first_change_time_work_and_weak_metric_direction_are_quantified": (
            transform_rate<2*10**88 and transform_work<10**97 and directional_rate<10**85
            and cross_h2<10**150 and cross_t_h1<10**155
            and Q(fast["uniform_chart_to_full_strong_field_distance_upper"])<displacement
        ),
    }, {
        "scope":"ACTUAL_FIRST_MIXED_CHANGE_AND_ITS_TIME_WORK_IN_RECIPROCAL_POTENTIAL_VARIABLES",
        "adapted_cross_matrix_operator_upper":"1/4",
        "first_change_mixed_norm_upper":"3/2",
        "first_change_mixed_inverse_upper":2,
        "first_change_time_derivative_mixed_norm_upper":"2e88",
        "relative_energy_rate_due_to_first_change_time_upper":"1e97",
        "first_change_coefficient_H2_upper":"1e150",
        "first_change_coefficient_time_H1_upper":"1e155",
        "combined_potential_inverse_and_complete_mixed_rate":"OPEN",
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,(
        CORE,WARD,GRAPH,FAST,COMPAT,
        GATE+"RES001_RTAU_RECIPROCAL_MIXED_CORE_V1_REPORT_2026-11-29.md",
        GATE+"RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md",
        GATE+"RES001_RTAU_FULL_MIXED_TANGENT_V1_REPORT_2026-11-30.md",
        GATE+"RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_REPORT_2026-12-01.md",
        GATE+"RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_REPORT_2026-12-01.md",
    ))
