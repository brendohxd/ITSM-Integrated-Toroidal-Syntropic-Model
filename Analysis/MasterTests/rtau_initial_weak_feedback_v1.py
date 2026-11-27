"""Actual prepared initial coefficients and compatible-range a priori feedback."""
from fractions import Fraction
from pathlib import Path
import importlib.util,json,math
import mpmath as mp
from rtau_component_record_v1 import run,ROOT
from rtau_density_chart_bridge_v1 import endpoint,exp_upper

SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_INITIAL_WEAK_FEEDBACK_V1_SPEC_2026-11-25.md'
PARENT='Analysis/MasterTests/outputs/rtau_other_planar_operator_v2_20261125/receipt.json'
LIFT='Analysis/MasterTests/outputs/rtau_strong_constraint_lift_v4_20261104/receipt.json'
ALPHA='Analysis/MasterTests/outputs/rtau_strong_density_normal_form_v2_20261103/receipt.json'
FORCE='Analysis/MasterTests/outputs/rtau_actual_force_pair_v2_20261105/receipt.json'
WEAK='Analysis/MasterTests/outputs/rtau_weak_joint_range_audit_v2_20261125/receipt.json'
FACTORY='Analysis/MasterTests/r4c1_canonical_density_factory_v1.py'
EXTRA=[LIFT,ALPHA,FORCE,WEAK,FACTORY,'Analysis/MasterTests/rtau_density_chart_bridge_v1.py',
 'Analysis/MasterTests/test_01_r4c1_rtau_periodic_numerical_v1.py']


def load(rel):
    spec=importlib.util.spec_from_file_location('actual_initial_weak_feedback_environment',ROOT/rel)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod


def calculate():
    env=load(FACTORY).prepare()
    mp.mp.dps=100;mp.iv.dps=60;iv=mp.iv;J=env['J']
    lo=lambda x:mp.mpf(iv.mpf(x)._mpi_[0]);hi=lambda x:mp.mpf(iv.mpf(x)._mpi_[1]);ab=lambda x:max(abs(lo(x)),abs(hi(x)))
    binval=lambda x:[list(t) for t in iv.mpf(x)._mpi_]
    decode=lambda x:iv.mpf([mp.mpf(tuple(t)) for t in x])
    y,_=env['state'](J.variable(iv.mpf([0,hi(2*iv.pi)])),True,[0,0,0])
    # These coefficients depend only on zeroth state jets and first metric gradients.
    # No statement about a third physical shift derivative is made here.
    N,vol,gamma,Ki,_=env['geometry'](y[:14],y[28:42])
    material=[a-b for a,b in zip(y[14:28],env['lie'](y[:14],y[28:42],y[42:45],y[45:48]))]
    M=(N*vol).c[0]
    R=iv.sqrt(sum((iv.mpf(ab(material[i].c[0]/M))**2 for i in (2,4,5)),iv.mpf(0)))
    proper=(y[26]-y[44]*y[40])/N
    spatial=y[40];Vz=y[8]
    rest=[Ki[i][2]*spatial+y[6+i]*(proper+Vz*spatial/(gamma+1)) for i in range(3)]
    h=[[y[0],y[1],y[2]],[y[1],y[3],y[4]],[y[2],y[4],y[5]]]
    dot=sum((h[i][j]*rest[i]*y[6+j] for i in range(3) for j in range(3)),J(0)).c[0]
    pars=env['env']['env']['exact'];rat=lambda x:iv.mpf(int(x.p))/int(x.q)
    force=json.loads((ROOT/FORCE).read_text());Y=decode(force['coefficient_controls_binary']['positive_Y'])
    assert lo(Y)>0
    fp=rat(pars['K_Q'])*gamma.c[0]*(gamma*proper+Vz*spatial).c[0]-3*rat(pars['A'])*iv.sqrt(Y)*dot
    Pi=iv.mpf(ab(vol.c[0]*fp))
    Rq=endpoint(binval(R)[1]);Piq=endpoint(binval(Pi)[1])
    lift=json.loads((ROOT/LIFT).read_text());normal=json.loads((ROOT/ALPHA).read_text())
    G0=endpoint(lift['constants_binary']['trace_H1'][0][1])
    alpha0=endpoint(normal['bounds_binary']['alpha'][1])
    r=Fraction(1,13000);eps=Fraction(1,1000)
    E={k:exp_upper(k*r) for k in (2,4,6,10)}
    s1=eps*(Fraction(1,29)+Fraction(2,31));s2=eps*(Fraction(1,29)+Fraction(4,31))
    Dweak=E[4]*s1+E[6]*(s2+r*s1)
    PA=E[2]*(1+2*E[10])
    B=E[2]*alpha0+E[6]*Rq*PA*Piq
    G=E[2]*G0
    feedback=G*B*Dweak
    checks={
      'actual_initial_measure_positive':lo(M)>0,
      'actual_initial_force_branch_positive':lo(Y)>0,
      'actual_initial_metric_rate_bound_finite':mp.isfinite(hi(R)) and Rq>=0,
      'actual_initial_total_force_momentum_bound_finite':mp.isfinite(hi(Pi)) and Piq>=0,
      'corrected_lift_V4_source_order':lift['input_order'][0]=='corrected_density_L2' and lift['density_coordinate']=='Sigma=rho+e_force+b*Z**2/2',
      'old_lift_has_147_local_controls':lift['passed']==lift['total']==147,
      'actual_initial_weak_feedback_strict':0<=feedback<1,
      'zero_modes_and_range_not_removed':lift['compatible_range']=='Original transverse means, longitudinal weighted range and independent I/U1 charge tangents REQUIRED',
    }
    constants=dict(R_old=Rq,Pi_old=Piq,G0_old=G0,alpha0_old=alpha0,
                   s1=s1,s2=s2,r=r,PA_bound=PA,B_clock_bound=B,
                   auxiliary_gradient_bound=Dweak,trace_bound=G,feedback=feedback)
    if feedback<1:constants['a_priori_trace_gain']=G/(1-feedback)
    rounded={k:str(Fraction(math.ceil(v*10**9),10**9)) for k,v in constants.items() if k not in ('r','s1','s2')}
    return checks,{
      'rational_constants':{k:str(v) for k,v in constants.items()},
      'upward_rounded_constants':rounded,
      'rate_interval_binary':binval(R),'force_momentum_interval_binary':binval(Pi),
      'scope':'ACTUAL_PREPARED_INITIAL_COMPATIBLE_RANGE_APRIORI_BOUND_AND_HOMOGENEOUS_UNIQUENESS',
      'arbitrary_source_existence':'NOT_ESTABLISHED',
      'generic_future_inverse':'NOT_ESTABLISHED',
      'positive_time_domain':'NOT_ESTABLISHED',
      'clock_mean_and_global_charges':'RETAINED',
    }


if __name__=='__main__':run(calculate,SELF,SPEC,PARENT,EXTRA)
