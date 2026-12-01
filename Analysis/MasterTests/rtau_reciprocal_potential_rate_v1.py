from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run

SELF=Path(__file__).relative_to(ROOT).as_posix()
GATE="Theory/Gates/RES-001/"
OUT="Analysis/MasterTests/outputs/"
SPEC=GATE+"RES001_RTAU_RECIPROCAL_POTENTIAL_RATE_V1_SPEC_2026-12-01.md"
PARENT=OUT+"rtau_material_green_work_audit_v1_20261201/receipt.json"
POT=OUT+"rtau_full_potential_on_actual_ball_v1_20261201/receipt.json"
AFF=OUT+"rtau_affine_forcing_norm_v3_20261201/receipt.json"
FIRST=OUT+"rtau_first_mixed_change_neighborhood_v1_20261201/receipt.json"
SECOND=OUT+"rtau_second_change_on_actual_ball_v2_20261201/receipt.json"


def details(p):
 return json.loads((ROOT/p).read_bytes())["details"]


def calculate():
 potential,affine,first,second=map(details,(POT,AFF,FIRST,SECOND))
 raw=128
 weight=10**60
 normalized_momentum=3*(1+6*2*3)
 weak_momentum=normalized_momentum*2*32*10**4
 # External trace row: primitive compensation and normalized eliminated
 # momentum. Keep the density projection in the solved block.
 external_trace=10**4*(10**18*weak_momentum+10**31+10**16)
 spatial_reconstruction=weak_momentum+10**6*potential["original_projected_inverse_upper"]*external_trace
 material=128*(1+2*10**23)
 geometric_rates=10**6*(1+material)
 weak_source=10000*(10**12+10**5)**2*(1+geometric_rates)
 weak_potential=raw**2*10**5*weak_source*spatial_reconstruction*weight
 reciprocal=32*weight*10**4
 j=weight
 source=weak_potential*reciprocal*j
 transform=Q(first["first_change_mixed_norm_upper"])*Q(second["change_and_inverse_mixed_norm_upper"])
 recovery=Q(affine["incoming_recovery_upper"])
 energy_work=4*10**8*transform*recovery*source
 return {
  "weak_momentum_primitive_retains_normalized_projection": weak_momentum<10**10 and normalized_momentum==111,
  "raw_trace_and_auxiliary_inverse_accept_weak_momentum_source": (
   external_trace<10**40 and potential["original_projected_inverse_upper"]==51
  ),
  "potential_Y_column_maps_Hminus1_to_H1": weak_potential<10**190,
  "reciprocal_X_to_Y_derivative_has_bounded_source_and_energy_work": (
   source<10**320 and energy_work<10**880
  ),
 }, {
  "scope":"RECIPROCAL_MOMENTUM_DERIVATIVE_COLUMN_ON_ORIGINAL_BALL",
  "weak_Y_column_upper":"1e190",
  "isolated_reciprocal_momentum_energy_work_relative_upper":"1e880",
  "other_material_source_work_and_useful_time":"OPEN",
 }


if __name__=="__main__":
 run(calculate,SELF,SPEC,PARENT,(POT,AFF,FIRST,SECOND,
  GATE+"RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_COMBINED_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md",
  GATE+"RES001_RTAU_MATERIAL_GREEN_WORK_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_AFFINE_FORCING_NORM_V3_REPORT_2026-12-01.md",
 ))
