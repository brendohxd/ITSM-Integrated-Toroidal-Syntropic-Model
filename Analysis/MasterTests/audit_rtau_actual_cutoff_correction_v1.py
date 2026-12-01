"""Separate high-band Sobolev and translated-inverse commutator controls."""
from fractions import Fraction as Q
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ACTUAL_CUTOFF_CORRECTION_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_actual_cutoff_correction_v1_20261130/receipt.json"


def calculate():
    D = sp.diag(-3*sp.I, sp.I, 5*sp.I)
    M = sp.Matrix([[3, 1, 0], [2, 4, 1], [0, 1, 5]])
    B = sp.Matrix([[1, 3, 0], [0, 2, 1], [0, 0, 2]])
    comm = lambda X: D*X-X*D
    inv = M.inv()
    inv_rate = -inv*comm(M)*inv
    inv_second = 2*inv*comm(M)*inv*comm(M)*inv-inv*comm(comm(M))*inv
    K = B*inv
    K_rate = comm(B)*inv+B*inv_rate
    K_second = comm(comm(B))*inv+2*comm(B)*inv_rate+B*inv_second

    n0 = 9
    admissible = (9, 10, 17, 32)
    ratio_bound = all(Q(1, 1+k*k) <= Q(1, 1+n0*n0) for k in admissible)
    ellipticity = all(
        Q(k**4, (1+k*k)**2) >= Q(n0**4, (1+n0*n0)**2) for k in admissible
    )
    return {
        "first_two_commutators_of_inverse_match_exact_finite_conjugation": (
            comm(inv) == inv_rate and comm(comm(inv)) == inv_second
        ),
        "schur_correction_has_the_full_translated_second_product_rule": (
            comm(K) == K_rate and comm(comm(K)) == K_second
            and K_second != comm(comm(B))*inv
        ),
        "high_band_absorption_and_second_order_ellipticity_are_uniform": (
            ratio_bound and ellipticity and Q(1, 1+n0*n0) < Q(1, 80)
        ),
    }, {"fixture": "INDEPENDENT_INVERSE_COMMUTATOR_AND_EXACT_HIGH_BAND_SOBOLEV"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
