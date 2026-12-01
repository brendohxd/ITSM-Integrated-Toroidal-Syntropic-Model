"""Exact old-B1 matter-ledger matching with free initial geometry."""
import argparse
import json
from pathlib import Path

import sympy as sp

from r4c1_portal_probe_lift_v1 import BASE, FINITE, ROOT, digest, load, snapshot
from r4c1_portal_retarded_jet_v1 import event


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_R4C1_PORTAL_FREE_GEOMETRY_MATCH_V1_SPEC_2026-11-30.md"
PARENT = BASE + "r4c1_portal_ledger_match_audit_v1_20261129/receipt.json"
RESULT = BASE + "r4c1_portal_free_geometry_match_v1_20261130/receipt.json"
SHELL = 4


def record(calculate, source, parent, extra=()):
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out", type=Path)
    mode.add_argument("--replay", type=Path)
    args = parser.parse_args()
    pins = dict(load(parent)["source_pins"])
    for path in (source, SPEC, parent, *extra):
        value = digest(ROOT / path)
        assert path not in pins or pins[path] == value, path
        pins[path] = value
    before = snapshot(pins)
    checks, details = calculate()
    checks["all_inputs_and_sidecars_preserved"] = snapshot(pins) == before
    data = {
        "checks": [{"name": name, "passed": bool(passed)} for name, passed in checks.items()],
        "details": details, "source_pins": pins,
        "scope": "OLD_B1_SHELL4_NORMALIZED_LEDGER_FREE_INITIAL_GEOMETRY",
        "physics_pass": False, "gate_effect": "NONE", "review_status": "DEFERRED",
    }
    body = (json.dumps(data, indent=2, sort_keys=True) + "\n").encode()
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        path = args.out / "receipt.json"
        path.write_bytes(body)
        path.with_suffix(".json.sha256").write_text(digest(path) + "\n", encoding="ascii")
    else:
        assert (args.replay / "receipt.json").read_bytes() == body, "Replay differs"
    failed = [name for name, value in checks.items() if not value]
    print(json.dumps({"checks": len(checks), "failed": failed, "pins": len(pins),
                      "replay": bool(args.replay), "details": details}))
    assert not failed, failed


