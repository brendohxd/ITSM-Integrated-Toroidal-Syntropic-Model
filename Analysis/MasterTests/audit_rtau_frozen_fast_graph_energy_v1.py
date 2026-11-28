"""Independent kernel, lapse and energy controls using periodic trigonometry."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_SPEC_2026-11-28.md"
PARENT = "Analysis/MasterTests/outputs/rtau_frozen_fast_graph_energy_v1_20261128/receipt.json"


def calculate():
    z = sp.Symbol("z", real=True)
    n = sp.Symbol("n", integer=True, positive=True)
    D = lambda f: sp.diff(f, z)
    v = 2 + sp.cos(z) / 3
    vk = 1 + sp.cos(z) / 4
    lapse = 2 + sp.sin(z) / 3
    inverse_mass = 2 + sp.sin(2 * z) / 3
    phi = sp.cos(z) + sp.sin(2 * z)
    chi = sp.cos(3 * z) + sp.sin(z)

    # Work in the original variables, with the conjugacy factors removed.
    Z, xi = phi / lapse, chi / inverse_mass
    rate_Z = -D(vk * D(chi)) / v
    rate_xi = D(vk * D(phi))
    closed_flux = v * lapse * sp.diff(Z, z) + v * D(lapse) * Z
    integral = sp.integrate(phi * v * rate_Z + chi * rate_xi, (z, -sp.pi, sp.pi))
    omitted_rate = D(vk * lapse * D(Z))
    symmetry_defect = sp.simplify((omitted_rate - rate_xi).subs(z, 0))

    # Constant geometry: Fourier two-by-two generator with positive masses.
    c, a, kappa = sp.symbols("c a kappa", positive=True)
    M = sp.Matrix([[0, a * kappa * n**2], [-c * n**2, 0]])
    H0 = sp.diag(c / kappa, a)
    H1 = sp.sqrt(1 + (a * c * kappa) * n**4) * H0
    return {
        "periodic_energy_integral_exactly_zero": integral == 0,
        "full_rate_keeps_lapse_gradient": sp.simplify(closed_flux - v * D(phi)) == 0,
        "nonconstant_lapse_control_rejects_omission": symmetry_defect.is_zero is False,
        "Fourier_energy_in_form_domain_is_exact_invariant": H1 * M + M.T * H1 == sp.zeros(2),
        "Fourier_zero_mode_has_positive_kinematic_norm": H1.subs(n, 0) == H0,
        "Fourier_energy_spectral_factor_order_two": sp.simplify(
            sp.limit((H1[0, 0] / H0[0, 0]) / n**2, n, sp.oo)
            - sp.sqrt(a * c * kappa)
        ) == 0,
        "two_periodic_constant_potentials_have_zero_generator": all(
            sp.simplify(x) == 0 for x in (-D(vk * D(sp.S.One)) / v, D(vk * D(sp.S.One)))
        ),
    }, {
        "omitted_lapse_term_momentum_defect_at_z_zero": str(symmetry_defect),
        "analytic_field_equivalence_in_report": True,
        "coupled_and_moving_terms": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
