"""Exact necessary diagonal and dust matching conditions for old B1 preparations."""
import argparse
import json
from pathlib import Path

import sympy as sp

from r4c1_portal_probe_lift_v1 import BASE, FINITE, ROOT, digest, load, snapshot
from r4c1_portal_retarded_jet_v1 import event


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_R4C1_PORTAL_PREPARATION_MATCH_V1_SPEC_2026-11-29.md"
PARENT = BASE + "r4c1_portal_two_time_audit_v1_20261128/receipt.json"
JET = BASE + "r4c1_portal_retarded_jet_v1_20261128/receipt.json"
TWO_TIME = BASE + "r4c1_portal_two_time_v1_20261128/receipt.json"
SOURCES = (
    FINITE + "matrices.json", JET, TWO_TIME,
    GATE + "RES001_R4C1_PORTAL_RESPONSE_V1_CONTRACT_2026-11-27.md",
    GATE + "RES001_R4C1_PORTAL_TWO_TIME_V1_REPORT_2026-11-28.md",
)


def record(calculate, source, parent, extra):
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out", type=Path)
    mode.add_argument("--replay", type=Path)
    args = parser.parse_args()
    pins = dict(load(parent)["source_pins"])
    for name in (SPEC, source, parent, *extra):
        current = digest(ROOT / name)
        assert name not in pins or pins[name] == current, name
        pins[name] = current
    before = snapshot(pins)
    checks, details = calculate()
    checks["pinned_bytes_sidecars_and_mtimes_preserved"] = snapshot(pins) == before
    data = {
        "checks": [{"name": name, "passed": bool(ok)} for name, ok in checks.items()],
        "details": details, "source_pins": pins,
        "scope": "OLD_B1_ELL4_FIXED_GEOMETRY_CLOCK_DUST_PREPARATION",
        "physical_response_window": "OPEN", "physics_pass": False,
        "gate_effect": "NONE", "review_status": "DEFERRED",
    }
    payload = (json.dumps(data, indent=2, sort_keys=True) + "\n").encode()
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        path = args.out / "receipt.json"
        path.write_bytes(payload)
        path.with_suffix(".json.sha256").write_text(digest(path) + "\n", encoding="ascii")
    else:
        assert (args.replay / "receipt.json").read_bytes() == payload, "Replay differs"
    failed = [name for name, ok in checks.items() if not ok]
    print(json.dumps({"checks": len(checks), "failed": failed, "pins": len(pins),
                      "replay": bool(args.replay), "details": details}))
    assert not failed, failed


