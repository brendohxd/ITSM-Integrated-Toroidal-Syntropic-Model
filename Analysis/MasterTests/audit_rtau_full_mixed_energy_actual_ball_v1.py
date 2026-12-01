"""Independent signed source, affine inverse and fast graph controls."""

import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_full_mixed_energy_actual_ball_v1_20261201/receipt.json"


def calculate():
    x, t = s.symbols("x t", real=True)
    beta = s.Rational(2, 5)
    regulator = s.Rational(5, 11)
    background_clock = x + x**2
    slope = s.diff(background_clock, x)
    lapse = s.exp(-beta * background_clock)
    volume, stiffness = 2 + x, 1 + x**2
    measure, j = lapse * volume, regulator * lapse
    d = j * stiffness
    background_z, zeta = 1 + x**2, x + x**3
    direct_regulator = (
        s.diff(d * s.diff(zeta, x) - 2 * beta * d * slope * zeta, x)
        - beta * regulator * measure * background_z * zeta
        + beta * d * slope * s.diff(zeta, x) - beta**2 * d * slope**2 * zeta
    )
    local_zeta = -beta * s.diff(d * slope, x) - beta * regulator * measure * background_z - beta**2 * d * slope**2
    grouped_regulator = s.diff(stiffness * s.diff(j * zeta, x), x) + local_zeta * zeta

    # Direct derivative of the three canonical fluxes, independently
    # arranged into the isolated reverse row and all spatial tails.
    s_coeff, q_coeff, pi = 2 + x**2, 1 + x, 3 - x
    kappa, ell = 1 + x**2, 2 - x
    q_h, p_h = 4 + x, 7 + x**2
    clock, metric = x + x**3, x**2 - x
    ordinary, shift = 1 + x**2, 2 + x**3
    canonical_density, select_w = 3 - x**2, 4 + x
    shift_slope, gradient_map = 2 + x, 3 - x
    auxiliary = -kappa * s.diff(clock, x, 2) - ell * s.diff(clock, x) + q_h * s.diff(metric, x) + p_h * metric
    tail_shift = s.diff(shift, x) - shift_slope * ordinary
    tail_metric = s.diff(metric, x) - gradient_map * ordinary
    isolated = (pi * shift_slope + q_coeff * gradient_map + s_coeff * q_h * gradient_map / kappa) * ordinary
    isolated -= beta * canonical_density * select_w
    fluxes = s.diff(pi * shift + s_coeff * s.diff(clock, x) + q_coeff * metric, x)
    full = fluxes - beta * canonical_density * select_w
    tails = (
        s.diff(pi, x) * shift + pi * tail_shift
        + s.diff(q_coeff, x) * metric + q_coeff * tail_metric
        + (s.diff(s_coeff, x) - s_coeff * ell / kappa) * s.diff(clock, x)
        + s_coeff / kappa * (q_h * tail_metric + p_h * metric - auxiliary)
    )

    c = s.Matrix([[1, 2], [-2, 1]]) / 40
    identity = s.eye(2)
    original = s.Matrix([2, -3])
    fixed_partner = s.Matrix([4, 7])
    lifted = (identity + c) * original + fixed_partner

    # Work with an actual periodic scalar chart. Differentiate the
    # pulled-back weights and stiffness directly at the identity.
    transport = s.sin(x) / 3
    phi = x - t * transport
    jacobian = s.diff(phi, x)
    m = 2 + s.sin(x) / 4 + t / 3
    n = 3 + s.cos(x) / 5 - t / 4
    v = 4 + s.sin(x) / 7 + t / 5
    m_pull = m.subs(x, phi) / s.sqrt(jacobian)
    n_pull = n.subs(x, phi) / s.sqrt(jacobian)
    v_pull = v.subs(x, phi) / jacobian

    def weight_rate(original_weight, pulled_weight):
        return (
            s.diff(pulled_weight, t) / pulled_weight
            - (s.diff(original_weight, t) - transport * s.diff(original_weight, x)) / original_weight
            - s.diff(transport, x) / 2
        ).subs(t, 0)

    potential = 1 + s.cos(x)
    endpoint_l2 = jacobian * potential**2 / m.subs(x, phi)**2
    original_divergence = -s.diff(v_pull * s.diff(potential, x), x) / jacobian
    endpoint_high = jacobian * (n.subs(x, phi) * original_divergence)**2
    transformed_high = (n_pull * -s.diff(v_pull * s.diff(potential, x), x))**2
    details = json.loads((ROOT / PARENT).read_bytes())["details"]
    return {
        "full_regulator_recombines_reciprocal_divergence_and_nonzero_local_tail": (
            s.simplify(direct_regulator - grouped_regulator) == 0 and local_zeta.subs(x, 0) != 0
        ),
        "shift_clock_and_curvature_flux_tails_reproduce_the_original_second_row": (
            s.cancel(full - isolated - tails) == 0
            and s.cancel(full + beta * canonical_density * select_w - isolated - tails) != 0
        ),
        "affine_potential_inverse_requires_the_original_fixed_partner": (
            (identity + c).inv() * (lifted - fixed_partner) == original
            and (identity + c).inv() * lifted != original
        ),
        "both_graph_endpoints_and_advective_jacobian_rates_pull_back_exactly": (
            s.simplify(endpoint_l2 - potential**2 / m_pull**2) == 0
            and s.simplify(endpoint_high - transformed_high) == 0
            and s.simplify(weight_rate(m, m_pull)) == 0
            and s.simplify(weight_rate(n, n_pull)) == 0
            and s.simplify((
                s.diff(v_pull, t) - s.diff(v, t) + transport * s.diff(v, x)
                - s.diff(transport, x) * v
            ).subs(t, 0)) == 0
        ),
        "energy_bound_retains_finite_partner_work_and_keeps_evolution_open": (
            details["mixed_relative_energy_and_finite_partner_work_upper"] == "1e28200"
            and details["finite_partner_evolution_and_high_order_cutoff_recovery"] == "OPEN"
            and details["actual_numerical_duration_and_coupling_error"] == "OPEN"
        ),
    }, {"scope": "EXACT_RECIPROCAL_REGULATOR_SOURCE_AFFINE_INVERSE_AND_GRAPH_TRANSPORT_CONTROLS"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
