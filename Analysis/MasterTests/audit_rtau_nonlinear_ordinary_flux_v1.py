"""Independent moving periodic constraint and gradient controls."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_nonlinear_ordinary_flux_v1_20261130/receipt.json"


def calculate():
    z, t = sp.symbols("z t", real=True)
    s = sp.sin(z)
    h, pv = 2 + s / 2, sp.cos(2 * z)
    C, b = -h / 2, 1 + t * s
    bare_trace = C * h.diff(z, 2) - b * pv.diff(z)
    g = C * h.diff(z) - b * pv
    drift = C.diff(z) * h.diff(z) - b.diff(z) * pv

    clock_momentum = 2 + s
    clock_gradient = sp.cos(z)
    full_source = clock_momentum * clock_gradient
    integrated = 3 + 2 * s + s**2 / 2
    shift = 1 + sp.cos(z)
    gradient = sp.Matrix([h.diff(z), t * sp.cos(z)])
    projection = sp.Matrix([[1, t + s]])
    velocity = sp.Matrix([-shift * h.diff(z), s - t * shift * sp.cos(z)])
    tangent = lambda value: value.diff(t) - shift * value.diff(z)
    projected = projection * gradient
    reconstructed = (
        projection * velocity.diff(z) + shift.diff(z) * projected
        + tangent(projection) * gradient
    )
    return {
        "exact_trace_current_derivative_keeps_both_coefficient_drifts": (
            sp.expand(g.diff(z) - bare_trace - drift) == 0
            and sp.expand(drift) != 0
        ),
        "momentum_source_requires_the_clock_and_the_periodic_mean_is_separate": (
            sp.expand(integrated.diff(z) - full_source) == 0
            and sp.integrate(full_source, (z, 0, 2 * sp.pi)) == 0
            and sp.integrate(integrated, (z, 0, 2 * sp.pi)) == 13 * sp.pi / 2
        ),
        "actual_advection_product_rule_matches_moving_projection": (
            sp.expand((tangent(projected) - reconstructed)[0]) == 0
        ),
        "fixed_projection_or_dropped_shift_commutator_fails": (
            sp.expand((tangent(projection) * gradient)[0]) != 0
            and sp.expand((shift.diff(z) * projected)[0]) != 0
        ),
    }, {"fixture": "INDEPENDENT_NONCONSTANT_PERIODIC_TRACE_MOMENTUM_AND_MOVING_PROJECTION"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT) 
