"""Independent scalar differential and Fourier edge controls."""
from fractions import Fraction as Q
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_discrete_fast_recovery_v1_20261130/receipt.json"


def multiply(left, right):
    result = {}
    for j, a in left.items():
        for k, b in right.items():
            result[j+k] = result.get(j+k, 0) + a*b
    return result


def norm(f, order):
    return sum((1+k*k)**order*a*a for k, a in f.items())


def calculate():
    z = sp.Symbol("z", real=True)
    v, m, o = 2+z/5, 3+z/4, 1+z/3
    u = sp.Function("u")(z)
    P = lambda f: -(v*f.diff(z)).diff(z)
    B = lambda f: o*P(m*f)
    B_adjoint = lambda f: m*P(o*f)
    S0 = lambda f: f - (m*o*v*f.diff(z)).diff(z)
    delta = sp.expand(u+B_adjoint(B(u))-S0(S0(u)))

    stiffness = {-1: Q(1, 6), 0: 1, 1: Q(1, 6)}
    coercive, rejects_edge, different_orders = [], [], []
    for n in (4, 8, 16, 32):
        state = {-n: Q(1, n**3), n: Q(1, n**3),
                 1-n: Q(1, (n-1)**3), n-1: Q(1, (n-1)**3)}
        w = {k: -k*k*a for k, a in state.items()}
        rate = multiply(stiffness, w)
        projected = {k: a for k, a in rate.items() if abs(k) <= n}
        pairing = sum((1+k*k)*a*projected.get(k, 0) for k, a in w.items())
        coercive.append(pairing > Q(2, 3)*norm(w, 1))
        rejects_edge.append(rate[n+1] != 0)
        different_orders.append(norm(w, 0)*n*n < 2*norm(w, 1))
    return {
        "independent_variable_scalar_graph_order_two_difference": (
            delta.coeff(u.diff(z, 4)) == delta.coeff(u.diff(z, 3)) == 0
            and delta != 0
        ),
        "variable_positive_multiplier_has_coercive_compressed_pairing": all(coercive),
        "coercivity_survives_nonzero_first_omitted_edge": all(rejects_edge),
        "finite_residual_repair_can_be_bound_at_the_lower_test_order": all(different_orders),
    }, {"fixture": "INDEPENDENT_VARIABLE_GRAPH_SQUARE_AND_EXACT_FOURIER_COERCIVITY"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
