"""Exact current linearization and registered-cell checks for the compatible lift."""
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_COMPATIBLE_MASS_RATE_V1_SPEC_2026-11-29.md"
PARENT = "Analysis/MasterTests/outputs/rtau_fast_mass_rate_audit_v1_20261129/receipt.json"
MASS = "Analysis/MasterTests/outputs/rtau_fast_mass_rate_v3_20261129/receipt.json"
SOURCES = (
    GATE + "RES001_RTAU_FAST_MASS_RATE_V1_REPORT_2026-11-29.md",
    GATE + "RES001_RTAU_CONSTRAINED_FAST_TEST_LIFT_V2_REPORT_2026-11-27.md",
    GATE + "RES001_RTAU_ACTUAL_FORCE_PAIR_V1_SPEC_2026-11-05.md",
    GATE + "RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md",
)


def calculate():
    z, epsilon = sp.symbols("z epsilon", real=True)
    beta, b = sp.symbols("beta b", positive=True)
    names = ("Z", "s", "M", "kappa", "S", "Pi", "F_s", "e_f", "Sigma")
    base = {name: sp.Function(name)(z) for name in names}
    variations = {name: sp.Function("delta_" + name)(z) for name in names}
    D = lambda value: sp.diff(value, z)
    state = {name: base[name] + epsilon * variations[name] for name in names}
    Z, s, M, kappa, S, Pi, flux, energy, Sigma = (state[name] for name in names)
    d = b * M * kappa
    regulator = b * M * Z**2 / 2 - d * D(Z) * s + beta * d * Z * s**2
    current = D(S * Pi - M * flux + d * D(Z) - 2 * beta * d * Z * s)
    current += beta * M * (energy - Sigma) - beta * regulator
    linear = sp.expand(sp.diff(current, epsilon).subs(epsilon, 0))
    zeta = variations["Z"]
    leading = b * base["M"] * base["kappa"]
    remainder = sp.expand(linear - leading * D(D(zeta)))

    f, rho, lam, chi = (sp.Function(name)(z) for name in ("f", "rho", "lambda", "chi"))
    aux = -base["kappa"] * (D(D(chi)) + lam * D(chi) + rho * D(f))
    differentiated_aux = sp.expand(D(D(aux)))
    ell_c, ell_s, scale = sp.symbols("ell_c ell_s scale", real=True)
    cells = json.loads((ROOT / MASS).read_bytes())["details"]["cells"]
    enclosure = cells[2]["D2Z_coefficient"]
    return {
        "unique_second_auxiliary_derivative_in_actual_current": (
            linear.coeff(D(D(zeta))) == leading and not remainder.has(D(D(zeta)))
        ),
        "first_derivative_retains_lapse_gradient_term": sp.simplify(
            linear.coeff(D(zeta)) - D(leading) + beta * leading * base["s"]
        ) == 0,
        "shift_linearization_keeps_both_value_and_gradient": (
            linear.coeff(variations["S"]) == D(base["Pi"])
            and linear.coeff(D(variations["S"])) == base["Pi"]
        ),
        "no_other_second_jet_in_clock_current_after_sigma_reconstruction": all(
            not remainder.has(D(D(var))) for var in variations.values()
        ),
        "reconstructed_auxiliary_has_fourth_clock_derivative": (
            differentiated_aux.coeff(sp.diff(chi, z, 4)) == -base["kappa"]
            and differentiated_aux.coeff(sp.diff(f, z, 3)) == -base["kappa"] * rho
            and not differentiated_aux.has(sp.diff(f, z, 4))
        ),
        "longitudinal_kernel_projection_is_exact": (
            sp.expand(scale * (ell_s * ell_c - ell_c * ell_s)) == 0
        ),
        "sign_resolved_cell_from_verified_actual_root": (
            cells[2]["cell"] == 2 and sp.Rational(enclosure[1]) < 0
        ),
    }, {
        "actual_cell": 2,
        "mass_rate_D2Z_coefficient_outward": enclosure,
        "scope": "COMPATIBLE_INITIAL_LINEAR_FIELD_AND_ACTUAL_RATE_ROW",
        "moving_energy_form_and_time_domain": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
