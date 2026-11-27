"""Independent rational over-enclosure of actual initial feedback ingredients."""
from fractions import Fraction
from pathlib import Path
import json
from rtau_component_record_v1 import run,ROOT

SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC='Theory/Gates/RES-001/RES001_RTAU_INITIAL_WEAK_FEEDBACK_V1_SPEC_2026-11-25.md'
PARENT='Analysis/MasterTests/outputs/rtau_initial_weak_feedback_v1_20261125/receipt.json'


def calculate():
    data=json.loads((ROOT/PARENT).read_text())['details']
    c={k:Fraction(v) for k,v in data['rational_constants'].items()}
    # For 0<=x<1, exp(x)<=1/(1-x), a different and coarser rational bound.
    r=c['r'];E=lambda k:1/(1-k*r)
    D=E(4)*c['s1']+E(6)*(c['s2']+r*c['s1'])
    PA=E(2)*(1+2*E(10))
    B=E(2)*c['alpha0_old']+E(6)*c['R_old']*PA*c['Pi_old']
    G=E(2)*c['G0_old'];q=G*B*D
    ep=lambda t:(-1 if t[0] else 1)*Fraction(t[1])*Fraction(2)**t[2]
    checks={
      'independent_rate_endpoint':ep(data['rate_interval_binary'][1])==c['R_old'],
      'independent_momentum_endpoint':ep(data['force_momentum_interval_binary'][1])==c['Pi_old'],
      'independent_coarse_auxiliary_upper':D>=c['auxiliary_gradient_bound'],
      'independent_coarse_momentum_projection_upper':PA>=c['PA_bound'],
      'independent_coarse_clock_feedback_upper':B>=c['B_clock_bound'],
      'independent_coarse_trace_upper':G>=c['trace_bound'],
      'independent_coarse_feedback_upper':q>=c['feedback'],
      'independent_coarse_feedback_below_one':q<1,
      'a_priori_gain_identity':c['a_priori_trace_gain']*(1-c['feedback'])==c['trace_bound'],
      'incompatible_sources_still_not_admitted':data['arbitrary_source_existence']=='NOT_ESTABLISHED',
    }
    return checks,{'independent_coarse_feedback_rational':str(q),'independent_feedback_less_than_one':q<1,'scope':'ENDPOINT_AND_RATIONAL_INEQUALITY_AUDIT_NOT_INDEPENDENT_ACTION_IMPLEMENTATION'}


if __name__=='__main__':run(calculate,SELF,SPEC,PARENT)
