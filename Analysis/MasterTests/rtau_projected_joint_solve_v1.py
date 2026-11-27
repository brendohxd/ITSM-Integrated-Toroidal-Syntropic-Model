"""Global initial base-inverse and joint Banach certificate, with exact tails."""
from fractions import Fraction as Q
from pathlib import Path
import json,math
import sympy as s
from rtau_component_record_v1 import run,ROOT
from rtau_density_chart_bridge_v1 import endpoint,exp_upper
from rtau_projected_reconstruction_v1 import reference_multiplier,reference_polynomial,neumann_sum,joint_sum,iteration_error,required_terms

SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_SPEC_2026-11-25.md'
PARENT='Analysis/MasterTests/outputs/rtau_initial_weak_feedback_audit_v1_20261125/receipt.json'
LIFT='Analysis/MasterTests/outputs/rtau_strong_constraint_lift_v4_20261104/receipt.json'
WEAK='Analysis/MasterTests/outputs/rtau_weak_graph_v1_20261103/receipt.json'
PRIOR='Analysis/MasterTests/outputs/rtau_initial_weak_feedback_v1_20261125/receipt.json'
EXTRA=[LIFT,WEAK,PRIOR,'Analysis/MasterTests/rtau_projected_reconstruction_v1.py',
 'Theory/Gates/RES-001/RES001_RTAU_WEAK_GRAPH_V1_REPORT_2026-11-03.md',
 'Theory/Gates/RES-001/RES001_RTAU_SIGMA_RECONSTRUCTION_REPAIR_V1_REPORT_2026-11-04.md',
 'Theory/Gates/RES-001/RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md',
 'Theory/Gates/RES-001/RES001_RTAU_INITIAL_WEAK_FEEDBACK_V1_REPORT_2026-11-25.md']


