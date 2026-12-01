"""Separate exact Fourier edge and integrated Ward controls."""
from fractions import Fraction
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_GALERKIN_WARD_DEFECT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_galerkin_ward_defect_v1_20261130/receipt.json"


def clock_flux(n, amplitude, epsilon):
    """Direct Laurent multiplication for D[(1 + epsilon*cos(z))*D Z]."""
    z = {-n: amplitude / 2, n: amplitude / 2}
    coefficient = {-1: epsilon / 2, 0: 1, 1: epsilon / 2}
    result = {}
    for m, a in coefficient.items():
        for k, b in z.items():
            result[m + k] = result.get(m + k, 0) - (m + k) * k * a * b
    return result


def squared_norm(coefficient, order):
    return sum((1 + k*k)**order * a*a for k, a in coefficient.items())


def calculate():
    epsilon = Fraction(1, 3)
    exact_edge, bounds, growing = [], [], []
    for n in (8, 16, 32, 64):
        full = clock_flux(n, Fraction(1, n**3), epsilon)
        full_rate = clock_flux(n, Fraction(1, n), epsilon)
        tail = {k: a for k, a in full.items() if abs(k) > n}
        tail_rate = {k: a for k, a in full_rate.items() if abs(k) > n}
        exact_edge.append(tail == {
            -(n + 1): -epsilon * Fraction(n + 1, 4*n**2),
            n + 1: -epsilon * Fraction(n + 1, 4*n**2),
        })
        bounds.append(
            squared_norm(tail, 0) < epsilon**2 / n**2
            and squared_norm(tail, 1) > epsilon**2 / 8
        )
        growing.append(squared_norm(tail_rate, 1) > epsilon**2 * n**4 / 8)

    z = sp.Symbol("z", real=True)
    constraint = sp.cos(z)
    residual = sp.sin(z)
    material_rate = 1 + sp.sin(z)
    frame_residual = sp.cos(2 * z)
    mean = lambda g: sp.integrate(sp.expand_trig(g), (z, 0, 2 * sp.pi)) / (2 * sp.pi)
    divergence = ((2 + sp.sin(z)) * constraint + (1 + sp.cos(z)) * frame_residual).diff(z)
    return {
        "independent_flux_convolution_exports_exact_first_omitted_mode": all(exact_edge),
        "low_tail_is_small_but_H1_tail_is_not": all(bounds),
        "time_tangent_edge_term_has_unbounded_H1_size": all(growing),
        "periodic_ward_means_keep_material_work_while_both_divergences_integrate_to_zero": (
            mean(divergence) == 0
            and mean(residual * material_rate + divergence) == sp.Rational(1, 2)
        ),
    }, {"fixture": "INDEPENDENT_RECIPROCAL_FLUX_FOURIER_EDGE_AND_WARD_MEAN"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
