"""V2: polynomial omission assertion; V1 and its failed receipt are retained."""
from pathlib import Path
import sympy as s
from rtau_component_record_v1 import run, ROOT

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = 'Theory/Gates/RES-001/RES001_RTAU_DENSITY_CHART_BRIDGE_V1_SPEC_2026-11-25.md'
PARENT = 'Analysis/MasterTests/outputs/rtau_density_chart_bridge_audit_v1_20261125/receipt.json'
EXTRA = ['Theory/Gates/RES-001/RES001_RTAU_REGULATOR_MIXED_PAIRING_V2_REPORT_2026-11-24.md',
 'Analysis/MasterTests/rtau_compensated_auxiliary_bridge_v1.py',
 'Analysis/MasterTests/outputs/rtau_compensated_auxiliary_bridge_v1_20261125/receipt.json',
 'Theory/Gates/RES-001/RES001_RTAU_COMPENSATED_AUXILIARY_BRIDGE_V1_FAILURE_2026-11-25.md']


def calculate():
    b,M,Z,L,e=s.symbols('b M Z L e')
    dM,dZ,dL,C,lap,R=s.symbols('dM dZ dL C lap R')
    reg = b*M*(Z*Z/2+Z*L)
    compensation = b*M*Z*Z/2
    factor = b*M*Z*(Z+L)
    checks = {'exact_off_constraint_compensated_regulator':s.expand(reg+compensation-factor)==0}
    direct = s.diff((reg+compensation).subs({M:M+e*dM,Z:Z+e*dZ,L:L+e*dL},simultaneous=True),e).subs(e,0)
    tangent = s.expand(direct.subs(L,-Z))
    checks['on_background_tangent_defect_retained'] = s.expand(tangent-b*M*Z*(dZ+dL))==0
    checks['constraint_tangent_cancels_regulator'] = s.expand(tangent.subs(dL,lap+C+R).subs(dZ,-lap-C-R))==0
    omitted = s.expand(tangent.subs(dL,lap).subs(dZ,-lap-C-R))
    checks['omitting_metric_auxiliary_response_is_detected'] = s.expand(omitted+b*M*Z*(C+R))==0 and omitted!=0
    checks['off_constraint_regulator_not_discarded'] = s.expand(reg+compensation)!=0
    eliminated_reg = reg.subs(Z,-L)
    eliminated_compensation = compensation.subs(Z,-L)
    checks['eliminate_then_compensate'] = s.expand(eliminated_reg+eliminated_compensation)==0
    dreg = s.diff(eliminated_reg,M)*dM+s.diff(eliminated_reg,L)*dL
    dcomp = s.diff(eliminated_compensation,M)*dM+s.diff(eliminated_compensation,L)*dL
    checks['separate_eliminated_variation_cancels'] = s.expand(dreg+dcomp)==0
    checks['both_measure_terms_are_retained'] = s.diff(dreg,dM)==-b*L*L/2 and s.diff(dcomp,dM)==b*L*L/2
    kappa,chi2,metric=s.symbols('kappa chi2 metric')
    clock = b*M*Z*kappa*chi2
    auxterm = b*M*Z*(-kappa*chi2-metric)
    checks['raw_clock_second_derivative_cancels_with_auxiliary'] = s.expand(clock+auxterm+b*M*Z*metric)==0
    checks['raw_clock_second_derivative_cannot_be_kept_alone'] = s.diff(clock+auxterm,chi2)==0 and s.diff(clock,chi2)!=0
    return checks,{
        'scope':'GENERAL_PLANAR_REGULATOR_COMPENSATION_ON_BACKGROUND_AND_TANGENT_AUXILIARY_CONSTRAINT',
        'other_action_clock_momentum_feedback':'RETAINED_NOT_BOUNDED_HERE',
        'generic_joint_inverse':'NOT_ESTABLISHED',
        'physical_admission':'NOT_ESTABLISHED',
    }


if __name__=='__main__':
    run(calculate,SELF,SPEC,PARENT,EXTRA)
