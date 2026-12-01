"""Independent periodic currents, metric-weighted shift and density checks."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ORDINARY_MIXED_TANGENT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_ordinary_mixed_tangent_v1_20261130/receipt.json"


def calculate():
    z, t = sp.symbols("z t", real=True)
    s, k = sp.sin(z), sp.cos(z)
    avg = lambda value: sp.integrate(sp.expand(value), (z, 0, 2 * sp.pi)) / (2 * sp.pi)
    rate = lambda value: value.diff(t).subs(t, 0)

    stiffness = 2 + s / 2 + t * k
    metric = 3 + k / 2 + t * s
    pv = 1 + k + t * (2 + s)
    compensated = stiffness * metric.diff(z) - metric * pv
    sigma = stiffness * metric.diff(z, 2) - metric * pv.diff(z)
    lower = stiffness.diff(z) * metric.diff(z) - metric.diff(z) * pv
    rate_identity = (
        rate(sigma) + stiffness.subs(t, 0).diff(z) * rate(metric).diff(z)
        + rate(stiffness).diff(z) * metric.subs(t, 0).diff(z)
        - rate(metric).diff(z) * pv.subs(t, 0) - metric.subs(t, 0).diff(z) * rate(pv)
    )
    clock_momentum, clock_field = 3 + s + t, s + t * s**2
    j_clock = clock_momentum * clock_field.diff(z)
    c_rate = 1 + s + 3 * s**2 + sp.Rational(2, 3) * s**3

    inverse_metric, material = 2 + s / 2 + t * s, 3 + s + t * k
    mean_weight = avg(inverse_metric)
    d = avg(inverse_metric * material) / mean_weight
    d_rate = avg(rate(inverse_metric) * (material.subs(t, 0) - d.subs(t, 0))
                 + inverse_metric.subs(t, 0) * rate(material)) / mean_weight
    ds_rate = rate(inverse_metric) * (d.subs(t, 0) - material.subs(t, 0))
    ds_rate += inverse_metric.subs(t, 0) * (d_rate - rate(material))
    frozen_weight_rate = inverse_metric.subs(t, 0) * (d_rate - rate(material))

    zeta = s + t * k
    a, c, alpha, C, N, S = 2 + k, 1 + t * s, 3 + t * k, 1 + k, 2 + s, k
    d_fast = a / c
    delta_p, chi, xi, w = (sp.Function(name)(z, t) for name in ("p", "chi", "xi", "w"))
    prim_xi = sp.Function("primitive_xi")(z, t)
    # Isolate the exact principal derivative terms of the inherited density chart.
    density_rhs = a * zeta.diff(z) + N * alpha * delta_p.diff(z)
    kinematic_rhs = N * delta_p.diff(z) + N.diff(z) * delta_p + S.diff(z) * chi.diff(z)
    current_primitive_rhs = d_fast * zeta.diff(z)
    corrected_rhs = sp.expand(density_rhs - c * current_primitive_rhs - alpha * kinematic_rhs)
    drift_rhs = -(c.diff(t) - S * c.diff(z)) * prim_xi
    drift_rhs -= (alpha.diff(t) - S * alpha.diff(z)) * chi.diff(z)
    complete = corrected_rhs + drift_rhs + C * w

    return {
        "differentiated_trace_primitive_keeps_coefficient_terms_and_mean": (
            sp.expand(rate(compensated).diff(z) - rate_identity) == 0
            and sp.expand(rate(lower)) != 0 and avg(rate(compensated)) != 0
        ),
        "clock_source_and_nonzero_mean_in_differentiated_momentum": (
            sp.expand(rate(j_clock) - c_rate.diff(z)) == 0
            and avg(rate(j_clock)) == 0 and avg(c_rate) == sp.Rational(5, 2)
        ),
        "weighted_shift_normalizer_gives_original_periodic_rate": (
            sp.simplify(rate(d) - d_rate) == 0
            and sp.expand(rate(inverse_metric * (d - material)) - ds_rate) == 0
            and avg(ds_rate) == 0 and avg(frozen_weight_rate) != 0
        ),
        "density_fast_derivatives_cancel_with_actual_coefficients_and_drift": (
            sp.simplify(complete + alpha * (N.diff(z) * delta_p + S.diff(z) * chi.diff(z))
                        - drift_rhs - C * w) == 0
            and drift_rhs != 0 and sp.expand(density_rhs - alpha * kinematic_rhs) != corrected_rhs
        ),
    }, {"fixture": "VARIABLE_PERIODIC_CONSTRAINTS_WEIGHTED_NORMALIZER_AND_DENSITY_PRINCIPAL_CANCELLATION"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
