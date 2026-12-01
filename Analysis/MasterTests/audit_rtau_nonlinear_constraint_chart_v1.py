"""Exact nonlinear weighted auxiliary and nonconformal momentum controls."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_nonlinear_constraint_chart_v1_20261130/receipt.json"


def calculate():
    x, t = sp.symbols("x t", real=True)
    s, c = sp.sin(x), sp.cos(x)
    volume, V = 3 + c / 2 + t*s, 2 + s / 4 + t*c
    psi = s / 7 + t * sp.cos(2*x)
    flux = (V * psi.diff(x)).diff(x)
    aux = (-flux - t) / volume
    aux_residual = sp.cancel(-volume * aux - flux)
    b, N = sp.Rational(5, 11), 1 + t*c/4
    off_aux_current = sp.cancel(b * N * volume * aux * (aux + flux/volume))

    # Nonconformal gauge fixture; three physical moduli are spatial constants.
    h = sp.Matrix([[3, c/5, t], [c/5, 2, sp.Rational(1, 5)], [t, sp.Rational(1, 5), 1]])
    W = sp.diag(1, 1, 2)
    B_transpose = (W*h).T
    rho = 1 + c/3
    j_long = 2 + t*c + sp.sin(2*x)
    g = sp.Matrix([0, 0, j_long - 2*rho])
    c_primitive = sp.Matrix([t, 1, (t-sp.Rational(2, 3))*s - sp.cos(2*x)/2])
    ell = sp.Matrix([t*c, c, 1 + s])
    eliminated = B_transpose.inv() * (c_primitive - ell)
    direct_momentum = (B_transpose * eliminated + ell).applyfunc(sp.cancel).diff(x)
    direct_momentum -= sp.Matrix([0, 0, j_long])
    zero = lambda matrix: matrix.applyfunc(sp.cancel) == sp.zeros(*matrix.shape)

    a_inverse = sp.Matrix([[1+s/4, 0], [0, 2+c/3]])
    omega = sp.diag(1+c/5, 1+s/5)
    mean = lambda value: sp.integrate(sp.expand(value), (x, 0, 2*sp.pi)) / (2*sp.pi)
    target = sp.Matrix([t, 3])
    unnormalized = sp.Matrix([c, s])
    constant = (omega*a_inverse).applyfunc(mean).inv() * (
        target - (omega*a_inverse*unnormalized).applyfunc(mean)
    )
    normalized = a_inverse*(unnormalized + constant)
    return {
        "direct_nonlinear_off_auxiliary_current_has_original_negative_correction": (
            aux_residual == t and sp.cancel(off_aux_current + b*N*aux*t) == 0
        ),
        "nonconformal_momentum_reconstruction_retains_original_weighted_residual": (
            zero(direct_momentum + sp.Matrix([0, 0, 2*rho]))
            and not zero(direct_momentum + sp.Matrix([0, 0, 2]))
            and zero(c_primitive.diff(x) - g)
        ),
        "weighted_momentum_mean_inverse_recovers_physical_prescribed_data": (
            zero((omega*normalized).applyfunc(mean) - target)
            and not zero(normalized.applyfunc(mean) - target)
        ),
    }, {"fixture": "INDEPENDENT_NONLINEAR_WEIGHTED_AUXILIARY_SHIFT_AND_MEANS"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
