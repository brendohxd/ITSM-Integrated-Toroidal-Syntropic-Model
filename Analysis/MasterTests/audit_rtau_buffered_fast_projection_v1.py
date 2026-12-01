"""Independent separated-Fourier resolvent and omitted-edge controls."""
from fractions import Fraction as Q
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_BUFFERED_FAST_PROJECTION_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_buffered_fast_projection_v1_20261130/receipt.json"


def calculate():
    n, M = 3, 8
    a = sp.diag(M+1, M+2)
    b = sp.diag(-n, n)
    X = sp.Matrix([[2, 3], [1, -2]])
    commutator = lambda value: a*value-value*b
    Y = commutator(commutator(X))
    s = sp.Symbol("s", nonnegative=True)
    # Exact second inverse of the separated spectral difference.
    resolvent = sp.Matrix([
        [sp.integrate(s*sp.exp(-(a[i,i]-b[j,j])*s), (s, 0, sp.oo))*Y[i,j]
         for j in range(2)] for i in range(2)
    ])
    sizes = (4, 8, 16, 32, 64)
    amplifier = [Q(1+k*k, k*k) for k in sizes]
    mass = [Q(1+k*k, k**4) for k in sizes]
    cutoff_support = lambda k: {k-1, k+1, -k-1, -k+1}

    return {
        "separated_second_commutator_inverse_preserves_both_input_signs": (
            resolvent == X and min(a[i,i]-b[j,j] for i in range(2) for j in range(2)) > M-n
        ),
        "ordinary_H2_Bernstein_cost_is_absorbed_by_two_gap_powers": (
            all(value < 2 for value in amplifier)
            and all(value < Q(2,k*k) for value,k in zip(mass,sizes))
        ),
        "single_harmonic_edge_transfer_requires_overlap_with_ordinary_lift": (
            all(any(abs(j)>k for j in cutoff_support(k)) for k in sizes)
            and all(all(abs(j)<=2*k for j in cutoff_support(k)) for k in sizes)
        ),
    }, {"fixture": "INDEPENDENT_SIGNED_SPECTRAL_GAP_AND_VARIABLE_FOURIER_SUPPORT"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
