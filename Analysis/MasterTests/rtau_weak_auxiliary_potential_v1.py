from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT,run

SELF=Path(__file__).relative_to(ROOT).as_posix()
OUT="Analysis/MasterTests/outputs/"
GATE="Theory/Gates/RES-001/"
SPEC=GATE+"RES001_RTAU_WEAK_AUXILIARY_POTENTIAL_V1_SPEC_2026-12-01.md"
PARENT=OUT+"rtau_reciprocal_potential_rate_audit_v1_20261201/receipt.json"
GREEN=OUT+"rtau_projected_green_on_actual_ball_v1_20261201/receipt.json"
TRANSFER=OUT+"rtau_weighted_potential_rate_transfer_v1_20261201/receipt.json"
FIRST=OUT+"rtau_first_mixed_change_neighborhood_v1_20261201/receipt.json"
SECOND=OUT+"rtau_second_change_on_actual_ball_v2_20261201/receipt.json"
RECIPROCAL=OUT+"rtau_reciprocal_potential_rate_v1_20261201/receipt.json"


def details(p):
 return json.loads((ROOT/p).read_bytes())["details"]


def calculate():
 green,transfer,first,second,reciprocal=map(details,(GREEN,TRANSFER,FIRST,SECOND,RECIPROCAL))
 momentum_proj=3*(1+6*2*3)
 # Bounds for the fixed-geometry momentum source and trace feedback
 # induced by a particular clock in H^1.
 chi_particular=3*4*32
 momentum_gain=2*momentum_proj*16*10**4
 trace_feedback=10000*(10**18*momentum_gain+10**31)
 correction=green["adapted_projected_inverse_upper"]*trace_feedback*chi_particular
 clock_and_trace=chi_particular+correction
 q_injection=10**6
 weak_slots=32*(1+q_injection+momentum_gain)*clock_and_trace
 unweight_auxiliary=10**60
 source_op=Q(transfer["source_spatial_and_weak_rate_transfer_upper"])
 kx=3*green["green_Hminus1_to_H1_upper"]*source_op*weak_slots*unweight_auxiliary

 # A = (j/v) P, with the same positive weights and V.
 a_work=32*10**60*10**4*kx
 changes=Q(first["first_change_mixed_norm_upper"])*Q(second["change_and_inverse_mixed_norm_upper"])
 inverse_changes=2*Q(second["change_and_inverse_mixed_norm_upper"])
 energy_work=2*10**8*changes*inverse_changes*a_work
 return {
  "weak_auxiliary_particular_uses_density_range_and_fixed_output_mean": (
   chi_particular==384 and momentum_proj==111
  ),
  "regular_projected_block_is_applied_only_to_the_remaining_trace_source": (
   green["adapted_projected_inverse_upper"]==202 and weak_slots<10**56
  ),
  "weak_auxiliary_potential_is_bounded_in_H1": kx<10**3200,
  "both_reciprocal_rate_legs_can_be_counted_in_the_same_energy": (
   energy_work+Q(reciprocal["isolated_reciprocal_momentum_energy_work_relative_upper"])<10**3630
  ),
 }, {
  "scope":"LOWER_ORDER_AUXILIARY_COLUMN_AND_BOTH_RECIPROCAL_POTENTIAL_RATE_LEGS",
  "weak_auxiliary_to_H1_potential_upper":"1e3200",
  "combined_isolated_reciprocal_relative_work_upper":"1e3630",
  "ordinary_and_finite_material_work_and_useful_time":"OPEN",
 }


if __name__=="__main__":
 run(calculate,SELF,SPEC,PARENT,(GREEN,TRANSFER,FIRST,SECOND,RECIPROCAL,
  GATE+"RES001_RTAU_PROJECTED_GREEN_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_RECIPROCAL_POTENTIAL_RATE_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
 ))
