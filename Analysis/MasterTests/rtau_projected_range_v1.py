"""Exact row-level compatibility and symmetry controls; no physical mode claim."""
from pathlib import Path
import sympy as s
from rtau_component_record_v1 import run,ROOT
from rtau_range_rows_v1 import momentum,clock_density,phase_charge,residual_rows

SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_SPEC_2026-11-25.md'
PARENT='Analysis/MasterTests/outputs/rtau_projected_joint_solve_v1_20261125/receipt.json'
EXTRA=['Analysis/MasterTests/rtau_range_rows_v1.py',
 'Theory/Gates/RES-001/RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md',
 'Theory/Gates/RES-001/RES001_RTAU_PLANAR_CURRENT_OPERATOR_V2_REPORT_2026-11-19.md']


def calculate():
    x=s.symbols('x',nonzero=True);Q=s.Rational
    E=lambda f:s.expand(s.cancel(f));D=lambda f:E(s.I*x*s.diff(f,x))
    def terms(f):
        out=list(s.Add.make_args(E(f)))
        assert all(s.simplify(t/x**t.as_powers_dict().get(x,0)).is_constant(x) for t in out)
        return out
    mean=lambda f:E(sum(t for t in terms(f) if t.as_powers_dict().get(x,0)==0))
    P=lambda f:E(sum(t/(s.I*t.as_powers_dict().get(x,0)) for t in terms(f) if t.as_powers_dict().get(x,0)!=0))
    zero=lambda M:all(E(v)==0 for v in M)
    cs=(x+x**-1)/2;sn=(x-x**-1)/(2*s.I)
    t=cs/10;G=s.Matrix([[2,2*t],[2*t,3+2*t*t]])
    Gi=s.Matrix([[Q(1,2)+t*t/3,-t/3],[-t/3,Q(1,3)]])
    c=Q(3,2);m=s.Matrix([Q(1,7),-Q(1,9)])
    h=(G+m*m.T/c).row_join(m).col_join(m.T.row_join(s.Matrix([[c]])))
    K=Gi.row_join(-Gi*m/c).col_join((-m.T*Gi/c).row_join(s.Matrix([[1/c+(m.T*Gi*m)[0]/c**2]])))
    A=s.diag(1,1,Q(1,2))*K;B=s.diag(1,1,2)*h
    rho=1+cs/50;Omega=s.diag(rho,rho,rho*rho)
    known=s.Matrix([1+sn/23,2+cs/29,3+(x*x-x**-2)/(62*s.I)])
    flux=s.Matrix([cs/11,sn/13,(x*x+x**-2)/34+(x**3-x**-3)/(38*s.I)])
    g=flux.applyfunc(D);eta=s.Matrix([Q(1,37),-Q(2,41),Q(3,43)])
    good=momentum(A,B,Omega,rho,g,known,eta,mean,P,E)
    raw=(B.T*good['momentum']+known).applyfunc(D)-g
    checks={
      'positive_mixed_metric_inverse':zero(h*K-s.eye(3)) and E(G.det())==6,
      'weighted_normalizer_nonsingular':good['normalizer'].det()!=0,
      'compatible_momentum_local_rows':zero(raw),
      'retained_weighted_momentum_means':zero(good['mean_defect']),
      'compatible_momentum_range_zero':zero(good['momentum_range']),
      'ordinary_means_do_not_replace_prescribed_weights':not zero(good['momentum'].applyfunc(mean)-eta),
    }
    constants=s.Matrix([Q(1,11),-Q(1,13),Q(1,17)])
    badg=g+constants
    bad=momentum(A,B,Omega,rho,badg,known,eta,mean,P,E)
    badraw=(B.T*bad['momentum']+known).applyfunc(D)-badg
    checks['incompatible_momentum_exported']=zero(bad['momentum_range']-constants)
    checks['incompatible_local_defect_exact']=zero(badraw-bad['expected_local_defect'])
    checks['projected_momentum_does_not_admit_bad_input']=not zero(badraw)
    checks['longitudinal_profile_not_constant']=E(badraw[2]+constants[2])!=0
    # Auxiliary row control on the exact weak-range fixture.
    inva=2+cs/7;a=1/inva;v=a;baux=sn;vlap=D(baux)
    f=1+cs/3;gaux=E(vlap*f);r=E(-baux*f+P(gaux))
    k=-mean(inva*r)/mean(inva);chi=P(inva*(r+k))
    local=E(D(a*D(chi))/v+D(baux*f)/v-f*vlap/v)
    checks['auxiliary_mean_residual_exported']=mean(gaux)==Q(1,6)
    checks['auxiliary_original_row_defect_exported']=E(local+mean(gaux)/v)==0 and local!=0
    # Independent clock charge rows, retaining the physical density measure.
    M=1+cs/7;volume=1+sn/11;physical_rho=1+sn/19
    density=lambda w,clock:clock_density(M,volume,physical_rho,Q(1,5),Q(3,5),Q(1,1000),Q(5,11),sn/13,Q(2,5),w,0,0,0,clock,0,0,0)
    checks['zero_mean_w_does_not_imply_fixed_clock_charge']=mean(cs)==0 and mean(density(cs,0))==Q(1,14)
    checks['clock_mean_not_a_charge_substitute']=mean(density(0,Q(1,17)))==-Q(2,85)
    u=1+cs/17;vv=sn/19;pu=2+(x*x-x**-2)/(46*s.I);pv=3+(x*x+x**-2)/58
    du=-vv;dv=u;dpu=-pv;dpv=pu
    dQ=phase_charge(u,vv,pu,pv,du,dv,dpu,dpv)
    dj=E(dpu*D(u)+pu*D(du)+dpv*D(vv)+pv*D(dv))
    checks['nonzero_U1_symmetry_tangent']=du!=0 and dv!=0 and dpu!=0 and dpv!=0
    checks['U1_charge_symmetry_tangent']=E(dQ)==0
    checks['U1_momentum_source_symmetry_tangent']=dj==0
    checks['U1_configuration_invariant']=E(2*u*du+2*vv*dv)==0
    checks['U1_momentum_invariant']=E(2*pu*dpu+2*pv*dpv)==0
    checks['U1_spatial_current_invariant']=E(du*D(vv)+u*D(dv)-dv*D(u)-vv*D(du))==0
    badphase=phase_charge(u,vv,pu,pv,0,0,0,1)
    rows=residual_rows(gaux,badg,density(cs,0),badphase,mean)
    checks['all_six_residuals_retained']=rows['auxiliary']==Q(1,6) and rows['momentum']==list(constants) and rows['clock_charge']==Q(1,14) and rows['phase_charge']==1
    return checks,{
      'bad_auxiliary_residual':'1/6','bad_momentum_residuals':['1/11','-1/13','1/17'],
      'bad_clock_charge_residual':'1/14','bad_phase_charge_residual':'1',
      'symmetry_control':'GLOBAL_U1_UNQUOTIENTED_NOT_A_NEW_PROPAGATING_MODE',
      'scope':'EXPLICIT_LINEAR_RESIDUAL_ROWS_AND_OMISSION_SENSITIVE_COMPONENT_CONTROLS',
      'nonlinear_or_physical_background_admission':'OPEN',
      'evolving_domain':'OPEN',
    }


if __name__=='__main__':run(calculate,SELF,SPEC,PARENT,EXTRA)