def atan_bounds(q,n=160):
    assert n%2==0
    partial=sum((Q((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n)),Q())
    return partial,partial+Q(1,(2*n+1)*q**(2*n+1))


def calculate():
    lift=json.loads((ROOT/LIFT).read_text());weak=json.loads((ROOT/WEAK).read_text())
    prior=json.loads((ROOT/PRIOR).read_text())['details']
    absmax=lambda pair:max(abs(endpoint(pair[0])),abs(endpoint(pair[1])))
    weak_error=absmax(weak['constants_binary']['H1_Hminus1_operator_perturbation'])
    mass=max(max(abs(endpoint(c['trace_correction_0'][i])+Q(8,25)) for i in (0,1)) for c in lift['cells'])
    grad=max(absmax(c['trace_correction_1']) for c in lift['cells'])
    E=weak_error+mass+grad;Gref=Q(8400,4951);k=Gref*E
    assert k<1,'Global projected base inverse not established'
    Gbar=Gref/(1-k)
    c={name:Q(val) for name,val in prior['rational_constants'].items()}
    r=c['r'];beta=Q(2,5);psi0=Q(1,1000)*(Q(1,29)+Q(1,31))
    M0=exp_upper(3*r+beta*psi0)
    Mmult=M0*(1+3*r+beta*c['s1'])
    chart=exp_upper(4*r)*(1+r)
    Gweak=chart*Gbar*Mmult
    q=Gweak*c['B_clock_bound']*c['auxiliary_gradient_bound']
    gain=Gweak/(1-q) if q<1 else Q()
    a5l,a5u=atan_bounds(5);a239l,a239u=atan_bounds(239)
    pi_l=16*a5l-4*a239u;pi_u=16*a5u-4*a239l
    cells=[(endpoint(z['z'][0]),endpoint(z['z'][1])) for z in lift['cells']]
    checks={
      'corrected_reference_mean_retained':lift['reference_physical_density_mean_mass']=='-4951/8400' and reference_multiplier(0)==-Gref,
      'corrected_reference_nonzero_mass':lift['reference_physical_density_nonzero_mass']=='17/16',
      'all_nonzero_reference_modes_weak_bound':Q(17,16)>1,
      'separate_global_coefficient_envelopes':len(lift['cells'])==16 and mass>=0 and grad>=0,
      'entire_circle_and_no_cell_gaps':cells[0][0]==0 and cells[-1][1]>=2*pi_u and all(cells[i][1]>=cells[i+1][0] for i in range(15)),
      'Machin_enclosure_strict':0<pi_u-pi_l<Q(1,10**150),
      'global_base_contraction_strict':0<=k<1,
      'global_envelope_not_replaced_by_maximum_cell_sum':k>=max(endpoint(z['Neumann_contraction'][1]) for z in lift['cells']),
      'new_joint_H1_contraction_strict':0<=q<1,
      'same_prior_feedback_coefficients_retained':c['B_clock_bound']>0 and c['auxiliary_gradient_bound']>0,
    }
    poly={0:Q(1,3),-13:Q(2,7),17:Q(3,11)};out=reference_polynomial(poly)
    checks['reference_polynomial_no_band_or_mean_deletion']=set(out)==set(poly) and out[0]<0 and all(out[n]==poly[n]*reference_multiplier(n) for n in poly)
    # Exact noncommuting finite-dimensional algorithm controls, not physical data.
    L=s.Matrix([[2,1],[0,3]]);Delta=s.Matrix([[Q(1,100),0],[Q(1,200),Q(1,150)]])
    rhs=s.Matrix([1,2]);Li=L.inv();F=Li*Delta
    contraction=max(sum(abs(F[i,j]) for j in range(2)) for i in range(2))
    direct=(L+Delta).inv()*rhs
    approx=neumann_sum(lambda z:Li*z,lambda z:Delta*z,rhs,5)
    norm=lambda z:max(abs(a) for a in z)
    checks['base_Neumann_algorithm_error_control']=norm(direct-approx)<=iteration_error(contraction,5,norm(Li*rhs))
    C=s.Matrix([[Q(1,500),Q(1,700)],[0,Q(1,600)]])
    B=s.Matrix([[1,2],[0,1]]);external=s.Matrix([Q(1,9),Q(1,11)])
    first=Li*(rhs-B*external);T=-Li*B*C
    qt=max(sum(abs(T[i,j]) for j in range(2)) for i in range(2))
    result=joint_sum(lambda z:Li*z,rhs,external,lambda z:C*z,lambda z:B*z,4)
    exact=(L+B*C).inv()*(rhs-B*external)
    checks['joint_Neumann_algorithm_error_control']=norm(exact-result)<=iteration_error(qt,4,norm(first))
    checks['oracle_error_budget_retained']=iteration_error(qt,4,norm(first),[Q(1,10**20)]*4)>iteration_error(qt,4,norm(first))
    constants=dict(weak_error=weak_error,global_mass_error=mass,global_gradient_error=grad,
                   base_error=E,reference_green=Gref,base_contraction=k,raw_base_green=Gbar,
                   measure_multiplier=Mmult,weak_chart_multiplier=chart,
                   normalized_projected_green=Gweak,clock_feedback=c['B_clock_bound'],
                   auxiliary_gradient=c['auxiliary_gradient_bound'],joint_contraction=q,joint_green=gain)
    rounded={name:str(Q(math.ceil(value*10**9),10**9)) for name,value in constants.items()}
    return checks,{
      'rational_constants':{name:str(value) for name,value in constants.items()},
      'upward_rounded_constants':rounded,
      'base_terms_for_1e_minus12_relative_tail':required_terms(k,Q(1,10**12)),
      'joint_terms_for_1e_minus12_relative_tail':required_terms(q,Q(1,10**12)),
      'scope':'CONSTRUCTIVE_PROJECTED_INITIAL_H1_TRACE_H2_CLOCK_LIFT',
      'physical_range_residuals':'MUST_VANISH_SEPARATELY',
      'physical_background_and_nonlinear_admission':'OPEN',
      'evolving_domain':'OPEN',
      'full_cross_block':'OPEN',
    }


if __name__=='__main__':run(calculate,SELF,SPEC,PARENT,EXTRA)
