from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run
from rtau_predictor_defect_v1 import OUT, SPEC

SELF=Path(__file__).relative_to(ROOT).as_posix()
PARENT=OUT+"rtau_predictor_defect_v1_20261201/receipt.json"


def calculate():
    t, v, a, c=s.symbols("t v a c", real=True)
    # A curved constraint graph supporting a tangent action rate at every point.
    k=s.symbols("k", real=True)
    phi=s.Matrix([k,a*k*k])
    tangent=phi.diff(k)
    speed=v+c*k
    exact_rate=tangent*speed
    predictor=phi.subs(k,t*v)
    defect=predictor.diff(t)-exact_rate.subs(k,t*v)
    return {
        "tangent_defect_cancels_at_prepared_root": defect.subs(t,0)==s.zeros(2,1),
        "true_rate_drift_remains_after_exact_spatial_constraint_reconstruction": (
            s.expand(defect[0])==-c*t*v
            and s.expand(defect[1])==-2*a*c*t**2*v**2
        ),
        "omitted_graph_derivative_creates_extra_residual": (
            s.expand(defect[1]-(-exact_rate[1].subs(k,t*v)))==2*a*t*v**2
        ),
    }, {"scope":"EXACT_CURVED_GRAPH_EVOLUTION_RESIDUAL_CONTROL"}


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT)