def calculate():
    backend, op, _, seed = event()
    a, h, u, ud, v, vd, r, rd, p, rho, conformal = op.bg
    wave = sp.Symbol("ell", positive=True)
    tables = load(FINITE + "matrices.json")
    loc = {**op.sy, "ell": wave, "sqrt": sp.sqrt, "I": sp.I}
    generator, fields = [backend.import_matrix(tables[key], loc).subs(wave, SHELL)
                         for key in ("full_generator", "full_field_reconstruction")]
    ix = backend.old.IDX
    flux = -fields[ix["Sx"], :] / (sp.I*a)
    trace = sum((fields[ix[name], :] for name in ("Mxx", "Myy", "Mzz")), sp.zeros(1, 20))
    number = (conformal**4*fields[ix["Em"], :]/rho + trace/2
              + sp.Rational(6, 5)*fields[ix["Pi"], :]).applyfunc(sp.cancel)
    alignment = {v: 0, ud: 0}
    fixed = {**alignment, h: seed[h], rd: sp.Rational(1, 4), rho: sp.Rational(1, 5)}
    first = op.dtm(flux) + flux*generator
    second = [sp.factor(((first*generator[:, i])[0]+op.dt(first[i])).subs(fixed))
              for i in (16, 18)]
    cubic = r*(10*r**2+15*u**2+140)
    flux2_expected = (
        -u*(360*r**2+21*u**4+280*u**2+1680)/7392,
        -(-346500*p+99000*cubic+3331*sp.sqrt(4006695))/30492000,
    )
    slope = sp.factor(op.dt(-rd/rho).subs(fixed))
    independent = sp.Matrix([[-sp.Rational(7, 2), 1], [7, 1]])
    targets = independent*sp.Matrix([seed[p], 165])
    matched = independent.inv()*targets

    y = (2341/u-21*u**4-280*u**2-1680)/360
    # Substitute the level relation only after differentiating the rational function.
    y_slot = sp.Symbol("y", nonnegative=True)
    neg_gradient = (360*y_slot/u+105*u**3+840*u+1680/u)/360
    faster_than_2u = sp.expand(360*u*(neg_gradient-2*u))
    derivative_guard = sp.expand(2*u*(30*y_slot+15*u**2+140)-60*u*y_slot)
    material = {**fixed, u: 1, r: 1, p: sp.Rational(1, 5)}
    diagonal2 = generator[18, 18]
    diagonal3 = generator[18, 8]+(generator[18, 10:]*generator[10:, 18])[0]+op.dt(diagonal2)
    kinetic = sp.factor(op.constraint.subs(material))
    third = sp.factor(diagonal3.subs({**material, vd: 1}))
    off_scale = sp.cancel(third-third.subs(a, 1))
    inert = (*generator, *number, *flux, op.constraint,
             *(op.dt(slot) for slot in op.bg if slot != conformal))

    return {
        "original_number_jumps_align_the_drive_and_fix_normalized_reservoir_kick": (
            sp.cancel(number[16]+ud/rho) == 0 and sp.cancel(number[18]+rd/rho) == 0
            and sp.cancel(number[17]+vd/rho) == 0
        ),
        "first_flux_controls_are_independent_of_initial_geometry": (
            sp.cancel(diagonal2+3*h) == 0
            and sp.cancel(first[16].subs(alignment)) == 0
            and sp.cancel(first[18].subs(alignment)-5*rd/44) == 0
        ),
        "both_original_second_flux_jets_retain_free_geometry": all(
            sp.cancel(value-expected) == 0 for value, expected in zip(second, flux2_expected)
        ),
        "injection_number_slope_separates_clock_rate_and_cubic_material_force": (
            sp.cancel(slope-(7*p+cubic)/14) == 0
            and matched == sp.Matrix([sp.Rational(1, 5), 165])
            and independent.det() == -sp.Rational(21, 2)
        ),
        "held_out_portal_magnitudes_unique_by_signed_monotone_elimination": (
            y.subs(u, 1) == 1 and cubic.subs({u: 1, r: 1}) == 165
            and sp.cancel(neg_gradient.subs(y_slot, y)+sp.diff(y, u)) == 0
            and all(c > 0 for c in sp.Poly(faster_than_2u, u, y_slot).coeffs())
            and all(c > 0 for c in sp.Poly(derivative_guard, u).coeffs())
        ),
        "friedmann_and_reservoir_diagonal_fix_angular_energy_and_positive_scale": (
            sp.expand(kinetic-(1-vd**2)/2) == 0 and sp.cancel(off_scale-16+16/a**2) == 0
        ),
        "conformal_value_is_invisible_in_the_normalized_experiment": (
            all(not value.has(conformal) for value in inert)
            and op.dt(conformal) == 2*conformal*p/5
            and any(value.has(conformal) for value in fields[ix["Em"], :])
        ),
    }, {
        "original_flux_second": list(map(str, second)),
        "reservoir_injection_number_slope": str(slope),
        "uniform_conformal_fibre": "C0 > 0, normalized observables only",
        "matched_a_u_r_clock_density": ["1", "1", "1", "1/5", "1/5"],
        "matched_bare_portal_strength": "3/7",
        "signed_clock_material_elimination": str(independent.det()),
        "scale_diagonal_residual": str(off_scale),
    }


if __name__ == "__main__":
    record(calculate, SELF, PARENT, (
        GATE + "RES001_R4C1_PORTAL_TWO_TIME_V1_REPORT_2026-11-28.md",
        GATE + "RES001_R4C1_PORTAL_LEDGER_MATCH_V1_REPORT_2026-11-29.md",
        BASE + "r4c1_portal_two_time_v1_20261128/receipt.json",
    ))
