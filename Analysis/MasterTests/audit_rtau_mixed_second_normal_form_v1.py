"""Independent finite Laurent algebra with nonconstant coefficients and means."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_MIXED_SECOND_NORMAL_FORM_V1_SPEC_2026-11-29.md"
PARENT = "Analysis/MasterTests/outputs/rtau_mixed_second_normal_form_v1_20261129/receipt.json"


def calculate():
    u = sp.Symbol("u", nonzero=True)
    diag = sp.diag(2+u+1/u, sp.Matrix([[1,u],[-1/u,3]]))
    A = sp.diag(0, sp.Matrix([[0,2],[-3,0]]))
    C = sp.Matrix([[0, u, 1/u], [1+u, 0, 0], [2-1/u, 0, 0]])
    B = diag-C*A+A*C
    D = lambda x: x.applyfunc(lambda item: sp.expand(sp.I*u*sp.diff(item,u)))
    M = lambda x: x.applyfunc(lambda item: sp.expand(item).coeff(u,0))

    def primitive(item):
        value = 0
        for term in sp.Add.make_args(sp.expand(item)):
            mode = term.as_powers_dict().get(u,0)
            if mode:
                value += term/(sp.I*mode)
        return sp.expand(value)

    P = lambda x: x.applyfunc(primitive)
    T = lambda x: x+sp.I*P(C*x)
    G = lambda x: -A*D(D(x))-sp.I*B*D(x)
    Gd = lambda x: -A*D(D(x))-sp.I*diag*D(x)
    f = sp.Matrix([2+u+u**-2, 3+u**2, 1-2/u])
    F, H = C*A,C*B
    loc = sp.I*D(F)+sp.I*A*D(C)+H-diag*C
    remainder = (loc*f-2*sp.I*M(D(F)*f)-sp.I*P(D(D(F))*f)
                 -M(H*f)-P(D(H)*f)+diag*M(C*f))
    Af, Bo, Bf = A[1:,1:], diag[:1,:1], diag[1:,1:]
    L = loc[1:,:1]
    K = -Af.inv()*L
    Kfull = sp.zeros(3)
    Kfull[1:, :1] = K
    change = lambda x: P(P(Kfull*x))
    reverse = lambda v: sp.Matrix([0,*v])
    second = change(Gd(f))-Gd(change(f))
    expected_fo = (-L*f[:1,:]-Af * M(K*f[:1,:])
                   +sp.I*Bf*P(K*f[:1,:])-sp.I*P(K*Bo*f[:1,:])
                   +sp.I*P(P(D(K*Bo)*f[:1,:])))
    speed = 1+u+1/u
    advection = change(speed*D(f))-speed*D(change(f))
    expected_advection = P(speed*Kfull*f)-P(P(D(speed*Kfull)*f))-speed*P(Kfull*f)
    zero = sp.zeros(3,1)
    return {
        "first_exact_composition_on_periodic_Laurent_data": (
            T(G(f))-Gd(T(f))-remainder
        ).applyfunc(sp.expand) == zero,
        "normal_form_second_cancels_reverse_multiplier_and_keeps_rank_mean": (
            second-reverse(expected_fo)
        ).applyfunc(sp.expand) == zero,
        "omitting_second_rank_mean_changes_acting_operator": (
            Af*M(K*f[:1,:])
        ).applyfunc(sp.expand) != sp.zeros(2,1),
        "two_primitives_preserve_means_and_nilpotence_on_variable_product": (
            M(change(f)) == zero and change(change(f)) == zero
        ),
        "shift_commutator_matches_independent_end_to_end_composition": (
            advection-expected_advection
        ).applyfunc(sp.expand) == zero,
    }, {"scope": "NONCONSTANT_EXACT_LAURENT_PRINCIPAL_AND_SHIFT_CONTROL"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
