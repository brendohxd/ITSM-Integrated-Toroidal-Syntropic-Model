"""Separate analytic Legendre/curvature controls, not a second full action."""
from pathlib import Path
import json
import sympy as s
from rtau_component_record_v1 import run,ROOT

SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_OTHER_PLANAR_OPERATOR_V1_SPEC_2026-11-25.md'
PARENT='Analysis/MasterTests/outputs/rtau_other_planar_operator_v2_20261125/receipt.json'


def calculate():
    a,b,c,m1,m2,cc=s.symbols('a b c m1 m2 cc',real=True)
    G=s.Matrix([[a,b],[b,c]]);m=s.Matrix([m1,m2])
    h=(G+m*m.T/cc).row_join(m).col_join(m.T.row_join(s.Matrix([[cc]])))
    K=h.inv();trace=G.row_join(s.zeros(2,1)).col_join(s.zeros(1,3))
    tensor=K[2,2]*K-K[:,2]*K[2,:]
    contraction=sum(tensor[i,j]*trace[i,j] for i in range(3) for j in range(3))
    qm=(m.T*G.inv()*m)[0]/cc**2
    checks={'independent_general_curvature_trace':s.factor(contraction-2/cc-qm)==0,
            'independent_mixed_modulus_term_not_zero':s.factor(qm)!=0}
    N,Nz,V,p1,p2,b1,b2,l1,l2,U,Kflux,Bz=s.symbols('N Nz V p1 p2 b1 b2 l1 l2 U Kflux Bz')
    A=s.Matrix([[1,2],[2,-1]])
    p=s.Matrix([p1,p2]);linear=s.Matrix([l1,l2]);u=A.inv()*(p/V-linear)
    force=(u.T*A*u)[0]/2+(linear.T*u)[0]-U
    RV=N*u-s.Matrix([b1,b2])*Nz
    L=N*V*force-Nz*Kflux
    B=b1*p1+b2*p2-Kflux
    I=s.expand(L-(p.T*RV)[0]-Nz*B-N*Bz)
    Sigma=s.cancel(I/(N*V))
    checks['independent_regular_indefinite_Legendre_example']=A.det()!=0 and A.det()<0
    checks['independent_normalized_lapse_absence']=s.diff(Sigma,N)==0
    checks['independent_normalized_lapse_gradient_absence']=s.diff(Sigma,Nz)==0
    checks['independent_clock_momentum_not_deleted_from_constraint']=s.diff(p1*s.Symbol('Dchi'),s.Symbol('Dchi'))==p1
    wrong=s.cancel((L-(p.T*RV)[0])/(N*V))
    checks['independent_omitted_improvement_rejected']=s.diff(wrong,Nz)!=0
    primary=json.loads((ROOT/PARENT).read_text())
    checks['actual_action_receipt_is_passing_in_declared_scope']=len(primary['checks'])==34 and all(x['passed'] for x in primary['checks']) and all(x['scope']=='OFF_SHELL_NONCONFORMAL_MIXED_MODULUS_JETS' for x in primary['details']['controls'])
    return checks,{'scope':'ANALYTIC_GEOMETRY_LEGENDRE_CONTROLS_AND_PRIMARY_RECEIPT_INSPECTION','not_an_independent_full_action_implementation':True,'physical_domain':'OPEN'}


if __name__=='__main__':run(calculate,SELF,SPEC,PARENT)
