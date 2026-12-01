"""Independent boost, variable shift Hessian and Ward recurrence checks."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_smooth_prepared_initial_data_v1_20261130/receipt.json"


def calculate():
    p, a, r, gamma = sp.symbols("p a r gamma")
    # a = w dot k; r = |w|^2. Test the original projector via the boost norm.
    alpha = p + a / (gamma + 1)
    norm_difference = 2 * a * alpha + r * alpha**2 + p**2 - (gamma * p + a)**2
    boost_identity = sp.cancel(norm_difference.subs(r, gamma**2 - 1))

    z = sp.Symbol("z")
    S = sp.Matrix([sp.sin(z), sp.cos(2 * z)])
    K = sp.Matrix([[3 + sp.cos(z), sp.sin(z) / 5], [sp.sin(z) / 5, -2]])
    affine = sp.Matrix([sp.cos(z), sp.sin(2 * z)])
    flux = K * S.diff(z) + affine
    value_row = flux.diff(z)  # manufactured exact shift root
    lower = value_row - K.diff(z) * S.diff(z) - affine.diff(z)
    differentiated = lower.diff(z) - K.diff(z) * S.diff(z, 2)
    ode_difference = (differentiated - K * S.diff(z, 3)).applyfunc(sp.expand)

    t = sp.Symbol("t")
    shift = 1 + sp.sin(z) + t * sp.cos(z)
    C = t**3 * sp.cos(z)
    ward_rhs = (shift * C).diff(z) + shift.diff(z) * C
    transported = C.diff(t) - ward_rhs
    return {
        "boosted_spatial_gradient_equals_actual_force_projector": boost_identity == 0,
        "moving_indefinite_shift_hessian_bootstrap_retains_coefficient_derivative": (
            ode_difference == sp.zeros(2, 1)
            and K.det().subs(z, 0) < 0
            and (K.diff(z) * S.diff(z, 2)).subs(z, 0) != sp.zeros(2, 1)
        ),
        "homogeneous_constraint_transport_rejects_a_first_nonzero_formal_coefficient": (
            sp.expand(transported).coeff(t, 2) == 3 * sp.cos(z)
            and sp.expand(ward_rhs).coeff(t, 2) == 0
        ),
    }, {"fixture": "INDEPENDENT_EXACT_BOOST_NONCOMMUTING_SHIFT_AND_WARD_JETS"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