def calculate():
    parent, op, _, seed = event()
    _, H, u, ud, v, vd, r, rd, _, rho, _ = op.bg
    ell = sp.Symbol("ell", positive=True)
    tables = load(FINITE + "matrices.json")
    G = parent.import_matrix(
        tables["full_generator"], {**op.sy, "ell": ell, "sqrt": sp.sqrt, "I": sp.I}
    ).subs(ell, 4)
    initial = {key: val for key, val in seed.items() if key not in (u, vd, r)}
    free_H = {key: val for key, val in initial.items() if key != H}
    x, y, z = sp.symbols("x y z", nonnegative=True)
    magnitude = {u**2: x, r**2: y, vd**2: z}
    g3 = [
        sp.factor(G[i, i - 10] + op.dt(G[i, i]) + (G[i, 10:] * G[10:, i])[0])
        for i in (16, 18)
    ]
    rotated_g3 = sp.factor(
        g3[0].subs(initial) + (3 * vd / u) * G[17, 16].subs(initial) - 3 * vd**2 / u**2
    )
    j_rad = sp.factor(rotated_g3.subs(magnitude))
    j_res = sp.factor(g3[1].subs(initial).subs(magnitude))
    at_ref = {x: 1, y: 1, z: 1}
    expected_rad = (-1320*y*x - 385*x**3 - 3080*x*x + 8400*x*z - 59879*x - 18480*z)/(6160*x)
    expected_res = (-19800*y - 9900*x + 63000*z - 491509)/46200
    guard = sp.expand((-3360 * op.constraint.subs(initial)).subs(magnitude))
    target_guard = 120*y*y + 360*x*y + 3360*y + 7*x**3 + 140*x*x + 1680*x + 1680*z - 7347
    z_match = sp.solve(j_res - j_res.subs(at_ref), z)[0]
    energy = sp.expand(guard.subs(z, z_match))
    difference = sp.cancel(x * (j_rad - j_rad.subs(at_ref))).subs(z, z_match)
    y_match = sp.factor(sp.solve(difference, y)[0])
    ref = load(JET)["details"]["observation_time_retarded_jets_order_0_to_3"]
    res_rate = op.dt(g3[1])
    signed_rates = {
        (rr, tangential): sp.simplify(res_rate.subs({**seed, r: rr, vd: tangential}))
        for rr in (-1, 1) for tangential in (-1, 1)
    }
    sign_residual = sp.simplify(signed_rates[(-1, 1)] - signed_rates[(1, 1)])
    X, Y = sp.symbols("X Y", nonnegative=True)
    bracket = 35*x*x + 195*x - 1416
    checks = {
        "matched_unit_injections_fix_radial_and_reservoir_rates_at_fixed_dust": (
            sp.simplify((-ud/rho).subs(free_H)) == 0
            and sp.simplify((-rd/rho).subs(free_H)) == -sp.Rational(5, 4)
        ),
        "both_second_diagonal_jets_match_only_at_same_expanding_H": (
            all(sp.simplify(G[i, i].subs(free_H) + 3*H) == 0 for i in (16, 18))
            and G[17, 16].subs(free_H) == 0
        ),
        "exact_moving_radial_and_reservoir_diagonal_third_jets": (
            sp.cancel(j_rad - expected_rad) == 0 and sp.cancel(j_res - expected_res) == 0
        ),
        "computed_diagonals_reproduce_the_verified_injection_event": (
            j_rad.subs(at_ref) == sp.sympify(ref[3][0][0])
            and j_res.subs(at_ref) == sp.sympify(ref[3][1][1])
        ),
        "full_constraint_matches_positive_energy_polynomial_after_H_match": guard == target_guard.expand(),
        "reservoir_diagonal_match_fixes_tangential_speed_squared": (
            z_match == (11*x + 22*y + 37)/70 and sp.cancel(j_res.subs(z, z_match) - j_res.subs(at_ref)) == 0
        ),
        "constraint_excludes_x_at_least_three_for_any_nonnegative_y": (
            energy.subs({x: 3, y: 0}) == 822
            and all(k >= 0 for k in sp.Poly(energy.subs({x: X+3, y: Y}), X, Y).coeffs())
        ),
        "radial_match_forces_same_direction_of_x_and_y_deviation": (
            sp.cancel(y_match - 1 - (x-1)*bracket/(24*(5*x-22))) == 0
            and all(k >= 0 for k in sp.Poly((1416-35*x*x-195*x).diff(x)*(-1), x).coeffs())
            and bracket.subs(x, 3) < 0 and 5*3-22 < 0
        ),
        "energy_strictly_monotone_in_both_nonnegative_squares": (
            sp.Poly(energy.diff(x), x, y).TC() > 0 and sp.Poly(energy.diff(y), x, y).TC() > 0
            and all(k >= 0 for D in (energy.diff(x), energy.diff(y))
                    for k in sp.Poly(D, x, y).coeffs())
            and energy.subs(at_ref) == 0
        ),
        "opposite_reservoir_sign_fails_sustained_exact_diagonal_match": (
            sign_residual == sp.Rational(12958, 1925)
            and all(signed_rates[(r_sign, 1)] == signed_rates[(r_sign, -1)] for r_sign in (-1, 1))
        ),
    }
    return checks, {
        "matched_diagonal_jet_3_radial": str(j_rad),
        "matched_diagonal_jet_3_reservoir": str(j_res),
        "friedmann_guard_polynomial": str(guard),
        "same_event_matched_squares": [1, 1, 1],
        "negative_r_minus_registered_injection_time_diagonal_derivative": str(sign_residual),
        "cross_entries_used_in_matching": False,
        "different_portal_strength_preparation_in_fixed_control_class": "EXCLUDED",
    }


if __name__ == "__main__":
    record(calculate, SELF, PARENT, SOURCES)
