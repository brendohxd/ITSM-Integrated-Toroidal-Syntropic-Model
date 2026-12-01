"""Independent moving compatible basis and energy compression control."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_COMPATIBLE_GALERKIN_ENERGY_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_compatible_galerkin_energy_v1_20261130/receipt.json"


def calculate():
    t, k = sp.symbols("t k", real=True)
    A = sp.diag(2 + t, 3, 4)
    B = sp.Matrix([[1, 0], [0, 1], [t, 2]])
    residual = sp.Matrix([[-t, -2, 1]])
    skew = sp.Matrix([[0, k, -k], [-k, 0, 2*k], [k, -2*k, 0]])
    G = A.inv() * skew
    M = B.T * A * B
    connection = B.T * A * B.diff(t)
    u = sp.Matrix(sp.symbols("u1 u2"))
    restricted = B.T * A * G * B
    u_rate = M.inv() * (restricted - connection) * u
    v, v_rate = B * u, B * u_rate + B.diff(t) * u
    energy_derivative = 2 * v.dot(A * v_rate) + v.dot(A.diff(t) * v)
    step_without_drift = B * (M.inv() * restricted * u) + B.diff(t) * u

    mean_vector = sp.Matrix([1, 0, 1])
    projection = B * M.inv() * B.T * A
    at_zero = lambda value: value.subs(t, 0)
    zero = lambda value: all(sp.cancel(entry) == 0 for entry in value)
    return {
        "moving_basis_is_compatible_and_derivative_carries_constraint_rate": (
            residual * B == sp.zeros(1, 2)
            and zero(residual * v_rate + residual.diff(t) * v)
        ),
        "weak_compression_cancels_full_skew_part_at_arbitrary_frequency": (
            restricted + restricted.T == sp.zeros(2)
            and sp.cancel(energy_derivative - v.dot(A.diff(t) * v)) == 0
        ),
        "freezing_the_trial_basis_creates_a_nonzero_energy_term": (
            sp.cancel(at_zero(2 * v.dot(A * step_without_drift))) != 0
        ),
        "energy_projection_preserves_compatible_zero_mode_vectors": (
            zero(at_zero(projection * B - B))
            and at_zero(residual * mean_vector) != sp.zeros(1, 1)
            and zero(at_zero(residual * projection * mean_vector))
        ),
    }, {"fixture": "INDEPENDENT_MOVING_CONSTRAINT_ENERGY_METRIC_AND_SKEW_COMPRESSION"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
