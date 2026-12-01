from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run

SELF=Path(__file__).relative_to(ROOT).as_posix()
OUT="Analysis/MasterTests/outputs/"
GATE="Theory/Gates/RES-001/"
SPEC=GATE+"RES001_RTAU_MATERIAL_GREEN_WORK_V1_SPEC_2026-12-01.md"
PARENT=OUT+"rtau_affine_forcing_norm_audit_v3_20261201/receipt.json"
AFFINE=OUT+"rtau_affine_forcing_norm_v3_20261201/receipt.json"
MIXED=OUT+"rtau_full_mixed_energy_actual_ball_v1_20261201/receipt.json"
FIRST=OUT+"rtau_first_mixed_change_neighborhood_v1_20261201/receipt.json"
SECOND=OUT+"rtau_second_change_on_actual_ball_v2_20261201/receipt.json"


def details(path):
 return json.loads((ROOT/path).read_bytes())["details"]


def calculate():
 affine,mixed,first,second=map(details,(AFFINE,MIXED,FIRST,SECOND))
 c=10**280
 b=10**147
 h1_product=16
 v=10**4
 v_rate=10**8
 # Includes the relative density factor nu/v and stiffness rate W.
 density_relative=h1_product*v*(v_rate+2*h1_product*b*v)
 stiffness=v_rate+2*h1_product*b*v
 raw_green=4
 fixed_mean_factor=3
 p_norm=h1_product*v
 density_projection=64*density_relative*p_norm
 stiffness_flux=h1_product*stiffness
 output_mean=2*b
 mass=(h1_product*(c+h1_product*b*c))*c+b
 potential=Q(affine["raw_source_to_adapted_affine_potential_upper"])+6*10**60
 geometry=fixed_mean_factor*raw_green*(density_projection+stiffness_flux)+output_mean+h1_product*mass
 source=geometry*potential
 transform=Q(first["first_change_mixed_norm_upper"])*Q(second["change_and_inverse_mixed_norm_upper"])
 incoming=Q(affine["incoming_recovery_upper"])
 work=4*10**8*transform*incoming*source
 return {
  "density_and_flux_transport_fit_the_actual_coefficient_caps": (
   density_relative<10**160 and stiffness<10**160 and mass<10**712
  ),
  "spatial_potential_with_original_finite_inputs_is_small_enough_for_reuse": potential<10**126,
  "geometric_and_normalization_source_uses_only_H1_potential_norm": source<10**841,
  "same_transformed_energy_geometric_work_is_bounded": (
   work<10**1400 and Q(mixed["mixed_relative_energy_and_finite_partner_work_upper"])>10**1400
  ),
 }, {
  "scope":"SECOND_FORCE_ROW_GEOMETRIC_GREEN_COMMUTATOR_WORK_ON_ORIGINAL_BALL",
  "geometric_source_upper_in_incoming_norm":"1e841",
  "geometric_energy_work_relative_upper":"1e1400",
  "material_source_G_TF_and_other_coupled_work":"OPEN",
 }


if __name__=="__main__":
 run(calculate,SELF,SPEC,PARENT,(AFFINE,MIXED,FIRST,SECOND,
  GATE+"RES001_RTAU_WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_PROJECTED_GREEN_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
  GATE+"RES001_RTAU_AFFINE_FORCING_NORM_V3_REPORT_2026-12-01.md",
 ))
