"""Independent periodic nonconformal witness for the momentum-rate solve."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_WEAK_MOMENTUM_REMAINDER_RATE_V1_SPEC_2026-11-30.md"
PARENT = (
    "Analysis/MasterTests/outputs/"
    "rtau_weak_momentum_remainder_rate_v1_20261130/receipt.json"
)


def calculate():
    u, t = sp.symbols("u t", nonzero=True)
    cosine, sine = (u+1/u)/2, (u-1/u)/(2*sp.I)
    ez = sp.Matrix([0,0,1])

    def D(value):
        return sp.I*u*sp.diff(value,u)

    def mean(value):
        return sp.expand(sp.cancel(value)).coeff(u,0)

    def average(vector):
        return vector.applyfunc(mean)

    def primitive(value):
        terms = sp.Add.make_args(sp.expand(sp.cancel(value)))
        modes = [(term, term.as_powers_dict()[u]) for term in terms if term.has(u)]
        return sum(term/(sp.I*power) for term,power in modes)

    def at_start(value):
        return value.subs(t,0).applyfunc(sp.cancel)

    inverse_metric = sp.Matrix([
        [2+(1+t)*cosine/8, sine/9, 1/sp.Integer(8)],
        [sine/9, 2, cosine/9],
        [1/sp.Integer(8), cosine/9, 3+(1+2*t)*sine/5],
    ])
    U = sp.diag(1,1,sp.Rational(1,2))*inverse_metric
    inv_mean = average(U).inv()
    lead = U*sp.Matrix([cosine, t+sine, t*cosine])
    free = cosine+t*sine
    local = sp.Matrix([t*cosine, sine/3, 1+t*cosine])
    primitive_source = (1+t)*cosine
    constant = sp.Matrix([1+t, 2-t, 1+t*t])
    exact = U*(local+ez*primitive_source+constant)
    means = average(lead*free+exact)
    ell = sp.Matrix([0,0,(1+t)*cosine/10])
    full_source = D(primitive_source)
    known = full_source-ell.dot(exact)

    def normalize(value):
        return U*(value-inv_mean*average(U*value))

    def feedback(rate):
        return normalize(ez*primitive(rate))

    mean_forcing = U*inv_mean*(means-average(lead*free))
    rhs = normalize(local)+feedback(known+ell.dot(exact))+mean_forcing
    known_derivative = sp.diff(known,t)+sp.diff(ell,t).dot(exact)
    coefficient_rate = sp.diff(rhs,t)-feedback(ell.dot(sp.diff(exact,t))+known_derivative)
    actual_rate = sp.diff(exact,t)
    solved_rate = coefficient_rate+feedback(known_derivative)+feedback(ell.dot(actual_rate))
    return {
        "direct_nonconformal_constraint_supplies_original_source_and_means": (
            at_start(D(U.inv()*exact-local)-ez*full_source) == sp.zeros(3,1)
            and at_start(average(lead*free+exact)-means) == sp.zeros(3,1)
            and mean(full_source) == 0
        ),
        "normalized_integral_solve_matches_direct_periodic_witness": (
            at_start(exact-rhs) == sp.zeros(3,1)
        ),
        "differentiated_solve_matches_direct_rate": (
            at_start(actual_rate-solved_rate) == sp.zeros(3,1)
        ),
        "dropping_feedback_or_original_mean_rate_changes_answer": (
            at_start(feedback(ell.dot(actual_rate))) != sp.zeros(3,1)
            and at_start(U*inv_mean*sp.diff(means,t)) != sp.zeros(3,1)
        ),
        "full_rate_preserves_differentiated_compatibility": (
            sp.cancel(sp.diff(mean(known+ell.dot(exact)),t)) == 0
        ),
    }, {"fixture": "NONCONFORMAL_WEIGHTED_PERIODIC_LAURENT_MOMENTUM_LIFT"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
