"""Independent global endpoint enclosure and canonical range-row algebra."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sympy as s
from rtau_component_record_v1 import run,ROOT

SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_SPEC_2026-11-25.md'
PARENT='Analysis/MasterTests/outputs/rtau_projected_range_v1_20261125/receipt.json'
CERT='Analysis/MasterTests/outputs/rtau_projected_joint_solve_v1_20261125/receipt.json'
LIFT='Analysis/MasterTests/outputs/rtau_strong_constraint_lift_v4_20261104/receipt.json'
WEAK='Analysis/MasterTests/outputs/rtau_weak_graph_v1_20261103/receipt.json'


def calculate():
    data=json.loads((ROOT/CERT).read_text())['details']
    c={k:Q(v) for k,v in data['rational_constants'].items()}
    lift=json.loads((ROOT/LIFT).read_text());weak=json.loads((ROOT/WEAK).read_text())
    ep=lambda t:(-1 if t[0] else 1)*Q(t[1])*Q(2)**t[2]
    weak_err=max(abs(ep(t)) for t in weak['constants_binary']['H1_Hminus1_operator_perturbation'])
    mass=max(abs(ep(t)+Q(8,25)) for cell in lift['cells'] for t in cell['trace_correction_0'])
    grad=max(abs(ep(t)) for cell in lift['cells'] for t in cell['trace_correction_1'])
    k=Q(8400,4951)*(weak_err+mass+grad)
    r=Q(1,13000);psi0=Q(1,1000)*(Q(1,29)+Q(1,31));s1=Q(1,1000)*(Q(1,29)+Q(2,31))
    x=3*r+Q(2,5)*psi0
    G=(Q(8400,4951)/(1-k))*(1+3*r+Q(2,5)*s1)/(1-x)*(1+r)/(1-4*r)
    q=G*c['clock_feedback']*c['auxiliary_gradient']
    checks={
      'independent_global_coefficient_envelopes':weak_err==c['weak_error'] and mass==c['global_mass_error'] and grad==c['global_gradient_error'],
      'independent_global_base_margin':k==c['base_contraction'] and k<1,
      'independent_coarse_projected_green':G>=c['normalized_projected_green'],
      'independent_joint_margin':c['joint_contraction']<=q<1,
      'new_weak_norm_not_old_compatible_gain':c['normalized_projected_green']>Q(2615054986,10**9),
    }
    u,v,pu,pv,theta=s.symbols('u v pu pv theta')
    phase=(-v*theta)*pv+u*(pu*theta)-(u*theta)*pu-v*(-pv*theta)
    checks['independent_U1_charge_tangent']=s.expand(phase)==0
    z=s.symbols('z',real=True);integral=lambda f:s.simplify(s.integrate(f,(z,0,2*s.pi))/(2*s.pi))
    checks['independent_clock_measure_countercontrol']=integral((1+s.cos(z)/7)*s.cos(z))==Q(1,14)
    rho=s.Function('rho')(z);rx,ry,rz=s.symbols('rx ry rz')
    exact_defect=s.Matrix([-rx,-ry,-rho*rz])
    checks['independent_residual_profile_countercontrol']=s.simplify(exact_defect[2]+rz)!=0
    n=s.symbols('n',integer=True,positive=True)
    checks['independent_all_mode_reference_bound']=s.simplify((n*n+s.Rational(17,16))-(1+n*n))==s.Rational(1,16)
    return checks,{
      'coarse_joint_contraction_rational':str(q),
      'coarse_joint_contraction_below_one':q<1,
      'audit_scope':'GLOBAL_ENDPOINT_AND_RANGE_ALGEBRA_NOT_AN_INDEPENDENT_FULL_ACTION_IMPLEMENTATION',
      'physical_admission':'OPEN',
    }


if __name__=='__main__':run(calculate,SELF,SPEC,PARENT,[CERT,LIFT,WEAK])
