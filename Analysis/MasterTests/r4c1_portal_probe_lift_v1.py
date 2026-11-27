"""Exact force columns and original matter-current identity on old B1."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[2]
BASE = "Analysis/MasterTests/outputs/"
GATE = "Theory/Gates/RES-001/"
FINITE = BASE + "r4c1_g3n5_dust_finite_k_attempt_01/"
MATCH = BASE + "a16_matched_current_v1_20261116/receipt.json"
CONTROL = BASE + "rtau_constrained_fast_test_lift_audit_v2_20261127/receipt.json"
SPEC = GATE + "RES001_R4C1_PORTAL_PROBE_LIFT_V1_SPEC_2026-11-27.md"
CONTRACT = GATE + "RES001_R4C1_PORTAL_RESPONSE_V1_CONTRACT_2026-11-27.md"
SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
GUARDS = ("GEMINI.md", "Theory/Core/ITSM_CORE_IDENTITY_BRIEFING.md")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads((ROOT / path).read_bytes())


def snapshot(pins):
    before = {}
    for name, expected in sorted(pins.items()):
        path = ROOT / name
        assert digest(path) == expected, name
        sidecar = Path(str(path) + ".sha256")
        before[path] = (expected, path.stat().st_mtime_ns)
        if sidecar.exists():
            assert sidecar.read_text().split()[0].lower() == expected, name
            before[sidecar] = (digest(sidecar), sidecar.stat().st_mtime_ns)
    return before


def frozen_inputs():
    finite = load(FINITE + "summary.json")
    assert finite["passed"] == finite["total"] and finite["physics_pass"] is False
    matched = load(MATCH)
    assert all(matched["checks"].values()) and matched["physics_pass"] is False
    pins = dict(finite["source_sha256"])
    declared = {FINITE + name: value for name, value in finite["artifacts"].items()}
    declared.update(matched["inputs"])
    identity = load(CONTROL)["source_pins"]
    declared.update({name: identity[name] for name in GUARDS})
    for name in (FINITE + "summary.json", SPEC, CONTRACT, MATCH, CONTROL, SELF):
        declared[name] = digest(ROOT / name)
    for name, expected in declared.items():
        assert name not in pins or pins[name] == expected, name
        pins[name] = expected
    return pins


def clean(matrix):
    return matrix.applyfunc(s.simplify)


def calculate():
    # Import only after the caller has checked the original engine's pins.
    import test_01_r4c1_g3n5_nonzero_characteristic_v1 as parent

    old = parent.old
    checks = old.common.Checks()

    def zero(name, matrix):
        bad = [str(entry) for entry in clean(matrix) if entry != 0]
        checks.add(name, not bad, bad)

    op = old.Operator(checks)
    ell = s.Symbol("ell", positive=True)
    mode = (4, 0, 0)
    wave = dict(zip(op.k, mode))
    chart = op.chart(checks, mode)
    ind = old.IDX
    a, H, u, ud, v, vd, r, rd, pd, rho, C = op.bg
    beta = old.PARAMS["beta"]
    radius = s.sqrt(u**2 + v**2)
    radial_rate = (u*ud + v*vd)/radius
    background_rates = s.Matrix([[radial_rate, rd, pd]])
    sources = s.zeros(22, 3)
    sources[ind["du"], 0] = u/radius
    sources[ind["dv"], 0] = v/radius
    sources[ind["dr"], 1] = sources[ind["Pi"], 2] = 1
    sources[ind["T"], :] = -background_rates/C

    zero("relational_sources_annihilate_time_and_spatial_gauge", op.G0.conjugate().T*sources)
    zero("relational_sources_annihilate_gauge_derivative", op.G1.conjugate().T*sources)
    bare = sources.copy()
    bare[ind["T"], :] = s.zeros(1, 3)
    zero("missing_clock_source_has_expected_gauge_defect",
         op.G0.conjugate().T*bare+s.eye(4)[:, 0]*background_rates)

    archived = load(FINITE + "matrices.json")
    sy = {**op.sy, "ell": ell, "I": s.I, "sqrt": s.sqrt}
    Q, L, obs = (
        parent.import_matrix(archived[key], sy).subs(ell, mode[0])
        for key in ("full_field_reconstruction", "full_generator", "actual_dust_observable")
    )
    F = s.Matrix(chart["F"]).applyfunc(s.nsimplify)
    A, B, D = (mat.subs(wave) for mat in (op.EA, op.EB, op.ED))
    proper_number = a**3*rho/C
    zero("background_dust_current_conserved", s.Matrix([op.dt(proper_number)]))
    trace = sum((Q[ind[x], :] for x in ("Mxx", "Myy", "Mzz")), s.zeros(1, 20))
    N = s.I*(mode[0]/a)*obs[0, :] + trace/2 - beta*Q[ind["Pi"], :]
    flux = -s.I*mode[0]*Q[ind["T"], :]/(a**2*C) - Q[ind["Sx"], :]/a
    N_direct = C**4*Q[ind["Em"], :]/rho + trace/2 + 3*beta*Q[ind["Pi"], :]
    zero("conserved_number_reconstructed_from_original_dust_multiplier", N - N_direct)

    initial = dict(op.initial_sub)
    initial[H] = s.sqrt(s.Rational(3469, 4620))
    ev = lambda mat: clean(mat.subs(initial))
    zero("old_B1_friedmann_constraint", s.Matrix([op.constraint.subs(initial)]))
    K = ev(chart["K"])
    Qe, Le, Ee0, Ee1, Ee2, P = map(ev, (Q, L, A, B, D, sources))
    force = clean(F.conjugate().T*P)
    acceleration = clean(K.inv()*force)
    drive = s.zeros(10, 3).col_join(acceleration)
    zero("kinetic_block_source_delivery", K*acceleration - force)
    vdt = clean(ev(op.dtm(Q)) + Qe*Le)
    homogeneous = clean(Ee0*Qe + Ee1*vdt + Ee2*F*Le[10:, :])
    zero("all_22_unforced_rows_reproduced_at_same_event", homogeneous)
    vjump = Qe*drive
    extra_euler = Ee1*vjump + Ee2*F*acceleration
    normal = ind["nu"]
    multiplier = ind["LambdaU"]
    normal_correction = clean(-(extra_euler+P)[normal, :]/Ee0[normal, multiplier])
    sourced = clean(extra_euler + Ee0[:, multiplier]*normal_correction + P)
    zero("all_22_original_sourced_rows", sourced)
    zero("normal_multiplier_derivatives_are_unused", Ee1[:, multiplier].col_join(Ee2[:, multiplier]))
    zero("cutting_clock_term_rejected_in_original_rows",
         extra_euler + Ee0[:, multiplier]*normal_correction + ev(bare)
         - s.eye(22)[:, ind["T"]]*ev(background_rates/C))
    zero("instantaneous_gauge_conditions_unchanged", vjump[[ind["T"], ind["nu"]], :])

    Ndot = clean(ev(op.dtm(N)) + ev(N)*Le)
    zero("unforced_continuity_with_complete_map_drift", Ndot+s.I*mode[0]*ev(flux))
    number_injection = clean(ev(N)*drive)
    flux_injection = clean(ev(flux)*drive)
    expected = ev(-background_rates/rho)
    zero("sourced_continuity_matches_dust_clock_variation", number_injection-expected)
    zero("both_pure_probe_flux_rate_increments_zero_at_initial_event", flux_injection[:, :2])
    zero("initial_pure_readout_number_rates", number_injection[:, :2]-s.Matrix([[0, -s.Rational(5, 4)]]))

    comp = s.simplify(-expected[0, 1]/expected[0, 2])
    balanced = s.Matrix([0, 1, comp])
    zero("force_compensator_restores_source_free_continuity", number_injection*balanced)
    zero("balanced_source_still_requires_additional_force", s.Matrix([comp+s.Rational(5, 4)]))
    checks.add("pure_reservoir_is_not_source_free", number_injection[0, 1] != 0)
    checks.add("radial_channel_needs_clock_term_away_from_turning_point", radial_rate != 0)

    zero_branch = {**initial, r: s.Integer(0), rd: s.Integer(0)}
    energy = -op.constraint.subs(H, 0).subs(zero_branch)
    zero_branch[H] = s.sqrt(10*energy/33)
    zero("reflected_background_friedmann_constraint",
         s.Matrix([op.constraint.subs(zero_branch)]))
    odd = ind["dr"]
    even = [index for index in range(22) if index != odd]
    zero("reflected_branch_raw_euler_cross_blocks_vanish", s.Matrix([
        term.subs(zero_branch) for matrix in (A, B, D)
        for block in (matrix[odd, even], matrix[even, odd]) for term in block
    ]))

    encode = lambda mat: [[str(entry) for entry in row] for row in mat.tolist()]
    return checks.rows, {
        "source_order": ["radial", "reservoir", "force_control_only"],
        "field_order": list(old.FIELDS),
        "reduced_coordinate_order": chart["names"],
        "mode": list(mode),
        "proper_volume_source_covectors": encode(P),
        "reduced_acceleration_columns": encode(acceleration),
        "full_field_rate_columns": encode(vjump),
        "algebraic_normal_multiplier_columns": encode(normal_correction),
        "clock_current_density_rate_columns": encode(number_injection),
        "clock_current_flux_rate_columns": encode(flux_injection),
        "reservoir_force_compensator": str(comp),
        "current_preserving_alternative_flux_rate": str((flux_injection*balanced)[0]),
        "physical_susceptibility": "OPEN",
        "pure_source_free_pair": "REJECTED_IN_REGISTERED_RELATIONAL_SOURCE_FAMILY",
    }


def main():
    parser = argparse.ArgumentParser()
    output = parser.add_mutually_exclusive_group(required=True)
    output.add_argument("--out", type=Path)
    output.add_argument("--replay", type=Path)
    args = parser.parse_args()
    pins = frozen_inputs()
    before = snapshot(pins)
    checks, details = calculate()
    checks.append({"name": "inputs_and_mtimes_preserved", "passed": snapshot(pins) == before})
    result = {
        "kind": "R4C1_PORTAL_PROBE_LIFT_V1",
        "source_pins": pins,
        "checks": checks,
        "details": details,
        "scope": "OLD_B1_INITIAL_NONZERO_MODE_RELATIONAL_LINEAR_SOURCES",
        "review_status": "DEFERRED",
        "Rule9_cleared": False,
        "physics_pass": False,
        "gate_effect": "NONE",
    }
    body = (json.dumps(result, sort_keys=True, indent=2) + "\n").encode()
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        path = args.out / "receipt.json"
        path.write_bytes(body)
        Path(str(path) + ".sha256").write_text(digest(path) + "\n")
    else:
        assert (args.replay / "receipt.json").read_bytes() == body, "Replay differs"
    failed = [row for row in checks if not row["passed"]]
    print(json.dumps({
        "checks": len(checks),
        "failed": failed,
        "pins": len(pins),
        "density_rate": details["clock_current_density_rate_columns"],
        "flux_rate": details["clock_current_flux_rate_columns"],
        "replay": bool(args.replay),
    }))
    assert not failed, failed


if __name__ == "__main__":
    main()
