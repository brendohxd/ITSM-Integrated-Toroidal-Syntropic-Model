"""Quadratic-action reconstruction and exact admissible-root count."""
from pathlib import Path

import sympy as sp

import test_01_r4c1_b1_propagator_v1 as bg
from r4c1_portal_ledger_match_v1 import BASE, ROOT, load, record


SELF = Path(__file__).relative_to(ROOT).as_posix()
PARENT = BASE + "r4c1_portal_ledger_match_v1_20261129/receipt.json"


def calculate():
    variables, wave, flow, initial, generator, _, rec = bg.symbolic_inputs()
    a, H, u, v, r, ud, vd, rd, p, _, rho = variables
    seed = dict(zip(variables, initial))
    free = {key: val for key, val in seed.items() if key not in (u, r, vd, rd, p, rho)}
    Q = rec[3, :].subs(wave, 4)
    F = -Q/(sp.I*a)
    G = generator.subs(wave, 4)
    time = lambda value: sum(value.diff(key)*rate for key, rate in zip(variables, flow))
    F1 = F.applyfunc(time) + F*G
    F2 = F1.applyfunc(time) + F1*G
    data = load(PARENT)["details"]
    text = {"u0": u, "r0": r, "r_dot": rd, "psi_dot": p}
    checks = {}
    for i, output in enumerate((F1, F2), 1):
        targets = [sp.sympify(entry, locals=text) for entry in data[f"flux_jet_{i}"]]
        actual = [sp.cancel(output[k].subs(free)) for k in (16, 18)]
        checks[f"quadratic_action_agrees_with_original_Euler_flux_jet_{i}"] = all(
            sp.cancel(v1-v2) == 0 for v1, v2 in zip(actual, targets)
        )
    u0 = sp.Symbol("u0")
    factor = sp.Poly(sp.sympify(data["radial_flux_elimination_factor"]), u0)
    checks["independent_Sturm_count_excludes_nonreference_physical_magnitude"] = (
        factor.count_roots(0, 2) == 0
        and factor.count_roots(2, sp.oo) == 1
        and factor.count_roots(sp.Rational(5647,1000), sp.Rational(5649,1000)) == 1
    )
    sign = sp.Rational(data["forced_negative_r_clock_rate"])
    checks["negative_reservoir_sign_requires_negative_tangential_square"] = (
        sp.Rational(28, 25) - 3*sign**2 == -sp.Rational(1301207, 49)
    )
    return checks, {"scope": "QUADRATIC_ACTION_FLUX_AND_PHYSICAL_ROOT_AUDIT"}


if __name__ == "__main__":
    record(calculate, SELF, PARENT, (
        "Analysis/MasterTests/test_01_r4c1_b1_propagator_v1.py", bg.PARENT, bg.DRIFT, bg.INSTANT,
    ))
