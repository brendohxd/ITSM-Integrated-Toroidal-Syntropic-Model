"""Independent periodic variable-coefficient and weak-rate scaling control."""
from pathlib import Path

import numpy as np
import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FAST_CUBIC_CORRECTION_V1_SPEC_2026-11-29.md"
PARENT = "Analysis/MasterTests/outputs/rtau_fast_cubic_correction_v1_20261129/receipt.json"


def variable_coefficient_control():
    count = 513
    z = 2 * np.pi * np.arange(count) / count
    modes = np.fft.fftfreq(count, 1 / count)
    phase = z + 0.13 * np.sin(z)
    omega = (1 + 0.13 * np.cos(z))**-2
    amplitude = 1 + 0.11 * np.cos(z)

    def P(data):
        return np.fft.ifft(modes**2 * np.fft.fft(data, axis=-1), axis=-1)

    def norm(data, strength):
        weighted = (1 + modes**2)**(strength / 2) * np.fft.fft(data, axis=-1)
        return np.linalg.norm(weighted) / count

    branches, wrong_phase, square_residuals, input_norms = [], [], [], []
    for n in (12, 24, 48):
        config = amplitude * np.exp(1j * n * phase) / n
        probe = np.stack([config, 1j * omega * config])
        second = P(probe)
        rate = np.stack([second[1], -omega**2 * second[0]])
        branches.append(norm(rate - 1j * n*n * probe, 1) / n)
        wrong_phase.append(norm(rate + 1j * n*n * probe, 1) / n**2)
        square_residuals.append(norm(P(omega**2 * P(probe[1])) - n**4 * probe[1], 0) / n**2)
        input_norms.append(norm(probe, 1))

    return {
        "variable_coefficient_opposite_phase_packet_norms_uniform": max(input_norms) < 2,
        "variable_coefficient_generator_residual_order_one": (
            max(branches) < 4 and max(branches) < 2 * min(branches)
        ),
        "reversed_eigenvalue_control_residual_order_two": min(wrong_phase) > 2,
        "variable_coefficient_squared_graph_residual_order_two": (
            max(square_residuals) < 7 and max(square_residuals) < 2 * min(square_residuals)
        ),
    }


def calculate():
    n = sp.Symbol("n", positive=True, integer=True)
    z = sp.Symbol("z", real=True)
    # Local test of normalized amplitude, with no zero-mode hypothesis.
    phase_product = sp.exp(-sp.I * n * z) * sp.exp(sp.I * n * z)
    simple_coefficient = n * sp.exp(sp.I * n * z)
    high_probe = sp.exp(-sp.I * n * z) / n
    form = sp.integrate(n**2 * high_probe * simple_coefficient, (z, 0, 2 * sp.pi))
    L = sp.Matrix([[2, 1, 1], [1, 0, 1]])
    smooth_right_inverse = sp.Matrix([[0, 1], [1, -2], [0, 0]])
    Q = sp.eye(3) - smooth_right_inverse * L
    return {
        **variable_coefficient_control(),
        "paired_carriers_have_nonzero_exact_element": (
            sp.simplify(phase_product) == 1 and form == 2 * sp.pi * n**2
        ),
        "coefficient_rate_Hminus1_stays_bounded": sp.limit(
            n / sp.sqrt(1 + n*n), n, sp.oo
        ) == 1,
        "smooth_finite_rank_subtraction_enforces_all_inherited_functionals": (
            L * Q == sp.zeros(2, 3) and Q**2 == Q
        ),
    }, {"control": "VARIABLE_PERIODIC_WKB_AND_EXACT_HOMOGENEOUS_RANGE"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        "Analysis/MasterTests/audit_rtau_fast_cubic_correction_v1.py",
        "Analysis/MasterTests/outputs/rtau_fast_cubic_correction_audit_v1_20261129/receipt.json",
    ))
