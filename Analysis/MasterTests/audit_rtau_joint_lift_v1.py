"""Independent general metric derivative and periodic flux integration checks."""
from pathlib import Path
import sympy as s
from rtau_component_record_v1 import run
from rtau_joint_lift_v1 import SPEC,PARENT
SELF=Path(__file__).resolve().relative_to(Path(__file__).resolve().parents[2]).as_posix()
def calculate():
 A,B,C,m1,m2,c,f=s.symbols('A B C m1 m2 c f',real=True)
 G=s.Matrix([[A,B],[B,C]]);m=s.Matrix([m1,m2]);h=(G+m*m.T/c).row_join(m).col_join(m.T.row_join(s.Matrix([[c]])))
 k=(G*f).row_join(s.zeros(2,1)).col_join(s.zeros(1,3));hi=h.inv()
 km=(m.T*G.inv()*m)[0]/c**2;kap=hi[2,2];sigma=s.simplify(s.trace(hi*k)/2);dk=s.factor(-(hi*k*hi)[2,2])
 checks={'independent_full_metric_trace_variation':sigma==f,
 'independent_inverse_metric_variation':s.factor(dk+km*f)==0,
 'independent_conductivity_variation':s.factor(sigma*kap+dk-f/c)==0,
 'mixed_modulus_deletion_changes_response':s.factor(dk)!=0}
 # Analytic real-trigonometric flux integration, independent of Laurent code.
 z=s.symbols('z',real=True);inv_a=2+s.cos(z)/7;flux=s.cos(z)+2*s.sin(z)/3;constant=-s.Rational(1,28)
 derivative=s.expand_trig(inv_a*(flux+constant))
 integral=s.integrate(derivative,(z,0,2*s.pi))/(2*s.pi)
 checks['independent_flux_periodicity']=s.simplify(integral)==0
 checks['omitted_flux_constant_nonzero_mean']=s.simplify(s.integrate(inv_a*flux,(z,0,2*s.pi))/(2*s.pi))!=0
 # Density/volume conversion is compulsory and is not the old corrected w map.
 M,rho,beta,chi,drho=s.symbols('M rho beta chi drho')
 expr=M*drho+M*rho*(f-beta*chi)
 checks['scalar_density_conversion_keeps_measure_response']=s.diff(expr,f)==M*rho and s.diff(expr,chi)==-M*rho*beta
 checks['scalar_density_not_canonical_density']=s.expand(expr-M*drho)!=0
 return checks,{'scope':'GENERAL_METRIC_AND_WEIGHTED_INVERSE_DEPENDENCIES','complete_ordinary_lift':'OPEN'}
if __name__=='__main__':run(calculate,SELF,SPEC,PARENT,['Analysis/MasterTests/rtau_joint_lift_v1.py'])
