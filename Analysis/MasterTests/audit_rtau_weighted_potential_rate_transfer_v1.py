"""Independent exact material, weak commutator and weighted-rate controls."""

import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_weighted_potential_rate_transfer_v1_20261201/receipt.json"


def calculate():
    x, t = s.symbols("x t", real=True)
    hessian = s.Matrix([[2 + t, t / 3], [t / 3, 3 - t]])
    offset = s.Matrix([t, 2 * t])
    canonical = s.Matrix([3 + t, 4 - t])
    lapse, lapse_gradient = 1 + t / 4, 2 - t / 3
    affine = s.Matrix([1 + t, 2 - t])
    normalized = hessian.inv() * (canonical - offset)
    material = lapse * normalized - affine * lapse_gradient
    normalized_rate = hessian.inv() * (
        canonical.diff(t) - offset.diff(t) - hessian.diff(t) * normalized
    )
    material_rate = (
        lapse * normalized_rate + lapse.diff(t) * normalized
        - affine.diff(t) * lapse_gradient - affine * lapse_gradient.diff(t)
    )

    slope_diffusion = 2 + x + t * x**2
    first_order = 1 - x**2 + t * x
    advection = 3 + x**2 + t * x**3
    clock = x**4 - x + t * x**3

    def elliptic(value):
        return -slope_diffusion * s.diff(value, x, 2) - first_order * s.diff(value, x)

    derivative = s.diff
    direct = elliptic(advection * derivative(clock, x)) - advection * derivative(elliptic(clock), x)
    weak = (
        (advection * derivative(slope_diffusion, x) - slope_diffusion * derivative(advection, x))
        * derivative(clock, x, 2)
        + derivative(-slope_diffusion * derivative(advection, x) * derivative(clock, x), x)
        + (
            (derivative(slope_diffusion, x) - first_order) * derivative(advection, x)
            + advection * derivative(first_order, x)
        ) * derivative(clock, x)
    )

    # The output potential has a fixed nonuniform coordinate mean.
    # Its elliptic source has an independently moving physical weight.
    ones = s.ones(2, 1)
    inherited_weights = s.Matrix([2, 1])
    v = s.Matrix([2 + t, 3 - t / 2])
    source = s.Matrix([4 + t / 5, 1 - t])
    stiffness = 1 + t / 6
    laplacian = stiffness * s.Matrix([[1, -1], [-1, 1]])
    mean = v.dot(source) / v.dot(ones)
    projected = s.diag(*v) * (source - mean * ones)
    raw_phi = (projected[0] / (2 * stiffness)) * s.Matrix([1, -1])
    phi = raw_phi - inherited_weights.dot(raw_phi) / inherited_weights.dot(ones) * ones

    source_only_mean = v.dot(source.diff(t)) / v.dot(ones)
    source_only_rate = s.diag(*v) * (source.diff(t) - source_only_mean * ones)
    coefficient_only_mean = v.diff(t).dot(source - mean * ones) / v.dot(ones)
    coefficient_only_rate = (
        s.diag(*v.diff(t)) * (source - mean * ones) - v * coefficient_only_mean
        - laplacian.diff(t) * phi
    )
    zero_at_start = lambda matrix: all(s.simplify(value.subs(t, 0)) == 0 for value in matrix)
    transfer = json.loads((ROOT / PARENT).read_bytes())["details"]
    return {
        "canonical_material_rate_retains_hessian_and_both_affine_lapse_terms": (
            zero_at_start(material.diff(t) - material_rate)
            and not zero_at_start(hessian.diff(t) * normalized)
            and not zero_at_start(affine * lapse_gradient.diff(t))
            and not zero_at_start(affine.diff(t) * lapse_gradient)
        ),
        "weak_commutator_and_its_full_rate_equal_direct_differentiation": (
            s.expand(direct - weak) == 0 and s.expand(derivative(direct - weak, t)) == 0
            and s.expand(derivative(advection, x, t)) != 0
        ),
        "moving_green_rate_decomposes_into_actual_coefficient_and_source_rates": (
            zero_at_start(laplacian * phi - projected)
            and zero_at_start(laplacian * phi.diff(t) - source_only_rate - coefficient_only_rate)
            and not zero_at_start(source_only_rate) and not zero_at_start(coefficient_only_rate)
            and coefficient_only_mean.subs(t, 0) != 0
        ),
        "fixed_output_mean_is_inherited_and_both_rate_rows_are_compatible": (
            s.simplify(inherited_weights.dot(phi)) == 0
            and s.simplify(ones.dot(phi)) != 0
            and s.simplify(ones.dot(source_only_rate)) == 0
            and s.simplify(ones.dot(coefficient_only_rate)) == 0
        ),
        "transfer_bounds_keep_physical_weak_slot_rates_and_duration_open": (
            transfer["potential_and_rate_transfer_upper"] == "1e3360"
            and transfer["rates_of_reconstructed_slots_in_physical_tangent_norm"] == "OPEN"
            and transfer["numerical_duration"] == "OPEN"
        ),
    }, {"scope": "EXACT_MATERIAL_LEGENDRE_WEAK_COMMUTATOR_AND_WEIGHTED_TRANSFER_CONTROLS"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
