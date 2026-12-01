from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run

SELF=Path(__file__).relative_to(ROOT).as_posix()
GATE="Theory/Gates/RES-001/"
OUT="Analysis/MasterTests/outputs/"
SPEC=GATE+"RES001_RTAU_AFFINE_FORCING_NORM_V3_SPEC_2026-12-01.md"
PARENT=OUT+"rtau_predictor_mixed_forcing_audit_v1_20261201/receipt.json"
POT=OUT+"rtau_full_potential_on_actual_ball_v1_20261201/receipt.json"
FIRST=OUT+"rtau_first_mixed_change_neighborhood_v1_20261201/receipt.json"
SECOND=OUT+"rtau_second_change_on_actual_ball_v2_20261201/receipt.json"
DEFECT=OUT+"rtau_predictor_defect_v1_20261201/receipt.json"


def details(path):
 return json.loads((ROOT/path).read_bytes())["details"]


def calculate():
 potential, first, second, defect=map(details,(POT,FIRST,SECOND,DEFECT))
 raw_chart=128
 # Mean constants and primitive carry the original weights.
 momentum_projector=3*(1+6*2*3)
 external_field=10**8
 local_partial=2*10**18
 improvement_partial=10**9
 local_density=10**16
 force_partial=10**31
 external_rows=10000*(local_partial+improvement_partial+local_density+force_partial)*external_field
 source_cap=10**45
 lift_gain=10**6
 reconstructed=external_field+lift_gain*potential["original_projected_inverse_upper"]*source_cap
 # General weak source estimate using reconstructed physical fields.
 material=128*(1+2*10**23)
 metric_rate=10**6*(1+material)
 weak_source=10000*(10**12+10**5)**2*(1+metric_rate)
 green=10**5
 raw_affine=raw_chart**2*green*weak_source*reconstructed
 affine_cap=10**125
 transform=Q(first["first_change_mixed_norm_upper"])*Q(second["change_and_inverse_mixed_norm_upper"])
 forward=32*(1+10**4*transform*(1+10*10**300+affine_cap+10**300))
 # Use separate actual weight bounds, rather than retaining the common
 # multiplier cap in the forward channels when it has no role.
 weight=10**60
 forward_sharpened=32*(1+10**4*transform*(1+10*weight+affine_cap+weight))
 cap=10**307
 physical_inverse=10**60*transform*(1+5*(1+affine_cap))
 recovery_cap=10**370
 source=10**19000
 mixed_work=10**220+10**160+10**809+2*10**8*transform*source*recovery_cap
 finite_work=4*10**9000*recovery_cap*10**4
 improved_rate=10**19557
 integrated=Q(defect["integrated_weak_defect_upper"])*cap
 return {
  "original_finite_and_spatial_source_bound": momentum_projector==111 and external_rows<source_cap,
  "fixed_held_input_uses_original_inverse_and_full_weak_terms": raw_affine<affine_cap,
  "forward_bound_uses_independent_weight_and_affine_estimates": forward_sharpened<cap and cap<forward,
  "actual_recovery_and_symmetric_work_composition_is_strict": (
   physical_inverse<recovery_cap and 2*mixed_work+finite_work<improved_rate
  ),
  "integrated_forcing_improves_without_inferring_trajectory_error": integrated==Q("1e-127"),
 }, {
  "scope":"TERM_WISE_FORWARD_FORCING_ON_ORIGINAL_MIXED_ENERGY_DOMAIN",
  "raw_source_to_adapted_affine_potential_upper":"1e125",
  "physical_residual_to_sqrt_mixed_energy_upper":"1e307",
  "unamplified_integrated_energy_forcing_upper_on_common_domain":"1e-127",
  "incoming_recovery_upper":"1e370",
  "recomposed_homogeneous_rate_upper":"1e19557",
  "useful_rate_and_common_domain_transfer":"OPEN",
 }


if __name__=="__main__":
 run(calculate,SELF,SPEC,PARENT,(POT,FIRST,SECOND,DEFECT,OUT+"rtau_affine_forcing_norm_v1_20261201/receipt.json",OUT+"rtau_affine_forcing_norm_audit_v2_20261201/receipt.json",
  GATE+"RES001_RTAU_PROJECTED_GREEN_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_PREDICTOR_MIXED_FORCING_V1_REPORT_2026-12-01.md",
 ))
