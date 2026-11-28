"""Independent inverse-function and periodic derivative-loss checks."""
from pathlib import Path
import json

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FAST_MASS_RATE_V1_SPEC_2026-11-29.md"
PARENT = "Analysis/MasterTests/outputs/rtau_fast_mass_rate_v3_20261129/receipt.json"


def calculate():
    w = sp.Symbol("w", positive=True)
    gamma, tilt, grad, kap, v, N, A, K = map(sp.Rational, (
        "3/2", "1/3", "2/5", "7/6", "6/5", "5/4", "1/100", "3/2",
    ))
    p = w / N
    Y = (gamma * p + tilt * grad)**2 - p**2 + kap * grad**2
    density = N * v * (K * (gamma * p + tilt * grad)**2 / 2 - A * Y**sp.Rational(3, 2))
    momentum = sp.diff(density, w)
    inverse_mass = 1 / sp.diff(momentum, w)
    value = sp.simplify((sp.diff(inverse_mass, w) * inverse_mass).subs(w, 1))
    c = gamma**2 - 1
    j = c * p + gamma * tilt * grad
    expected = 3 * A * v * j * (3 * c * Y - j**2) * inverse_mass**3 / (N**2 * Y**sp.Rational(3, 2))

    z = sp.Symbol("z", real=True)
    n = sp.Symbol("n", integer=True, positive=True)
    mode = sp.sin(n * z) / n
    mode_norm2 = sp.integrate(mode**2 + sp.diff(mode, z)**2, (z, 0, 2 * sp.pi))
    loss_norm2 = sp.integrate(sp.diff(mode, z, 2)**2, (z, 0, 2 * sp.pi))
    receipt = json.loads((ROOT / PARENT).read_bytes())
    rows = receipt["details"]["cells"]
    negative = [row["cell"] for row in rows if row["sign"] == "negative"]
    return {
        "direct_inverse_function_chain_matches_full_density": value == sp.simplify(expected.subs(w, 1)),
        "positive_temporal_mass_and_nonzero_sensitivity_in_control": (
            sp.diff(momentum, w).subs(w, 1).is_positive and value.is_positive
        ),
        "mean_preserving_periodic_test": sp.integrate(mode, (z, 0, 2 * sp.pi)) == 0,
        "periodic_H1_input_stays_bounded": sp.simplify(mode_norm2 - sp.pi * (1 + 1 / n**2)) == 0,
        "second_derivative_L2_output_grows_linearly": sp.simplify(loss_norm2 - sp.pi * n**2) == 0,
        "negative_certificate_is_strict_in_displayed_enclosures": bool(negative) and all(
            sp.Rational(row["D2Z_coefficient"][1]) < 0
            for row in rows if row["cell"] in negative
        ),
    }, {
        "negative_coefficient_cells": negative,
        "scope": "RAW_ROW_AND_UNCONSTRAINED_LOSS_CONTROL",
        "full_reconstructed_rate": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
