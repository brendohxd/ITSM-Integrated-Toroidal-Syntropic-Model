"""Independent cosine primitives and dual pairing bounds for the prepared jets."""

from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_MOVING_MOMENTUM_PROBES_V1_SPEC_2026-11-27.md"
SOURCE = "Analysis/MasterTests/rtau_moving_momentum_probes_v1.py"
PARENT = "Analysis/MasterTests/outputs/rtau_moving_momentum_probes_v1_20261127/receipt.json"


def calculate():
    parent = json.loads((ROOT / PARENT).read_bytes())["details"]
    z = s.Symbol("z", real=True)
    c3, c4, d3, d4 = s.symbols("c3 c4 d3 d4", real=True)
    C, S = s.cos, s.sin
    b_columns = ((-Q(1, 31000), 1, Q(1, 155000), 5),
                 (-Q(1, 62000), 2, Q(1, 186000), 6))
    g_columns = ((-Q(1, 376000), 2, Q(1, 1128000), 6),
                 (-Q(3, 752000), 1, Q(3, 5264000), 7))

    def series(columns, amplitudes):
        return sum(c * (lo * S(n * z) + hi * S(m * z))
                   for c, (lo, n, hi, m) in zip(amplitudes, columns))

    def independent_square_cap(columns):
        # The two columns have disjoint Fourier support and the
        # squared amplitude vector has norm 2.
        assert len({n for _, n, _, _ in columns} | {m for _, _, _, m in columns}) == 4
        return max(lo**2 + hi**2 for lo, _, hi, _ in columns)

    b = series(b_columns, (c3, c4))
    g = series(g_columns, (d3, d4))
    b_rate = -(c3 * (C(z) - C(5*z)) + c4 * (C(2*z) - C(6*z))) / 31000
    g_rate = d3 * (C(6*z) - C(2*z)) / 188000 - 3*d4*(C(z) - C(7*z)) / 752000
    numerator = s.integrate(S(3*z)**2, (z, -s.pi, s.pi)) / (2*s.pi)
    compensation = s.integrate(S(z)**2, (z, -s.pi, s.pi)) / (2*s.pi)
    mean_without = -numerator * d3 / 94000
    mean_with = mean_without + compensation * s.Rational(13, 94*13000) * d3

    # In the canonical pairing only the transported free trace of B
    # contracts with the configuration of F_perp. The longitudinal slot
    # has zero paired configuration, including in a nonconstant fixture.
    h, m = s.symbols("h m", real=True)
    w = s.sqrt(2) * S(3*z)
    f_perp = s.sqrt(2) * S(5*z)
    b_rate_fixture = -(h + C(2*z)/31000) * w
    fixture = s.integrate(s.expand(f_perp*b_rate_fixture), (z, -s.pi, s.pi)) / (2*s.pi)
    f_before_projection = f_perp + m*w
    removed_pair = s.integrate(s.expand(f_before_projection * b_rate_fixture),
                               (z, -s.pi, s.pi)) / (2*s.pi)

    # Cauchy-Schwarz on the dual test combines its orthogonal harmonics
    # in quadrature. This independently improves the triangle bound.
    cap_f = Q(parent["fast_trace_H1_upper"])
    cap_q = Q(parent["ordinary_harmonic_overlap_abs_upper"])
    cap_l2 = Q(13000, 12999) * cap_f * Q("0.707107")
    pair_square = cap_l2**2 * (Q(1, 2) + (cap_q / Q("0.0573"))**2) / 31000**2
    pair_cap = Q("0.00001576")
    checks = {
        "B_primitive_exact_product_to_sum": s.expand(s.diff(b, z) - b_rate) == 0,
        "G_primitive_exact_product_to_sum": s.expand(s.diff(g, z) - g_rate) == 0,
        "G_compensation_cancels_unprojected_mean": mean_with == 0 and mean_without != 0,
        "independent_primitive_norms_equal_reported_rationals":
            independent_square_cap(b_columns) == Q(parent["B_primitive_rate_L2_square_upper"])
            and independent_square_cap(g_columns) == Q(parent["G_primitive_rate_L2_square_upper"]),
        "original_canonical_pairing_sign_and_nontrivial_omission_fixture":
            fixture == -s.Rational(1, 62000) and s.simplify(removed_pair - fixture + h*m) == 0,
        "orthogonal_dual_bound_improves_actual_B_moving_pair":
            pair_square < pair_cap**2 and pair_cap < Q(parent["B_to_Fperp_moving_pair_abs_upper"]),
        "no_inference_to_full_action_rate":
            parent["action_rate_column"] == parent["full_cross_block"] == "OPEN",
    }
    return checks, {
        "B_to_Fperp_moving_pair_abs_upper": "0.00001576",
        "full_cross_block": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (SOURCE,))
