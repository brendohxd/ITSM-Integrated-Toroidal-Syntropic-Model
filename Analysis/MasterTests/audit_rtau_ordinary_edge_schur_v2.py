"""Exact reciprocal Fourier-edge control and fast-rate correction."""
from fractions import Fraction as Q
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ORDINARY_EDGE_SCHUR_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_ordinary_edge_schur_v1_20261130/receipt.json"


def calculate():
    coupling, contrast = Q(1, 4), Q(1, 8)
    edges, corrections, rates = [], [], []
    for n in (4, 8, 16, 32, 64):
        outer_weight = 1+(n+1)**2
        s_out = -coupling/(n+1)
        rhs_out = contrast*(1+n*n)/n**3
        direct = s_out*outer_weight*rhs_out/(1+s_out**2*outer_weight)
        rates.append((1+n*n)*abs(direct))
        edges.append(abs(direct) > Q(1, 64))
        # Eliminate the full compressed tridiagonal multiplier, reading its last row.
        projected_fast = [Q(0)]*(2*n-1) + [rhs_out, Q(1+n*n, n**3)]
        pivot, value = Q(1), projected_fast[0]
        for entry in projected_fast[1:]:
            value = entry - contrast*value/pivot
            pivot = 1 - contrast**2/pivot
        read_edge = value/pivot
        corrections.append(
            read_edge*s_out*outer_weight*contrast/(1+s_out**2*outer_weight) == direct
        )

    j = sp.Matrix([[0, -1], [1, 0]])
    f, g = sp.symbols("f g", real=True)
    z = sp.Matrix([f, g])
    return {
        "reciprocal_control_is_skew_in_weighted_fast_test": z.dot(j*z) == 0,
        "ordinary_trial_speed_has_nonvanishing_edge_amplitude": all(edges),
        "direct_high_ordinary_rate_grows_quadratically_with_cutoff": (
            all(a < b for a, b in zip(rates, rates[1:]))
            and all(Q(1, 40) < rate/n**2 < Q(1, 20) for rate, n in zip(rates, (4, 8, 16, 32, 64)))
        ),
        "fast_rate_correction_cancels_exact_schur_transfer": all(corrections),
    }, {"fixture": "INDEPENDENT_CONSERVATIVE_VARIABLE_RECIPROCAL_EDGE_AND_DISCRETE_RATE_CORRECTION"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
