"""Conjugate the full reciprocal divergence and certify the prepared potential chart."""
from fractions import Fraction
from pathlib import Path
import json

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_RECIPROCAL_MIXED_CORE_V1_SPEC_2026-11-29.md"
PARENT = BASE + "rtau_mixed_second_normal_form_audit_v1_20261129/receipt.json"
SOURCE = BASE + "rtau_mixed_principal_assembly_v1_20261104/receipt.json"
SOURCES = (
    SOURCE,
    GATE + "RES001_RTAU_MIXED_SECOND_NORMAL_FORM_V1_REPORT_2026-11-29.md",
    GATE + "RES001_RTAU_ACTUAL_FORCE_PAIR_V1_SPEC_2026-11-05.md",
    GATE + "RES001_RTAU_ORDINARY_WARD_ENERGY_V4_REPORT_2026-11-04.md",
)


def mpf_exact(value):
    sign, mantissa, exponent, _ = value
    return (-1)**sign * mantissa * Fraction(2)**exponent


def root_norm_checks():
    record = json.loads((ROOT / SOURCE).read_bytes())
    raw = record["cross_normal_form_matrix_binary"]
    interval = record["values_binary"]["force_inverse_mass"]
    amin, amax = [mpf_exact(x) for x in interval]
    absolute_squared = lambda entry: sum(
        max(abs(mpf_exact(x)) for x in entry[part])**2 for part in ("real", "imag")
    )
    support = all(
        (i == 19 and k < 18) or (i < 18 and k == 19) or absolute_squared(raw[i][k]) == 0
        for i in range(20) for k in range(20)
    )
    reverse = amax**2 * sum(absolute_squared(raw[19][j]) for j in range(18))
    forward = sum(absolute_squared(raw[j][19]) for j in range(18))/amin**2
    cap = Fraction(201, 1000)
    return {
        "whole_root_coefficient_support_allows_only_momentum_scaling": support,
        "whole_root_potential_cross_bound_below_point_201": (
            amin > 0 and max(reverse, forward) < cap**2
        ),
        "whole_root_inverse_margin_certified": (
            cap < 1 and 1/(1-cap) < Fraction(1252, 1000)
        ),
    }


def calculate():
    z, t = sp.symbols("z t", real=True)
    a, j, v, V, b, coeff = (
        sp.Function(name)(t,z) for name in ("a", "j", "v", "V", "bad", "Bof")
    )
    Z, xi, X, Y, w = (
        sp.Function(name)(t,z) for name in ("Z", "xi", "X", "Y", "w")
    )
    beta, M = sp.symbols("beta M")
    D = lambda f: sp.diff(f,z)
    P = lambda h: -D(V*D(h))
    physical = sp.Matrix([P(a*xi)/v + b*D(Z), -P(j*Z) + b*D(xi)-beta*M*w])
    Q = sp.diag(j,a)
    converted = (Q*physical+Q.diff(t)*sp.Matrix([Z,xi])).subs(
        {Z:X/j, xi:Y/a}
    ).doit().applyfunc(sp.simplify)
    expected = sp.Matrix([
        j*P(Y)/v + b*D(X) +(j.diff(t)-b*D(j))*X/j,
        -a*P(X) + b*D(Y) +(a.diff(t)-b*D(a))*Y/a -beta*a*M*w,
    ])
    B_o = -sp.I*coeff*D(Y/a)
    multiplier = sp.Matrix([0,-beta*a*M])
    Af = sp.Matrix([[0,j*V/v],[-a*V,0]])
    m1, m2 = sp.symbols("m1 m2")
    local = sp.Matrix([m1,m2])
    K = -Af.inv()*(local+multiplier)
    return {
        **root_norm_checks(),
        "exact_two_potentials_absorb_full_reciprocal_divergence_and_rates": (
            converted-expected
        ).applyfunc(sp.simplify) == sp.zeros(2,1),
        "forward_block_retains_derivative_of_inverse_potential_map": sp.expand(
            B_o +sp.I*coeff*D(Y)/a+sp.I*coeff*D(1/a)*Y
        ) == 0,
        "actual_density_column_removed_by_complete_second_multiplier": (
            Af*K+local+multiplier
        ).applyfunc(sp.simplify) == sp.zeros(2,1),
        "omitting_density_source_leaves_a_reverse_multiplier": (
            Af*(-Af.inv()*local)+local+multiplier
        ).applyfunc(sp.simplify) == multiplier,
    }, {
        "scope": "SUPPLIED_BACKGROUND_FULL_RECIPROCAL_AND_LOCAL_DENSITY_COUPLED_CORE",
        "prepared_cross_norm_strict_upper": "0.201",
        "prepared_first_inverse_L2_strict_upper": "1.252",
        "full_constraint_remainder_and_background_persistence": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
