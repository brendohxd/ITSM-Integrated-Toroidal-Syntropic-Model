"""Differentiate the prepared reciprocal force energy in physical momentum."""
import json
from pathlib import Path

import numpy as np
import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_MOVING_FAST_FORM_V1_SPEC_2026-11-29.md"
PARENT = BASE + "rtau_compatible_mass_rate_audit_v1_20261129/receipt.json"
SOURCES = (
    GATE + "RES001_RTAU_COMPATIBLE_MASS_RATE_V1_REPORT_2026-11-29.md",
    GATE + "RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_REPORT_2026-11-28.md",
    GATE + "RES001_RTAU_CONSTRAINED_FAST_TEST_LIFT_V2_REPORT_2026-11-27.md",
    BASE + "rtau_compatible_mass_rate_v1_20261129/receipt.json",
)


def spectral_checks():
    u, v, t = sp.symbols("u v t", positive=True)
    normalization = (u + v) / 2
    sqrt_rate = ((u**2 - 1) + (v**2 - 1)) / (2 * (u + v))
    derivative = normalization + sqrt_rate
    return {
        "density_integral_equals_reciprocal_spectral_sum": sp.integrate(
            sp.exp(-t * (u + v)), (t, 0, sp.oo)
        ) == 1 / (u + v),
        "physical_chart_sylvester_split": sp.cancel(
            derivative - u - (v**2 - 1) / (u + v)
        ) == 0,
        "kernel_input_has_entire_high_order_term": sp.cancel(derivative.subs(v, 1) - u) == 0,
        "dropping_both_chart_factors_loses_order_two_term": (
            sp.limit(sqrt_rate / u, u, sp.oo) == sp.Rational(1, 2)
            and sp.limit(derivative / u, u, sp.oo) == 1
        ),
    }


def nonflat_control():
    count = 25
    z = 2 * np.pi * np.arange(count) / count
    frequencies = np.fft.fftfreq(count, 1 / count)
    fourier = np.fft.fft(np.eye(count), axis=0, norm="ortho")
    D = (fourier.conj().T @ (1j * frequencies[:, None] * fourier)).real
    P = -D @ ((1 + 0.07 * np.cos(z))[:, None] * D)
    B = (1 + 0.09 * np.sin(z))[:, None] * P * (1 + 0.11 * np.cos(z))
    f = np.sin(4 * z) + 0.2 * np.cos(3 * z)
    L, U = np.linalg.eigh(B.T @ B + np.eye(count))
    lam = np.sqrt(L)
    F = U.T @ (f[:, None] * U)
    divided = ((lam**2 - 1)[:, None] + (lam**2 - 1)) / (
        2 * (lam[:, None] + lam)
    )
    physical_derivative = U @ (((lam[:, None] + lam) / 2 + divided) * F) @ U.T
    split = lam[:, None] + (lam**2 - 1) / (lam[:, None] + lam)
    split_residual = np.linalg.norm(physical_derivative - U @ (split * F) @ U.T)

    def energy_matrix(step):
        M = np.sqrt(1 + step * f)
        perturbed = B * M
        values, vectors = np.linalg.eigh(perturbed.T @ perturbed + np.eye(count))
        return M[:, None] * ((vectors * np.sqrt(values)) @ vectors.T) * M

    step = 0.0002
    difference = (energy_matrix(step) - energy_matrix(-step)) / (2 * step)
    scale = np.linalg.norm(physical_derivative)
    return {
        "nonflat_matrix_control_of_exact_form_split": split_residual / scale < 1e-12,
        "nonflat_independent_finite_difference_in_physical_chart": (
            np.linalg.norm(difference - physical_derivative) / scale < 1e-7
        ),
    }


def calculate():
    compatible = json.loads((ROOT / SOURCES[-1]).read_bytes())
    return {
        **spectral_checks(),
        **nonflat_control(),
        "actual_sign_resolved_compatible_rate_parent": (
            all(row["passed"] for row in compatible["checks"])
            and compatible["details"]["actual_cell"] == 2
            and sp.Rational(compatible["details"]["mass_rate_D2Z_coefficient_outward"][1]) < 0
        ),
    }, {
        "scope": "ACTUAL_PREPARED_FAST_GRAPH_COEFFICIENT_RATE_TERM",
        "separate_Hminus1_mass_rate_form_bound": "REJECTED",
        "full_coupled_energy_with_mixed_terms": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
