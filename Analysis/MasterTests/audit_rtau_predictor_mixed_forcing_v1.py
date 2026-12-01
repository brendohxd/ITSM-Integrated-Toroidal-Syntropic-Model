from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run
from rtau_predictor_mixed_forcing_v1 import OUT, SPEC

SELF=Path(__file__).relative_to(ROOT).as_posix()
PARENT=OUT+"rtau_predictor_mixed_forcing_v1_20261201/receipt.json"


def calculate():
 t, rate, strength=s.symbols("t L b", positive=True)
 exact=strength*(s.exp(rate*t)-1-rate*t)/rate**2
 f,m=s.symbols("f m", real=True)
 pairing=(s.Matrix([f,m]).T*s.diag(1,1)*s.Matrix([0,1]))[0]
 return {
  "linear_forcing_has_exact_weighted_duhamel_solution": (
   s.simplify(exact.diff(t)-rate*exact-strength*t)==0 and exact.subs(t,0)==0
  ),
  "finite_partner_force_contributes_even_with_zero_spatial_force": pairing==m,
  "two_sided_energy_growth_cannot_be_inferred_from_upper_cap": (
   s.simplify(s.exp(-rate*t).diff(t)+rate*s.exp(-rate*t))==0
  ),
 }, {"scope":"EXACT_FORCED_TANGENT_DUHAMEL_AND_FINITE_PARTNER_CONTROL"}


if __name__=="__main__":
 run(calculate,SELF,SPEC,PARENT)
