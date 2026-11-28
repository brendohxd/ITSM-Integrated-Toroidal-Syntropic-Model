"""Prepared canonical first jets and the B column of the moving-frame subtraction."""

from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_MOVING_MOMENTUM_PROBES_V1_SPEC_2026-11-27.md"
CONTRACT = GATE + "RES001_RTAU_ORDINARY_QUARTIC_PROJECTED_COMPARISON_V2_CONTRACT_2026-11-27.md"
PARENT = BASE + "rtau_signed_trace_rate_audit_v1_20261127/receipt.json"
SIGNED = BASE + "rtau_signed_trace_rate_v1_20261127/receipt.json"
PAIR = BASE + "rtau_density_symplectic_pair_v2_20261127/receipt.json"
FAST = BASE + "rtau_constrained_fast_test_lift_v2_20261127/receipt.json"
JOINT = BASE + "rtau_projected_joint_solve_v1_20261125/receipt.json"
CLOCK = BASE + "rtau_clock_joint_trace_rate_v1_20261127/receipt.json"
MATRIX = BASE + "rtau_density_residual_matrix_v1_20261127/receipt.json"
LONG = BASE + "rtau_longitudinal_lift_drift_v1_20261127/receipt.json"
INPUTS = (CONTRACT, SIGNED, PAIR, FAST, JOINT, CLOCK, MATRIX, LONG)

x = s.Symbol("x", nonzero=True)
c3, c4, d3, d4, H = s.symbols("c3 c4 d3 d4 H", real=True)


def read_details(path):
    return json.loads((ROOT / path).read_bytes())["details"]


def mean(value):
    return s.expand(value).coeff(x, 0)


def sine(n):
    return (x**n - x**-n) / (2 * s.I)


def cosine(n):
    return (x**n + x**-n) / 2


def derivative(value):
    return s.expand(s.I * x * s.diff(value, x))


def primitive(value):
    expanded = s.expand(value)
    assert mean(expanded) == 0
    return s.expand(sum(
        term / (s.I * term.as_powers_dict()[x])
        for term in s.Add.make_args(expanded)
    ))


def odd(value):
    return s.expand(value + value.subs(x, 1 / x)) == 0


def l2_square_cap(value, amplitude):
    """Gershgorin bound for squared norm at amplitude square 2."""
    quadratic = mean(value**2)
    matrix = s.hessian(quadratic, amplitude) / 2
    return Q(2 * max(sum(abs(entry) for entry in matrix.row(i)) for i in range(2)))


