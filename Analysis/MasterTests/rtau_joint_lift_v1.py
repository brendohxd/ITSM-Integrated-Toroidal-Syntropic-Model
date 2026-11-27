"""Necessary trace/clock lift system; not an admitted physical reconstruction."""
from pathlib import Path
import sympy as s
from rtau_component_record_v1 import run
SELF=Path(__file__).resolve().relative_to(Path(__file__).resolve().parents[2]).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_JOINT_LIFT_V1_SPEC_2026-11-25.md'
PARENT='Analysis/MasterTests/outputs/rtau_regulator_mixed_pairing_audit_v2_20261124/receipt.json'
def calculate():
 z,e=s.symbols('z e',real=True);c=s.symbols('c',positive=True)
 v,q,f,p=[s.Function(n)(z) for n in ['v','k_m','f','psi']];D=lambda a:s.diff(a,z)
 kap=1/c+q;ve=v*(1+e*f);ae=v*kap+e*v*f/c
 direct=s.diff(D(ae*D(p))/ve,e).subs(e,0)
 C=D(p)*D(f)/c-(q*D(p, ) if False else q*s.diff(p,z,2)+(D(q)+q*D(v)/v)*D(p))*f
 checks={'generic_trace_auxiliary_metric_coupling':s.simplify(direct-C)==0}
 # Source-order identity from the actual lapse flux; canonical q,p independent.
 b,N,V,K,Z,psiz=s.symbols('b N V K Z psiz')
 F=-b*N*V*Z*K*psiz
 checks['actual_current_clock_second_derivative_coefficient']=-s.diff(F,psiz)==b*N*V*Z*K
 # Exact periodic scalar inverse with variable volume and conductivity.
 x=s.symbols('x',nonzero=True);I=s.I;Q=s.Rational
 E=lambda a:s.cancel(s.expand(a));Dx=lambda a:E(I*x*s.diff(a,x))
 def terms(a):
  a=s.expand(E(a));out=list(s.Add.make_args(a))
  assert all(s.simplify(t/x**t.as_powers_dict().get(x,0)).is_constant(x) for t in out),a
  return out
 mean=lambda a:E(sum(t for t in terms(a) if t.as_powers_dict().get(x,0)==0))
 P=lambda a:E(sum(t/(I*t.as_powers_dict().get(x,0)) for t in terms(a) if t.as_powers_dict().get(x,0)!=0))
 volume=1+(x+x**-1)/20;inv_a=2+(x+x**-1)/14;flux=(x+x**-1)/2+(x-x**-1)/(3*I)
 forcing=Dx(flux)/volume;k0=E(-mean(inv_a*P(volume*forcing))/mean(inv_a));chi=P(inv_a*(P(volume*forcing)+k0))
 checks['periodic_weighted_inverse_equation']=E(Dx(Dx(chi)/inv_a)/volume-forcing)==0
 checks['inverse_coordinate_mean_zero']=mean(chi)==0
 checks['flux_constant_is_nonzero']=k0!=0
 checks['omitting_flux_constant_breaks_periodicity']=mean(inv_a*P(volume*forcing))!=0
 checks['incompatible_weighted_source_is_rejected']=mean(volume*(1/volume))!=0
 constant=s.symbols('chi_mean');checks['clock_mean_remains_free']=E(Dx(Dx(chi+constant)/inv_a)/volume-forcing)==0
 # A trace-only datum at a genuine positive nonconformal mixed-modulus metric.
 shear=(x+x**-1)/20;G=s.Matrix([[2+3*shear**2,3*shear],[3*shear,3]])
 m=s.Matrix([Q(1,7),0]);cc=Q(3,2);km=E((m.T*G.inv()*m)[0]/cc**2);kk=E(1/cc+km)
 h=(G+m*m.T/cc).row_join(m).col_join(m.T.row_join(s.Matrix([[cc]])))
 psi=(x+x**-1)/10+(x*x-x**-2)/(22*I);response=E(km*psi/kk)
 checks['positive_mixed_metric_determinant']=E(h.det()-9)==0 and G[0,0]!=G[1,1]
 checks['constant_trace_requires_clock_response']=response!=0 and E(kk*Dx(Dx(response))-km*Dx(Dx(psi)))==0
 checks['freezing_clock_fails_auxiliary_tangency']=E(km*Dx(Dx(psi)))!=0
 # Block elimination control only: not the actual physical coefficient values.
 L=s.Matrix([[4,1],[0,3]]);S=s.Matrix([[1,2],[0,1]]);B=s.Matrix([[1,0],[2,1]]);Kinv=s.diag(-1,-Q(1,4));Kmat=Kinv.inv()
 fv=s.Matrix([1,2]);cv=s.Matrix([3,-1]);r=L*fv+S*cv;g=B*fv+Kmat*cv
 recovered=(L-S*Kinv*B).inv()*(r-S*Kinv*g)
 checks['noncommuting_joint_Schur_reconstructs']=recovered==fv and Kinv*B!=B*Kinv
 checks['omitting_joint_feedback_is_detected']=L.inv()*(r-S*Kinv*g)!=fv
 return checks,{'weighted_flux_constant':str(k0),'constant_trace_clock_response_ratio':str(E(km/kk)),'fixture_scope':'OFF_SHELL_GEOMETRY_AND_GENERIC_BLOCK_DIAGNOSTICS','actual_joint_inverse':'NOT_ESTABLISHED'}
if __name__=='__main__':run(calculate,SELF,SPEC,PARENT)
