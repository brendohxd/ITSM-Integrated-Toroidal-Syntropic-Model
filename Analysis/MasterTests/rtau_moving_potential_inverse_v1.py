"""Prepared projected bounds and a fixed-space moving inverse criterion."""
from fractions import Fraction as Q
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run
from rtau_material_shift_domain_v1 import read


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE+"RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_SPEC_2026-11-30.md"
PARENT = BASE+"rtau_weak_ward_charge_transport_audit_v1_20261130/receipt.json"
PREPARED = BASE+"rtau_combined_potential_inverse_v1_20261130/receipt.json"
SOURCES = (PREPARED,) + tuple(GATE+name for name in (
    "RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_REPORT_2026-11-25.md",
    "RES001_RTAU_COMBINED_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_WEAK_WARD_CHARGE_TRANSPORT_V1_REPORT_2026-11-30.md",
))


def calculate():
    measured = read(PREPARED)["details"]["coefficient_upper"]
    # Use explicit rational ceilings. Only the wider, independently
    # bounded spatial maps are used for the projected extension.
    limit = {name:Q(value) for name,value in {
        "s":".000097","pi_psi":".601","pi_trace":"1.911","K_trace":".000018",
        "eliminated_velocity_over_measure":"1.739","transverse_material_log_rate":"1.734",
        "Z":".000164","TZ":".000424","Vs":".000097","Vs_z":".000164",
        "V_u_z":".000064","e":".000057","stiffness_volume_relative_drift":"1.853",
        "differentiated_relative_drift_over_volume":"691","Lambda":".867",
        "Lambda_z":".000108","B_trace":".201","B_trace_z":".0072",
    }.items()}
    metric = Q("1.001")
    inverse = Q("3.01")/Q(".9995")
    trace_green = Q("3.336")
    physical_clock = Q(".333")
    # Projected metric column and full normalized clock-momentum source.
    clock_per_trace = 3*metric*limit["s"]
    trace_from_xi = trace_green*(
        Q(".000088")+limit["eliminated_velocity_over_measure"]*inverse*limit["s"]
    )
    trace_from_clock = trace_green*(
        Q(".000028")+limit["eliminated_velocity_over_measure"]*inverse*limit["pi_psi"]
    )/2
    coupling = trace_from_clock*clock_per_trace
    trace = trace_from_xi/(1-coupling)
    clock = clock_per_trace*trace
    # Bound the material rate by monotonicity in the same majorants as
    # the prepared certificate, using the looser inherited rate cap.
    rate = Q("13.134")
    material_log = metric*rate+limit["transverse_material_log_rate"]*trace
    projected_L = Q("1.003")*metric*limit["s"]*trace
    Lt = 2*limit["Lambda"]*projected_L+metric*limit["Lambda_z"]*clock/2
    flux = (
        limit["V_u_z"]*trace+limit["Vs"]*material_log
        +limit["stiffness_volume_relative_drift"]*limit["Vs"]*trace
        +limit["e"]*(limit["Vs_z"]+limit["Vs"])*trace
    )
    local = (
        limit["TZ"]*trace+(limit["e"]*trace+material_log)*limit["Z"]
        +limit["differentiated_relative_drift_over_volume"]*limit["Vs"]*trace
    )
    raw_clock = (limit["B_trace"]+limit["B_trace_z"])*trace
    correction = Q(".004")+(3*(Lt+flux+local)+raw_clock)/physical_clock
    spatial_inverse = Q("3.01")
    auxiliary_feedback = Q(".0003")
    inverse_trace = trace_green/(1-4*auxiliary_feedback*trace_green)
    block_gain = max(
        (1+auxiliary_feedback)*inverse_trace,
        (1+auxiliary_feedback)*inverse_trace*4*spatial_inverse+spatial_inverse,
    )
    a,b,c,d = sp.symbols("a b c d")
    A = sp.Matrix([[a,b],[0,d]])
    B = sp.Matrix([[a,c],[b,d]])
    residual = B.inv()-A.inv()+B.inv()*(B-A)*A.inv()
    return {
        "outward_rational_coefficients_cover_the_prepared_whole_root": all(
            Q(measured[name]) < upper for name,upper in limit.items()
        ),
        "ambient_projected_trace_clock_feedback_is_strict": 0 < coupling < Q(".003"),
        "projected_phi_and_metric_gains_improve_the_inherited_rate_inputs": (
            trace < Q(".05448") and clock < Q(".01")
        ),
        "projected_combined_potential_bound_retains_a_strict_gap": correction < Q(".1"),
        "full_projected_block_inverse_and_small_drift_threshold_have_margin": (
            clock_per_trace < auxiliary_feedback and block_gain < 50
            and 50*Q(".01") == Q(1,2)
        ),
        "full_noncommuting_resolvent_identity_for_operator_gap": (
            residual.applyfunc(sp.cancel) == sp.zeros(2)
        ),
    }, {
        "scope":"PREPARED_PROJECTED_POTENTIAL_AND_CONDITIONAL_MOVING_INVERSE",
        "ambient_projected_trace_gain_fraction":str(trace),
        "ambient_projected_clock_gain_fraction":str(clock),
        "ambient_combined_correction_fraction":str(correction),
        "prepared_projected_block_inverse_strict_upper":"50",
        "actual_background_residence_time":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,SOURCES)
