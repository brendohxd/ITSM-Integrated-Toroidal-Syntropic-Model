"""Frozen planar quartic block, with no projection of the periodic kernels."""
from pathlib import Path

import numpy as np
import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_SPEC_2026-11-28.md"
PARENT = "Analysis/MasterTests/outputs/rtau_material_shift_domain_audit_v1_20261128/receipt.json"
REGULARITY = GATE + "RES001_RTAU_COUPLED_REGULARITY_V2_REPORT_2026-11-19.md"
MATERIAL = GATE + "RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md"


def symbolic_checks():
    z = sp.Symbol("z", real=True)
    b, sigma = sp.symbols("b sigma", positive=True)
    v, kap, lapse, mass_inverse = (
        sp.Function(name, positive=True)(z) for name in ("v", "kap", "N", "a")
    )
    Z, xi = (sp.Function(name)(z) for name in ("Z", "xi"))
    D = lambda f: sp.diff(f, z)
    volume_coefficient = v * kap
    weight = b * lapse * v
    d = weight * kap
    ell = D(volume_coefficient) / v

    configuration = -D(volume_coefficient * D(mass_inverse * xi)) / v
    momentum = D(volume_coefficient * D(b * lapse * Z))
    expected_configuration = (
        -kap * mass_inverse * D(D(xi))
        - (2 * kap * D(mass_inverse) + ell * mass_inverse) * D(xi)
        - (kap * D(D(mass_inverse)) + ell * D(mass_inverse)) * xi
    )
    expected_momentum = (
        d * D(D(Z))
        + (D(d) + d * D(lapse) / lapse) * D(Z)
        + b * D(volume_coefficient * D(lapse)) * Z
    )
    gZ, axi = weight * Z / v, mass_inverse * xi
    divergence = D(volume_coefficient * (axi * D(gZ) - gZ * D(axi)))
    time = sp.Symbol("t", positive=True)
    return {
        "actual_configuration_second_first_and_multiplication_terms": sp.expand(
            configuration - expected_configuration
        ) == 0,
        "actual_momentum_keeps_lapse_gradient_and_multiplication": sp.simplify(
            momentum - expected_momentum
        ) == 0,
        "omitting_lapse_gradient_changes_first_derivative": sp.simplify(
            sp.expand(momentum).coeff(D(Z)) - D(d)
        ) == d * D(lapse) / lapse,
        "pointwise_weighted_energy_flux": sp.simplify(
            weight * Z * configuration + axi * momentum - divergence
        ) == 0,
        "configuration_kernel_keeps_weighted_constant": sp.simplify(
            configuration.subs(xi, 1 / mass_inverse).doit()
        ) == 0,
        "momentum_kernel_keeps_weighted_constant": sp.simplify(
            momentum.subs(Z, 1 / (b * lapse)).doit()
        ) == 0,
        "quadratic_K_integral_gives_graph_half_power": sp.integrate(
            sigma**2 / (1 + time**2 * sigma**2), (time, 0, sp.oo)
        ) == sp.pi * sigma / 2,
    }


def fourier_control():
    samples = 65
    phase = 2 * np.pi * np.arange(samples) / samples
    modes = np.fft.fftfreq(samples, 1 / samples)
    fft = np.fft.fft(np.eye(samples), axis=0, norm="ortho")
    derivative = (fft.conj().T @ (1j * modes[:, None] * fft)).real
    metric_density = 1.1 + 0.07 * np.cos(phase)
    lapse = np.exp(-0.11 * np.sin(phase))
    v_kap = 1 + 0.12 * np.cos(phase)
    weight = lapse * metric_density
    left = np.sqrt(weight) / metric_density
    P = -(derivative @ (v_kap[:, None] * derivative))
    test = np.cos(2 * phase) + 0.3 * np.sin(5 * phase)
    h1, h2, energies, generator_defects, kernel_defects = [], [], [], [], []
    for frequency in (2, 4, 8, 16, 24):
        a = 1 + 0.2 * np.sin(frequency * phase) / frequency
        right = np.sqrt(a)
        B = left[:, None] * P * right
        U, singular_values, Vh = np.linalg.svd(B)
        spectral = np.sqrt(1 + singular_values**2)
        weight_x = (U * spectral) @ U.T
        weight_y = (Vh.T * spectral) @ Vh
        numerator = np.linalg.norm(weight_x @ B - B @ weight_y)
        generator_defects.append(float(numerator / np.linalg.norm(weight_x @ B)))
        kernel_defects.append(float(max(
            np.linalg.norm(B @ (1 / right)),
            np.linalg.norm(B.T @ (1 / left)),
        ) / np.linalg.norm(P)))
        x, y = np.sqrt(weight) * test, right * np.roll(test, 1)
        h1.append(float(np.sqrt(1 + 0.02 * (1 + frequency**2) / frequency**2)))
        h2.append(float(np.sqrt(1 + 0.02 * (1 + frequency**2)**2 / frequency**2)))
        energies.append(float((x @ weight_x @ x + y @ weight_y @ y) / samples))

    return {
        "finite_control_both_weighted_zero_modes": max(kernel_defects) < 1e-12,
        "finite_control_spectral_weight_commutes_with_generator": max(generator_defects) < 1e-12,
        "mass_profiles_bounded_H1_and_growing_H2": max(h1) < 1.02 and h2[-1] > 3 * h2[0],
        "finite_control_energy_uniform_for_sampled_profiles": max(energies) < 2 * min(energies),
    }, {
        "mass_inverse_H1": [f"{x:.7f}" for x in h1],
        "mass_inverse_H2": [f"{x:.7f}" for x in h2],
        "doubled_energy_on_test": [f"{x:.7f}" for x in energies],
        "max_relative_adjoint_defect_less_than": "1e-12",
        "scope": "FROZEN_RAW_RECIPROCAL_FORCE_BLOCK_WITH_ALL_PERIODIC_MODES",
        "moving_coupled_energy": "OPEN",
    }


def calculate():
    checks, details = fourier_control()
    return {**symbolic_checks(), **checks}, details


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (REGULARITY, MATERIAL))
