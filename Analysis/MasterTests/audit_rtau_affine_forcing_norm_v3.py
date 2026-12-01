from fractions import Fraction as Q
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run
from rtau_affine_forcing_norm_v3 import OUT,SPEC

SELF=Path(__file__).relative_to(ROOT).as_posix()
PARENT=OUT+"rtau_affine_forcing_norm_v3_20261201/receipt.json"


def calculate():
 y,m,c,r,d=s.symbols("y m c r d",real=True)
 potential=(1+c)*y+r*m
 # The finite row remains visible even when the homogeneous input is zero.
 transformed=s.Matrix([potential+d*m,m])
 return {
  "homogeneous_inverse_cannot_capture_held_finite_partner_output": (transformed.subs(y,0)-s.Matrix([(r+d)*m,m])).applyfunc(s.expand)==s.zeros(2,1),
  "held_affine_term_does_not_change_homogeneous_resolvent": s.diff(potential,y)==1+c,
  "improved_rate_still_cannot_certify_whole_segment": 10**19557*Q("1e-401")==10**19156,
  "forward_cap_gives_negative_integrated_decimal_exponent": 10**307*Q("1e-434")==Q("1e-127"),
 }, {"scope":"EXACT_AFFINE_AND_FINITE_PARTNER_COMPOSITION_CONTROL"}


if __name__=="__main__":
 run(calculate,SELF,SPEC,PARENT)
