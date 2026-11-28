"""Independent exact left-primitive and lifted-density drift controls."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_COUPLED_FORM_DRIFT_V1_SPEC_2026-11-29.md"
PARENT = "Analysis/MasterTests/outputs/rtau_coupled_form_drift_v1_20261129/receipt.json"


def calculate():
    z, t = sp.symbols("z t", real=True)
    clock_momentum = sp.sin(z) + sp.cos(z)
    density = 2 + sp.sin(2 * z)
    cross_scale = 1 + t * sp.cos(z)
    # The coefficient-rate source has a nonzero mean before the primitive.
    source_rate = sp.diff(cross_scale * clock_momentum, t)
    primitive_rate = (sp.sin(2 * z) - sp.cos(2 * z)) / 4
    mean = lambda x: sp.integrate(x, (z, 0, 2 * sp.pi)) / (2 * sp.pi)
    n = sp.Symbol("n", integer=True, positive=True)
    zeta = sp.sin(n * z) / n
    mode_offset = sp.Symbol("mode_offset", nonnegative=True)
    metric, velocity, K, clock_gradient = (
        sp.Function(name)(t) for name in ("a", "rv", "K", "s")
    )
    W = sp.Function("W")(t)
    lifted = -velocity * W / metric - K * clock_gradient * primitive_rate
    pulled = sp.expand(sp.diff(lifted, t))
    checks = {
        "left_primitive_retains_mean_subtraction_with_moving_multiplier": (
            mean(source_rate) == sp.Rational(1, 2)
            and sp.trigsimp(sp.diff(primitive_rate, z) - source_rate + mean(source_rate)) == 0
            and mean(primitive_rate) == 0
        ),
        "ordinary_density_mean_survives_the_nonzero_primitive_rate": (
            mean(density + primitive_rate) == mean(density) == 2
        ),
        "left_primitive_H1_bound_relative_to_L2_on_every_mode": (
            sp.expand((2 * n**2 - (1 + n**2)).subs(n, mode_offset + 1)).is_nonnegative
        ),
        "regulator_first_spatial_derivative_is_bounded_on_test_family": (
            mean(sp.diff(zeta, z)**2) == sp.Rational(1, 2)
        ),
        "same_family_second_derivative_has_unbounded_squared_L2_norm": (
            mean(sp.diff(zeta, z, 2)**2) == n**2 / 2
        ),
        "density_map_keeps_normalizer_and_primitive_rate": (
            pulled.coeff(sp.diff(metric, t)) == velocity * W / metric**2
            and pulled.coeff(sp.diff(W, t)) == -velocity / metric
        ),
        "density_map_keeps_curvature_rate_and_clock_gradient_rate": (
            sp.expand(pulled.coeff(sp.diff(K, t)) + clock_gradient * primitive_rate) == 0
            and sp.expand(pulled.coeff(sp.diff(clock_gradient, t)) + K * primitive_rate) == 0
        ),
    }
    return checks, {"scope": "PERIODIC_PRIMITIVE_AND_ORDINARY_RATE_ORDER_CONTROLS"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        "Analysis/MasterTests/audit_rtau_coupled_form_drift_v1.py",
        "Analysis/MasterTests/outputs/rtau_coupled_form_drift_audit_v1_20261129/receipt.json",
    ))
