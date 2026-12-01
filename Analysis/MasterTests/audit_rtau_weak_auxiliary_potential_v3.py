from pathlib import Path
import sympy as s

from rtau_component_record_v1 import ROOT,run
from rtau_weak_auxiliary_potential_v2 import OUT,SPEC

SELF=Path(__file__).relative_to(ROOT).as_posix()
PARENT=OUT+"rtau_weak_auxiliary_potential_v2_20261201/receipt.json"


def calculate():
 n=s.symbols("n", integer=True,positive=True)
 x=s.symbols("x",real=True)
 forcing=n*s.sin(n*x)
 phi=s.sin(n*x)/n
 mean=lambda z:s.integrate(z,(x,0,2*s.pi))/(2*s.pi)
 weight=1+s.sin(x)/3
 sample=s.sin(x)
 projected_potential=sample-mean(weight*sample)
 A,B,C,P=s.symbols("A B C P",commutative=False)
 f,u,p=s.symbols("f u p",commutative=False)
 return {
  "fourier_weak_input_recovers_H1_but_does_not_fit_original_L2_target": (
   s.simplify(-s.diff(phi,x,2)-forcing)==0
   and s.simplify(mean(forcing**2)-n**2/2)==0
   and s.simplify(mean(phi**2+s.diff(phi,x)**2)-(1+n**-2)/2)==0
  ),
  "weighted_output_constant_survives_zero_ordinary_mean_input": (
   mean(weight*projected_potential)==0 and mean(projected_potential)==-s.Rational(1,6)
  ),
  "exact_block_split_preserves_induced_trace_and_auxiliary_rows": (
   s.expand(A*f+B*(u+p)-(A*f+B*u)-B*p)==0
   and s.expand(C*f+P*(u+p)-(C*f+P*u)-P*p)==0
  ),
 }, {"scope":"EXACT_FOURIER_AND_WEIGHTED_AUXILIARY_SPLIT_CONTROL"}


if __name__=="__main__":
 run(calculate,SELF,SPEC,PARENT,(OUT+"rtau_weak_auxiliary_potential_audit_v2_20261201/receipt.json",))
