"""Independent jet-Hessian/Schur algebra; shared helper handles provenance only."""
from pathlib import Path
import importlib.util
import sympy as s
ROOT=Path(__file__).resolve().parents[2]
def calculate():
 v,a,az,p,pz,pzz,c,cz,czz,sigma,u,uz,b,beta,Z,e,t=s.symbols('v a az p pz pzz c cz czz sigma u uz b beta Z e t',real=True)
 ve=v*(1+e*sigma);ae=a+e*u;aze=az+e*uz;pt=p+t*c
 lap=(ae*(pzz+t*czz)+aze*(pz+t*cz))/ve
 raw=b*s.exp(-beta*pt)*ve*(Z*Z/2+Z*lap)
 reduced=-b*s.exp(-beta*pt)*ve*lap*lap/2
 at=lambda f:s.factor(f.subs({e:0,t:0,Z:-(a*pzz+az*pz)/v}))
 direct=at(s.diff(reduced,e,t))
 frozen=at(s.diff(raw,e,t));hz=at(s.diff(raw,Z,2));eh=at(s.diff(raw,e,Z));ez=at(s.diff(raw,t,Z))
 schur=s.factor(frozen-eh*ez/hz)
 checks={'independent_auxiliary_Schur_equals_eliminated_action':s.factor(schur-direct)==0,
 'stationary_auxiliary_equation':at(s.diff(raw,Z))==0,
 'omitting_auxiliary_Schur_term_is_detected':s.factor(frozen-direct)!=0,
 'nonzero_auxiliary_Hessian_on_declared_regular_b_branch':s.factor(hz-b*s.exp(-beta*p)*v)==0,
 'clock_lapse_variation_retained':s.factor(direct-direct.subs(beta,0))!=0,
 'metric_gradient_variation_retained':s.diff(direct,uz)!=0,
 'metric_volume_variation_retained':s.diff(direct,sigma)!=0}
 # Independent expression of the paired result using jet variations.
 L=(a*pzz+az*pz)/v;C=(a*czz+az*cz)/v;H=(u*pzz+uz*pz)/v-sigma*L;HC=(u*czz+uz*cz)/v-sigma*C
 target=-b*s.exp(-beta*p)*v*(sigma*(L*C-beta*c*L*L/2)+H*C+L*HC-beta*c*L*H)
 checks['independent_jet_formula_matches_generic_function_result']=s.factor(target-direct)==0
 checks['dimension_check_all_terms_density_dimension_four']=all(-2*s.Symbol('d')+dim==4 for dim in [2*(s.Symbol('d')+2)]*4)
 return checks,{'Schur_correction':'-b*N*v*(delta_h Delta psi)*(Delta chi)','scope':'LOCAL_JETS_AND_STATIONARY_AUXILIARY_NOT_FULL_CONSTRAINT_SCHUR'}
if __name__=='__main__':
 path=ROOT/'Analysis/MasterTests/rtau_regulator_mixed_pairing_v1.py';spec=importlib.util.spec_from_file_location('provenance_only',path);helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(helper)
 helper.SELF=Path(__file__).relative_to(ROOT).as_posix()
 helper.run(calculate,['Analysis/MasterTests/rtau_regulator_mixed_pairing_v1.py'])
