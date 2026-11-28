"""Reconstruct B1 preparation inputs from the original flux and diagonal jets."""
import argparse
import json
from pathlib import Path

import sympy as sp

from r4c1_portal_probe_lift_v1 import BASE, FINITE, ROOT, digest, load, snapshot
from r4c1_portal_retarded_jet_v1 import event


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_R4C1_PORTAL_LEDGER_MATCH_V1_SPEC_2026-11-29.md"
PARENT = BASE + "r4c1_portal_preparation_match_audit_v1_20261129/receipt.json"


def record(calculate, source, parent, extra=()):
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--out", type=Path)
    modes.add_argument("--replay", type=Path)
    args = parser.parse_args()
    pins = dict(load(parent)["source_pins"])
    for name in (SPEC, source, parent, *extra):
        found = digest(ROOT / name)
        assert name not in pins or pins[name] == found, name
        pins[name] = found
    before = snapshot(pins)
    checks, details = calculate()
    checks["all_pins_and_sidecars_preserved"] = snapshot(pins) == before
    data = {"checks": [{"name": name, "passed": bool(ok)} for name, ok in checks.items()],
            "details": details, "source_pins": pins,
            "scope": "OLD_B1_ELL4_FIXED_SCALE_AND_CONFORMAL_FACTOR_WITH_VARIED_DUST_AND_CLOCK_RATE",
            "review_status": "DEFERRED", "physics_pass": False, "gate_effect": "NONE"}
    payload = (json.dumps(data, indent=2, sort_keys=True) + "\n").encode()
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        path = args.out / "receipt.json"
        path.write_bytes(payload)
        path.with_suffix(".json.sha256").write_text(digest(path) + "\n", encoding="ascii")
    else:
        assert (args.replay / "receipt.json").read_bytes() == payload, "Replay differs"
    failed = [name for name, ok in checks.items() if not ok]
    print(json.dumps({"checks": len(checks), "failed": failed, "details": details,
                      "pins": len(pins), "replay": bool(args.replay)}))
    assert not failed, failed


def calculate():
    parent, op, _, seed = event()
    a, H, u, ud, v, vd, r, rd, p, rho, C = op.bg
    ell = sp.Symbol("ell", positive=True)
    tables = load(FINITE + "matrices.json")
    symbols = {**op.sy, "ell": ell, "sqrt": sp.sqrt, "I": sp.I}
    G, Q = [parent.import_matrix(tables[key], symbols).subs(ell, 4)
            for key in ("full_generator", "full_field_reconstruction")]
    F = -Q[parent.old.IDX["Sx"], :] / (sp.I * a)
    F_t = op.dtm(F)
    free = {key: val for key, val in seed.items() if key not in (u, r, vd, rd, p, rho)}
    columns = (16, 18)
    first = [sp.factor(((F * G[:, i])[0] + F_t[i]).subs(free)) for i in columns]
    second = [sp.factor(((F * (G * G[:, i] + op.dtm(G[:, i])))[0]
                         + 2*(F_t * G[:, i])[0] + op.dt(F_t[i])).subs(free))
              for i in columns]
    rate = sp.solve(first[1] - first[1].subs(rd, sp.Rational(1, 4)), rd)[0]
    density = sp.solve(-rate / rho + sp.Rational(5, 4), rho)[0]
    reduced = {**free, rd: rate, rho: density}
    normal = {key: val for key, val in reduced.items() if key != H}
    R3 = (G[18, 8] + (G[18, 10:] * G[10:, 18])[0] + op.dt(G[18, 18])).subs(reduced)
    x, y, w_eff = sp.symbols("x y w_eff", nonnegative=True)
    r3 = sp.factor(R3.subs({u**2: x, r**2: y, vd**2: w_eff - 3*p**2 + sp.Rational(3, 25)}))
    con = sp.expand((-3360 * op.constraint.subs(reduced)).subs(
        {u**2: x, r**2: y, vd**2: w_eff - 3*p**2 + sp.Rational(3, 25)}
    ))
    w_solution = sp.solve(r3 - r3.subs({x: 1, y: 1, w_eff: 1}), w_eff)[0]
    E = sp.expand(con.subs(w_eff, w_solution))
    y_flux = (2341/u - 21*u**4 - 280*u**2 - 1680)/360
    eliminated = sp.factor(E.subs({x: u**2, y: y_flux}))
    f = sp.Poly(sp.cancel(eliminated * 1080 * u**2 / (u-1)), u)
    p_signs = {
        r_sign: sp.solve(second[1].subs({u: 1, rd: rate, r: r_sign})
                         - second[1].subs({u: 1, rd: rate, r: 1, p: sp.Rational(1, 5)}), p)[0]
        for r_sign in (-1, 1)
    }
    X, Y = sp.symbols("X Y", nonnegative=True)
    return {
        "reservoir_diagonal_second_jet_fixes_expansion": G[18, 18].subs(normal) == -3*H,
        "original_first_flux_derivatives_fix_rd_and_dust_density": (
            first == [0, 5*rd/44] and rate == sp.Rational(1, 4) and density == sp.Rational(1, 5)
        ),
        "radial_flux_second_jet_is_exact_and_clock_rate_independent": sp.cancel(
            second[0] + u*(360*r**2 + 21*u**4 + 280*u**2 + 1680)/7392
        ) == 0,
        "reservoir_flux_second_jet_keeps_clock_rate_and_odd_r_term": sp.cancel(
            second[1] + (-346500*p*rd + 247500*r**3 + 371250*r*u**2 + 3465000*r
                         + 3331*sp.sqrt(4006695)*rd)/7623000
        ) == 0,
        "reservoir_diagonal_and_friedmann_keep_only_combined_clock_and_tangential_energy": (
            r3.diff(p) == 0 and con.diff(p) == 0 and w_solution == (11*x+22*y+37)/70
        ),
        "physical_squares_require_u_less_than_two": (
            E.subs({x: 3, y: 0}) == 822
            and all(value >= 0 for value in sp.Poly(E.subs({x: X+3, y: Y}), X, Y).coeffs())
        ),
        "radial_flux_elimination_has_no_other_root_on_the_physical_range": (
            f.nth(9) == f.nth(8) == 441 and f.nth(5)+441*(2**4+2**3) < 0
            and all(f.nth(j) <= 0 for j in range(8))
            and f.nth(0) < 0 and sp.degree(f) == 9
        ),
        "reservoir_flux_selects_only_registered_sign_and_clock_rate": (
            p_signs == {-1: -sp.Rational(3293, 35), 1: sp.Rational(1, 5)}
            and 3*p_signs[-1]**2 > sp.Rational(28, 25)
            and sp.Rational(28, 25) - 3*p_signs[1]**2 == 1
        ),
    }, {
        "flux_jet_1": list(map(str, first)), "flux_jet_2": list(map(str, second)),
        "radial_flux_elimination_factor": str(f.as_expr()),
        "forced_negative_r_clock_rate": str(p_signs[-1]),
        "forced_matched_squares": [1, 1, 1],
        "derived_dust_density": str(density), "derived_positive_r_clock_rate": str(p_signs[1]),
        "different_portal_strength_preparation": "EXCLUDED_WITH_FIXED_A_AND_C",
    }


if __name__ == "__main__":
    record(calculate, SELF, PARENT, (FINITE + "matrices.json",))
