from pathlib import Path
import sympy as s

from rtau_component_record_v1 import ROOT, run
from rtau_material_green_work_v1 import OUT,SPEC

SELF=Path(__file__).relative_to(ROOT).as_posix()
PARENT=OUT+"rtau_material_green_work_v1_20261201/receipt.json"


def calculate():
 x,t=s.symbols("x t",real=True)
 V,b,phi=(s.Function(name)(t,x) for name in ("V","b","phi"))
 D=lambda u:s.diff(u,x)
 T=lambda u:s.diff(u,t)-b*D(u)
 Td=lambda u:s.diff(u,t)-D(b*u)
 P=lambda u:-D(V*D(u))
 stiff=T(V)+V*D(b)
 # Periodic finite fixture with nonconstant normalized density, source and shift.
 v=1+t*s.cos(x)/4
 f=1+2*t+s.sin(x)+t*s.cos(x)
 shift=s.sin(x)/3
 avg=lambda u:s.integrate(s.expand_trig(u),(x,0,2*s.pi))/(2*s.pi)
 mean=avg(v*f)/avg(v)
 nu=s.diff(v,t)-D(shift*v)
 material=s.diff(f,t)-shift*D(f)
 correction=nu*(f-mean)-v*avg(nu*(f-mean))/avg(v)
 material_of_density=s.diff(v*(f-mean),t)-D(shift*v*(f-mean))
 expected=v*(material-avg(v*material)/avg(v))+correction
 # The output constant is fixed by the inherited mean, not by P.
 sample_phi=s.cos(x)
 removed=avg(shift*D(sample_phi))
 return {
  "exact_density_elliptic_commutator_keeps_stiffness_advection_sign": s.expand(Td(P(phi))-P(T(phi))+D(stiff*D(phi)))==0,
  "nonconstant_density_fixture_retains_normalized_mean_and_its_derivative": (
   s.trigsimp(s.expand(material_of_density-expected))==0 and s.simplify(avg(correction))==0
  ),
  "advected_mean_correction_cannot_be_dropped": removed==-s.Rational(1,6),
 }, {"scope":"EXACT_MATERIAL_COMMUTATOR_AND_PERIODIC_WEIGHTED_MEAN_CONTROL"}


if __name__=="__main__":
 run(calculate,SELF,SPEC,PARENT)
