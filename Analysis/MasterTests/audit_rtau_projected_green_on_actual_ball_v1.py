"""Exact independent controls for the projected constraint and Green bounds."""

import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_PROJECTED_GREEN_ON_ACTUAL_BALL_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_projected_green_on_actual_ball_v1_20261201/receipt.json"


def calculate():
    # An exact two-node periodic divergence discretization with a common
    # null mode tests the two independent ways the Green operator moves.
    t = s.symbols("t")
    ones = s.ones(2, 1)
    v = s.Matrix([1 + t / 3, 1 - t / 5])
    stiffness = 1 + t / 7
    laplacian = stiffness * s.Matrix([[1, -1], [-1, 1]])
    source = s.Matrix([2, 5])
    weighted_mean = (v.dot(source)) / v.dot(ones)
    projected = s.diag(*v) * (source - weighted_mean * ones)
    phi = projected[0] * s.Matrix([1, -1]) / (2 * stiffness)
    green_rate_balance = (laplacian * phi.diff(t) - projected.diff(t) + laplacian.diff(t) * phi)
    omitted_mean = s.diag(*v.diff(t)) * (source - weighted_mean * ones)

    # Direct differentiation of the two-point constrained inverse with
    # unequal weights gives the original eliminated-momentum mean.
    momentum = s.diag(2 + t, 3 - t)
    omega = s.diag(1, 2)
    reduced_source = s.Matrix([4, -1])
    normalization = (ones.T * omega * momentum * ones)[0]
    constant = (ones.T * omega * momentum * reduced_source)[0] / normalization
    eliminated = momentum * (reduced_source - constant * ones)
    frozen_normalization = (ones.T * omega * momentum * reduced_source)[0] / normalization.subs(t, 0)

    # Direct variation of an affine quadratic action in a nontrivial
    # canonical slot and comparison with the variation at fixed rate.
    q, d, pi, rate = s.symbols("q d pi rate")
    lagrangian = q * d + d * rate + (2 + q) * rate**2 / 2
    physical_rate = (pi - d) / (2 + q)
    canonical = lagrangian.subs(rate, physical_rate) - pi * physical_rate
    base = json.loads((ROOT / PARENT).read_bytes())["details"]
    return {
        "weighted_projection_and_original_potential_mean_exact": (
            s.simplify(ones.dot(projected)) == 0 and s.simplify(ones.dot(phi)) == 0
            and all(s.simplify(value) == 0 for value in laplacian * phi - projected)
        ),
        "moving_source_mean_and_stiffness_have_independent_nonzero_effects": (
            all(s.simplify(value) == 0 for value in green_rate_balance)
            and ones.dot(omitted_mean).subs(t, 0) != 0
            and (laplacian.diff(t) * phi).subs(t, 0) != s.zeros(2, 1)
        ),
        "momentum_normalizer_preserves_weighted_mean_and_detects_frozen_denominator": (
            s.simplify(ones.dot(omega * eliminated)) == 0
            and s.simplify(ones.dot(omega * eliminated.diff(t))) == 0
            and (frozen_normalization - constant).diff(t).subs(t, 0) != 0
        ),
        "canonical_trace_differential_cancels_material_rate_derivative": all(
            s.simplify(canonical.diff(field) - expected) == 0
            for field, expected in (
                (q, lagrangian.diff(q).subs(rate, physical_rate)),
                (d, lagrangian.diff(d).subs(rate, physical_rate)),
                (pi, -physical_rate),
            )
        ),
        "certified_inverse_excludes_full_lift_and_residence": (
            base["projected_inverse_upper"] == 202
            and base["full_potential_map_inverse"] == base["numerical_duration"] == "OPEN"
        ),
    }, {"scope": "EXACT_WEIGHTED_GREEN_AND_CANONICAL_VARIATION_CONTROLS"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
