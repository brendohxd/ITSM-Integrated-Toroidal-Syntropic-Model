"""Independent mixed-metric curvature and periodic trace-rate control."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_WEAK_TRACE_GRADIENT_RATE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_weak_trace_gradient_rate_v1_20261130/receipt.json"


def calculate():
    z, t = sp.symbols("z t", real=True)
    c = sp.Integer(2)
    m = sp.Matrix([1, sp.Rational(1,2)])
    G = sp.diag(2+t, 3)
    transverse_trace_free = sp.diag(2+t, -3)
    h = (G+m*m.T/c).row_join(m).col_join(m.T.row_join(sp.Matrix([[c]])))
    inverse = h.inv()
    transverse_curvature = inverse[2,2]*inverse[:2,:2]-inverse[:2,2]*inverse[2,:2]

    def contraction(left, right):
        return sp.trace(left.T*right)

    ratio = sp.cancel(
        contraction(transverse_curvature, transverse_trace_free)
        /contraction(transverse_curvature,G)
    )
    projected = transverse_trace_free-ratio*G
    frozen = transverse_trace_free-ratio.subs(t,0)*G
    frozen_rate = sp.diff(contraction(transverse_curvature,frozen),t).subs(t,0)
    p_xyz = sp.Matrix(sp.symbols("px py pz"))
    curvature_improvement = (inverse[2,:]*p_xyz)[0]
    first_column = sp.diff(curvature_improvement, p_xyz[0]).subs(t,0)
    second_column = sp.diff(curvature_improvement, p_xyz[1]).subs(t,0)

    # Form the source directly from a chosen solution of the unsplit
    # periodic equation, then recover its compensated derivative.
    def D(value):
        return sp.diff(value,z)

    a2 = -2-sp.cos(z)/4-t*sp.sin(z)/7
    a1, a0 = t+sp.sin(z)/6, 1+t*sp.cos(z)
    f = (1+t)*sp.sin(z)+t*t*sp.cos(z)
    p = sp.Matrix([(1+t)*sp.cos(z), sp.cos(2*z), sp.sin(2*z)])
    ell = sp.Matrix([(1+t)*sp.cos(z), sp.sin(z)/2, sp.cos(z)/3])
    momentum_flux = ell.dot(p)
    r0 = a2*D(D(f))+a1*D(f)+a0*f-D(a2*momentum_flux)
    original_gradient = D(f)-momentum_flux
    derivative_from_equation = sp.diff(
        (r0-a1*original_gradient-a0*f+(D(a2)-a1)*momentum_flux)/a2, t
    )
    direct = sp.diff(D(original_gradient),t)
    points = [(point,time) for point in (0,sp.pi/2,sp.pi) for time in (0, sp.Rational(1,3))]
    mean_rate = sp.integrate(sp.diff(original_gradient,t).subs(t,0), (z,0,2*sp.pi))/(2*sp.pi)
    return {
        "ordinary_trace_free_shear_has_nonzero_actual_curvature_contraction": (
            sp.cancel(contraction(inverse[:2,:2],transverse_trace_free)) == 0
            and sp.cancel(contraction(transverse_curvature,transverse_trace_free)).subs(t,0) != 0
        ),
        "moving_curvature_projection_is_required_on_nonconformal_fixture": (
            sp.cancel(contraction(transverse_curvature,projected)) == 0
            and sp.cancel(frozen_rate) != 0
        ),
        "actual_inverse_metric_has_both_transverse_momentum_columns": (
            first_column == -sp.Rational(1,4) and second_column == -sp.Rational(1,12)
        ),
        "trace_gradient_rate_matches_direct_periodic_derivative": all(
            sp.simplify((derivative_from_equation-direct).subs({z: point, t: time})) == 0
            for point,time in points
        ),
        "weak_periodic_inverse_restores_nonzero_gradient_remainder_mean_rate": mean_rate == -1,
    }, {"fixture": "FULL_MIXED_METRIC_AND_PERIODIC_COMPENSATED_GRADIENT"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
