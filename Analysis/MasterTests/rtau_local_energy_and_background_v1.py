"""Test physical-gradient energy and sufficient raw force coefficient regularity."""
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_LOCAL_ENERGY_AND_BACKGROUND_V1_SPEC_2026-11-29.md"
PARENT = BASE + "rtau_fast_cubic_correction_audit_v2_20261129/receipt.json"
SOURCES = (
    GATE + "RES001_RTAU_FAST_CUBIC_CORRECTION_V1_REPORT_2026-11-29.md",
    GATE + "RES001_RTAU_COUPLED_REGULARITY_V2_REPORT_2026-11-19.md",
    GATE + "RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_REPORT_2026-11-28.md",
    GATE + "RES001_RTAU_ACTUAL_FORCE_PAIR_V1_SPEC_2026-11-05.md",
    BASE + "rtau_compatible_mass_rate_v1_20261129/receipt.json",
)


def calculate():
    q, n = sp.symbols("q n", real=True)
    coefficient, test, kap, ell, phase = (
        sp.Function(name)(q) for name in ("da", "xi0", "kap", "ell", "theta")
    )
    D = lambda value: sp.diff(value, q)
    fast_D = lambda value: D(value) + sp.I * n * D(phase) * value
    # The external derivative acts on the full varied divergence.
    row = -kap * fast_D(fast_D(coefficient * test)) - ell * fast_D(coefficient * test)
    full = sp.Poly(sp.expand(fast_D(row)), n)
    omit = -kap * (coefficient*D(D(test)) + 2*fast_D(coefficient)*D(test))
    omit -= ell * coefficient * D(test)
    omitted = sp.Poly(sp.expand(fast_D(omit)), n)
    a, g, k, ap, beta, probe = sp.symbols("a g k ap beta probe", positive=True)
    d = g*k
    omega = sp.sqrt(k*a*d)
    local = sp.I * omega*g * k * ap * omega/(k*a) * beta**2 * probe / omega**2
    spectral = sp.I * sp.sqrt(a)*omega/(k*a) * ap*d/a/omega * beta**2 * sp.sqrt(a)*probe
    t, value, lam = sp.symbols("t value lam", positive=True)
    data = json.loads((ROOT / SOURCES[-1]).read_bytes())["details"]
    return {
        "full_local_generator_derivative_has_third_derivative_of_mass_variation": (
            full.degree() == 3 and sp.expand(
                full.nth(3) - sp.I * kap * D(phase)**3 * coefficient * test
            ) == 0
        ),
        "omit_zero_order_potential_control_loses_highest_term": omitted.degree() == 2,
        "local_gradient_and_graph_leading_matrix_elements_are_identical": (
            sp.simplify(local - spectral) == 0
            and sp.simplify(local - sp.I*g*ap*beta**2*probe/a) == 0
        ),
        "graph_quadratic_K_integral_preserves_common_relative_bound": (
            sp.integrate(lam**2 * value / (1+t**2*lam**2), (t, 0, sp.oo))
            == sp.pi * lam * value / 2
        ),
        "sign_resolved_actual_patch_inherited": (
            data["actual_cell"] == 2 and sp.Rational(data["mass_rate_D2Z_coefficient_outward"][1]) < 0
        ),
    }, {
        "scope": "ACTUAL_PREPARED_LOCAL_RECIPROCAL_TEST_AND_CONDITIONAL_GRAPH_BOUND",
        "local_coefficient_rate_order": "n",
        "local_generator_rate_order": "n^2",
        "sufficient_background_regularities": {"q": "H3", "p": "H2", "Z": "H3"},
        "strong_background_persistence_and_full_coupled_energy": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
