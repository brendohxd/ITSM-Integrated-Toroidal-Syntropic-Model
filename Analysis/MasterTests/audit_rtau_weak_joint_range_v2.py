"""Separate exact-matrix positivity and real-trigonometric flux audit."""
from itertools import combinations
from pathlib import Path
import sympy as s
from rtau_component_record_v1 import run,ROOT

SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_WEAK_JOINT_RANGE_V1_SPEC_2026-11-25.md'
PARENT='Analysis/MasterTests/outputs/rtau_weak_joint_range_v2_20261125/receipt.json'


def calculate():
    u=s.Matrix([s.Rational(1,2),1,2,3])
    T=s.diag(*u)-u*u.T/sum(u)
    upper=max(u)*s.eye(4)-T
    psd=lambda M:all(M.extract(ind,ind).det()>=0 for n in range(1,5) for ind in combinations(range(4),n))
    checks={'exact_flux_matrix_positive_semidefinite':psd(T),
            'exact_flux_matrix_operator_upper':psd(upper),
            'exact_flux_matrix_constant_kernel':T*s.ones(4,1)==s.zeros(4,1),
            'exact_flux_matrix_rank_three':T.rank()==3}
    z=s.symbols('z',real=True)
    mean=lambda f:s.simplify(s.integrate(s.expand_trig(s.expand(f)),(z,0,2*s.pi))/(2*s.pi))
    inva=2+s.cos(z)/7
    r=-s.Rational(1,6)+s.cos(2*z)/12+s.sin(z)/5-s.sin(3*z)/15
    k=s.Rational(1,6)
    checks['independent_flux_constant_periodicity']=mean(inva*(r+k))==0
    checks['independent_omitted_flux_constant_mean']=mean(inva*r)==-s.Rational(1,3)
    f=1+s.sin(z)/3+s.cos(2*z)/5
    g=s.cos(z)*f
    checks['independent_compatible_weighted_source']=mean(g)==0
    checks['independent_flux_derivative_identity']=s.trigsimp(s.diff(r,z)+s.diff(s.sin(z)*f,z)-g)==0
    bad=1+s.cos(z)/3
    checks['independent_incompatible_source']=mean(s.cos(z)*bad)==s.Rational(1,6)
    return checks,{'audit_scope':'EXACT_MATRIX_PSD_AND_SEPARATE_REAL_TRIGONOMETRIC_FLUX','physical_admission':'NOT_ESTABLISHED','actual_background_time_tube':'OPEN'}


if __name__=='__main__':run(calculate,SELF,SPEC,PARENT)