def upper_decimal(value, digits=12):
    scale = 10**digits
    rounded = -((-value.numerator * scale) // value.denominator)
    return f"{rounded // scale}.{rounded % scale:0{digits}d}"


def momentum_jet():
    w = c3 * sine(3) + c4 * sine(4)
    chi = d3 * sine(3) / 3 + d4 * sine(4) / 4
    lam_z = -sine(1) / 13000
    Lambda = H + cosine(2) / 31000
    psi_z = -(sine(1) / 29 + 2 * sine(2) / 31) / 1000
    psi_zt = -3 * sine(3) / 47000
    b_source = lam_z * w
    g_source = psi_z * chi / 2
    b_rate = derivative(Lambda) * w
    g_raw_rate = psi_zt * chi / 2
    overlap = mean(lam_z * sine(1))
    gamma = s.cancel(-mean(g_raw_rate) / overlap)
    g_rate = g_raw_rate + lam_z * gamma * sine(1)
    b_w, g_w, b_wt, g_wt = map(primitive, (b_source, g_source, b_rate, g_rate))

    # Differentiate the original Euler constraint independently of the
    # prepared representation (the coordinate derivative commutes with t).
    t, z = s.symbols("t z")
    a, W, P, xi, S = [s.Function(name)(t, z) for name in ("a", "W", "P", "xi", "S")]
    pzz = W / a
    original = s.diff(2 * a**2 * pzz, z) - s.diff(a**2, z) * pzz
    original -= s.diff(a**2, z) * P + S * xi
    reduced = s.diff(W, z) - s.diff(a, z) * P - S * xi / (2 * a)
    original_rate_defect = s.simplify(s.diff(original, t) - s.diff(2 * a * reduced, t))
    # The fixed-P or fixed-xi coefficient-only alternatives retain these means.
    b_frozen_rate = b_rate + Lambda * lam_z * w
    g_frozen_rate = g_raw_rate - Lambda * psi_z * chi / 2
    b_zt = s.expand(b_wt - Lambda * b_w)
    g_zt = s.expand(g_wt - Lambda * g_w)
    rb2 = l2_square_cap(b_wt, (c3, c4))
    rg2 = l2_square_cap(g_wt, (d3, d4))
    checks = {
        "original_longitudinal_and_differentiated_integrating_factor": original_rate_defect == 0,
        "B_transport_has_no_original_mean_defect": mean(b_rate) == 0,
        "G_unprojected_defect_and_normalized_harmonic_exact":
            mean(g_raw_rate) == -d3 / 188000 and gamma == -s.Rational(13, 94) * d3
            and overlap == -s.Rational(1, 26000) and mean(g_rate) == 0,
        "original_primitive_sources_and_first_jets":
            all(derivative(p) == s.expand(j) for p, j in (
                (b_w, b_source), (g_w, g_source), (b_wt, b_rate), (g_wt, g_rate))),
        "original_momentum_normalizers_zero_in_odd_sector":
            all(odd(p) for p in (b_w, g_w, b_zt, g_zt)),
        "frozen_input_and_missing_harmonic_controls":
            mean(b_frozen_rate) == -c3 / 1612000000
            and s.expand(mean(g_frozen_rate) + s.Rational(5393953, 1014072000000) * d3
                         - d4 / 15376000000) == 0
            and mean(g_raw_rate.subs(d3, 1)) != 0,
        "rate_primitives_are_controlled":
            rb2 < Q("0.000034")**2 and rg2 < Q("0.000005")**2,
    }
    # On the registered reflection-preserving first jet the multipliers in
    # the canonical current are even. This dot-current test permits their
    # independent, nonconstant even derivatives.
    ev = cosine(0) + cosine(1) + cosine(2)
    evt = cosine(0) + cosine(3) - cosine(4)
    checks["first_jet_original_integrated_clock_current_odd"] = all(
        odd(evt * v + ev * vt)
        for v, vt in ((w, -Lambda * w), (chi, Lambda * chi), (b_w, b_zt), (g_w, g_zt),
                      (s.S.Zero, gamma * sine(1)))
    )
    coefficients = {
        "B_original_primitive_rate": str(s.collect(b_wt, (c3, c4))),
        "G_original_primitive_rate": str(s.collect(g_wt, (d3, d4))),
        "B_primitive_rate_L2_square_upper": str(rb2),
        "G_primitive_rate_L2_square_upper": str(rg2),
        "G_trace_momentum_rate": "-(13/94)*d3*sin(z)/a",
    }
    return checks, coefficients


def normalized_a():
    u, v, u_t, v_t = s.symbols("ell3 ell4 ell3_t ell4_t", real=True)
    row = s.Matrix([u, v])
    row_t = s.Matrix([u_t, v_t])
    length2 = row.dot(row)
    seed_unscaled = s.Matrix([v, -u])
    seed_unscaled_t = s.Matrix([v_t, -u_t])
    orthogonal = seed_unscaled_t - row.dot(row_t) * seed_unscaled / length2
    correction = -row_t.dot(seed_unscaled) * row / length2
    old = -row_t.dot(seed_unscaled) * s.Matrix([1, 0]) / u
    unscaled_checks = all(s.cancel(z) == 0 for z in orthogonal - correction)
    scale_check = s.cancel(seed_unscaled.dot(correction)) == 0
    same_tangent = s.cancel(row.dot(old - correction)) == 0
    cap = Q(read_details(SIGNED)["longitudinal_source_correction_abs_upper"])
    l2_cap = cap * Q("0.707107")
    h1_cap = Q("3.66421") + l2_cap * Q("0.317")
    return {
        "A_normalized_cofactor_rate_matches_correction_and_preserves_norm":
            unscaled_checks and scale_check and same_tangent,
        "A_corrected_rate_uses_certified_pivot_and_actual_trace_bound": h1_cap < 1220,
    }, {
        "A_corrected_density_source_rate_L2_upper": upper_decimal(l2_cap),
        "A_corrected_trace_rate_H1_upper": upper_decimal(h1_cap),
        "A_cofactor_formula": "dc/dt=-ell_t(c)*ell/|ell|^2, with |c|^2=2",
    }


def drift_pair():
    w = c3 * sine(3) + c4 * sine(4)
    harmonic = cosine(2) * w
    hom, spatial, omega, m, f_lift, f_ordinary = s.symbols(
        "hom spatial omega m f_lift f_ordinary", real=True)
    raw = -(hom * m + spatial * f_lift)
    ordinary = -(hom * omega + spatial * f_ordinary)
    expect = -spatial * (f_lift - m * f_ordinary / omega)
    pair_identity = s.cancel(raw - m * ordinary / omega - expect) == 0

    # Bound the actual normalized clock column on the odd output space.
    cap_clock = Q(read_details(CLOCK)["upper"]["clock_column_L2_L2"])
    inverse = Q(read_details(JOINT)["rational_constants"]["normalized_projected_green"])
    isqrt2 = Q("0.707107")
    a_cap = Q(13000, 12999)
    f_cap = inverse * cap_clock * isqrt2
    a_ordinary_l2 = Q("0.116")
    trace_error_l2 = Q("0.00126")
    test_size = isqrt2
    ordinary_pair = Q(read_details(PAIR)["symplectic_pairing_interval"][0])
    old_fast_cap = Q(read_details(FAST)["f_H1_upper"])
    trials = {
        int(col["source"][-1]): {
            n: Q(k, 10**12) for n, is_odd, k in col["trial_coefficients_scaled_by_1e12"]
            if is_odd
        }
        for col in read_details(MATRIX)["columns"]
        if col["source"] in ("sin3", "sin4")
    }

    def harmonic_overlap(i, j):
        return (trials[i].get(j - 2, Q(0)) + trials[i].get(j + 2, Q(0))) / 2

    off_diag = (harmonic_overlap(3, 4) + harmonic_overlap(4, 3)) / 2
    trial_q_a = max(abs(harmonic_overlap(3, 3)), abs(harmonic_overlap(4, 4))) + abs(off_diag)
    q_a = trial_q_a + test_size * (a_cap * trace_error_l2 + (a_cap - 1) * a_ordinary_l2)
    m_cap = a_cap * f_cap * isqrt2
    drift = m_cap * (test_size + q_a / ordinary_pair) / 31000
    checks = {
        "homogeneous_expansion_cancels_in_B_projection": pair_identity,
        "inhomogeneous_B_overlap_harmonics_are_orthogonal_to_B_source":
            mean(w * harmonic) == 0
            and s.expand(mean(harmonic**2) - (c3**2 + c4**2) / 4) == 0,
        "odd_normalized_fast_trace_cap_tightens_parent": f_cap < Q("0.977") < old_fast_cap,
        "B_column_moving_subtraction_bounded": drift < Q("0.000018"),
    }
    return checks, {
        "fast_trace_H1_upper": upper_decimal(f_cap),
        "ordinary_harmonic_overlap_abs_upper": upper_decimal(q_a),
        "B_to_Fperp_moving_pair_abs_upper": upper_decimal(drift),
        "B_to_Gperp_moving_pair": "EXACT_ZERO_PURE_CANONICAL_MOMENTA",
        "B_to_Fperp_sign": "NOT_CERTIFIED",
    }


def calculate():
    parts = (momentum_jet(), normalized_a(), drift_pair())
    checks = {key: value for group, _ in parts for key, value in group.items()}
    details = {key: value for _, group in parts for key, value in group.items()}
    return checks, {
        **details,
        "action_rate_column": "OPEN",
        "comparison_scope": "PREPARED_FIRST_JET_KINEMATIC_B_COLUMN",
        "full_cross_block": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, INPUTS)
