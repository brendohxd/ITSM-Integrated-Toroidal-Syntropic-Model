from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run

SELF=Path(__file__).relative_to(ROOT).as_posix()
OUT="Analysis/MasterTests/outputs/"
GATE="Theory/Gates/RES-001/"
SPEC=GATE+"RES001_RTAU_PREDICTOR_MIXED_FORCING_V1_SPEC_2026-12-01.md"
PARENT=OUT+"rtau_predictor_defect_audit_v1_20261201/receipt.json"
DEFECT=OUT+"rtau_predictor_defect_v1_20261201/receipt.json"
ENERGY=OUT+"rtau_mixed_finite_partner_energy_v1_20261201/receipt.json"
FIRST=OUT+"rtau_first_mixed_change_neighborhood_v1_20261201/receipt.json"
SECOND=OUT+"rtau_second_change_on_actual_ball_v2_20261201/receipt.json"
POTENTIAL=OUT+"rtau_full_potential_on_actual_ball_v1_20261201/receipt.json"


def details(p):
 return json.loads((ROOT/p).read_bytes())["details"]


def calculate():
 defect, energy, first, second, potential=map(details,(DEFECT,ENERGY,FIRST,SECOND,POTENTIAL))
 c=10**300
 fixed_extraction=32
 potential_affine=c**28
 transform=Q(first["first_change_mixed_norm_upper"])*Q(second["change_and_inverse_mixed_norm_upper"])
 sqrt_energy=10**4
 # Apply the forward potential map to Y and add the affine part,
 # then apply both periodic changes and include the finite components.
 forward=1+sqrt_energy*transform*(1+2*potential["transported_potential_inverse_upper"]*c+potential_affine+c)
 forcing_cap=10**8600
 rate=Q(energy["extended_energy_relative_rate_upper"])
 t=Q(defect["parameter_interval_upper"])
 defect_slope=Q(defect["weak_defect_upper"].split("*")[0])
 short=Q("1e-28203")
 short_integral=forcing_cap*defect_slope*short**2/2
 return {
  "forward_energy_forcing_retains_inhomogeneous_potential_and_finite_partners": fixed_extraction*forward<forcing_cap,
  "recorded_energy_rate_fails_small_amplification_test_on_predictor_segment": rate*t==10**27801 and rate*t>1,
  "small_amplification_requires_an_energy_rate_budget_at_segment_scale": (Q(1)/t==10**401 and rate>(Q(1)/t)*10**27800),
  "conditional_short_forced_tangent_bound_keeps_exponent_and_forcing": rate*short==Q(1,10) and 2*short_integral<=Q("1e-47438"),
 }, {
  "scope":"CONDITIONAL_FORCED_LINEAR_TANGENT_ENERGY_ON_REGISTERED_BACKGROUND",
  "physical_defect_to_energy_forcing_cap":"1e8600",
  "energy_rate_times_full_predictor_segment":"1e27801",
  "short_time_used_only_for_linear_amplification":"1e-28203",
  "conditional_zero_initial_linear_error_energy_norm_upper":"1e-47438",
  "nonlinear_trajectory_distance_and_new_spatial_coverage":"OPEN",
 }


if __name__=="__main__":
 run(calculate,SELF,SPEC,PARENT,(DEFECT,ENERGY,FIRST,SECOND,POTENTIAL,
  GATE+"RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_MIXED_FINITE_PARTNER_ENERGY_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_PHYSICAL_TANGENT_RATE_LIFT_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_PREDICTOR_DEFECT_V1_REPORT_2026-12-01.md",
 ))
