from pathlib import Path
import sympy as s

from rtau_component_record_v1 import ROOT, run
from rtau_reciprocal_potential_rate_v1 import OUT,SPEC

SELF=Path(__file__).relative_to(ROOT).as_posix()
PARENT=OUT+"rtau_reciprocal_potential_rate_v1_20261201/receipt.json"


def calculate():
 A,B,K,C=s.symbols("A B K C",commutative=False)
 X,Y,Rx,Ry,H=s.symbols("X Y Rx Ry H",commutative=False)
 tx=A*Y+Rx
 # H is the moving operator plus held ordinary and finite input rates.
 tphi=K*tx+C*(-B*X+Ry)+H
 tyhat=-B*X+Ry+tphi
 ell=s.expand((1+C)*tphi-K*tx-C*tyhat-H)
 # Projected reciprocal P at two modes, including its constant kernel.
 pr=s.diag(0,4)
 c=s.Matrix([[0,0],[s.Rational(1,20),s.Rational(1,25)]])
 x=s.Matrix([0,1])
 y=s.Matrix([0,1])
 work=(y.T*(-c*pr*x))[0]
 return {
  "noncommuting_actual_block_identity_cancels_implicit_derivative": ell==0,
  "treating_the_Y_column_as_constant_in_time_would_lose_cross_work": work==-s.Rational(4,25),
  "constant_kernel_requires_the_original_periodic_mean": pr*s.Matrix([1,0])==s.zeros(2,1),
 }, {"scope":"NONCOMMUTING_RATE_IDENTITY_AND_RECIPROCAL_CROSS_WORK_CONTROL"}


if __name__=="__main__":
 run(calculate,SELF,SPEC,PARENT)
