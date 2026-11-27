"""Independent proper-volume clock-source and kinetic response audit."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[2]
BASE = "Analysis/MasterTests/outputs/"
MAIN = BASE + "r4c1_portal_probe_lift_v1_20261127/receipt.json"
KINETIC = BASE + "r4c1_b1_kinetic_drift_v1_attempt_01/summary.json"
SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()


def read(name):
    return json.loads((ROOT / name).read_bytes())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def check_pins(pins):
    state = {}
    for name, expected in pins.items():
        file = ROOT / name
        assert digest(file) == expected, name
        sidecar = Path(str(file) + ".sha256")
        state[file] = (expected, file.stat().st_mtime_ns)
        if sidecar.exists():
            assert sidecar.read_text().split()[0].lower() == expected, name
            state[sidecar] = (digest(sidecar), sidecar.stat().st_mtime_ns)
    return state


def calculate(primary, kinetic):
    C, number, volume = s.symbols("C n a3", positive=True)
    rho = s.symbols("rho", positive=True)
    omega = s.Matrix(s.symbols("u_rate r_rate psi_rate", real=True))
    forces = s.Matrix(s.symbols("f_u f_r f_psi", real=True))
    clock_delta = s.Symbol("d_tau", real=True)
    displacements = s.Matrix(s.symbols("delta_sigma delta_r delta_psi", real=True))
    probe_density = volume*forces.dot(displacements - omega*clock_delta/C)
    normalization = {number: volume*rho/C}
    current = s.cancel((s.diff(probe_density, clock_delta)/number).subs(normalization))
    rates = s.Matrix([[s.diff(current, f) for f in forces]])
    prepared = dict(zip(list(omega) + [rho, C], (0, s.Rational(1, 4), s.Rational(1, 5), s.Rational(1, 5), 1)))
    prepared_rates = rates.subs(prepared)
    fields = primary["details"]
    from_records = lambda key: s.Matrix(fields[key]).applyfunc(s.sympify)
    kick = from_records("reduced_acceleration_columns")
    force_map = s.eye(10)[:, 6].row_join(s.eye(10)[:, 8]).row_join(s.eye(10)[:, 9])
    mass = s.Matrix(kinetic["formulas"]["M"]).applyfunc(s.sympify)
    a = next(x for x in mass.free_symbols if x.name == "a")
    mass = mass.subs(a, 1)
    indices = fields["field_order"]

    # At the probe event there is no state jump. The lapse-recovered
    # matter energy-rate change balances the scalar energy injection.
    scalar_energy_rate = (omega.T*forces)[0]
    dust_energy_rate = (rho*current).expand()
    rate_lift = from_records("full_field_rate_columns")
    beta = s.Rational(2, 5)
    number_rate_from_lift = (rate_lift[indices.index("Em"), :]/prepared[rho]
                             + 3*beta*rate_lift[indices.index("Pi"), :])
    spatial_metric_sum = sum((rate_lift[indices.index(name), :] for name in
                              ("Mxx", "Myy", "Mzz")), s.zeros(1, 3))
    shift_rate = rate_lift[indices.index("Sx"), :]
    independent_flux_rate = -shift_rate - 4*s.I*rate_lift[indices.index("T"), :]
    checks = {
        "primary_receipt_scope_retained": primary["physics_pass"] is False and primary["gate_effect"] == "NONE",
        "relational_volume_source_clock_normalization": rates == -omega.T/rho,
        "independent_kinetic_block_delivers_the_three_readout_forces": mass*kick == force_map,
        "clock_source_cancels_scalar_injection_instantaneously": s.expand(scalar_energy_rate+dust_energy_rate) == 0,
        "actual_densitized_matter_source_matches_action_variation":
            number_rate_from_lift + spatial_metric_sum/2 == prepared_rates,
        "clock_current_rate_receipt_matches": from_records("clock_current_density_rate_columns") == prepared_rates,
        "flux_rate_reconstructed_from_original_shift_and_clock":
            independent_flux_rate == from_records("clock_current_flux_rate_columns") == s.zeros(1, 3),
        "omission_of_clock_force_rejected": prepared_rates[0, 1] != 0,
        "sourced_matching_is_not_source_free": prepared_rates[0, 0] != prepared_rates[0, 1],
        "independent_balance_needs_extra_channel":
            s.solve((prepared_rates*forces)[0].subs({forces[0]: 0, forces[1]: 1}), forces[2])
            == [s.Rational(-5, 4)],
    }
    return checks


def main():
    argp = argparse.ArgumentParser()
    output = argp.add_mutually_exclusive_group(required=True)
    output.add_argument("--out", type=Path)
    output.add_argument("--replay", type=Path)
    options = argp.parse_args()
    primary, kinetic = read(MAIN), read(KINETIC)
    assert all(row["passed"] for row in primary["checks"])
    assert kinetic["passed"] == kinetic["total"]
    pins = dict(primary["source_pins"])
    for name in (MAIN, KINETIC, SELF):
        pins[name] = digest(ROOT / name)
    initial = check_pins(pins)
    checks = calculate(primary, kinetic)
    checks["preservation"] = initial == check_pins(pins)
    receipt = {
        "kind": "R4C1_PORTAL_PROBE_LIFT_AUDIT_V1",
        "scope": "SOURCE_CLOCK_AND_INDEPENDENT_VOLUME_KINETIC_CONTROL",
        "source_pins": pins,
        "checks": [{"name": name, "passed": bool(valid)} for name, valid in checks.items()],
        "review_status": "DEFERRED",
        "physics_pass": False,
        "gate_effect": "NONE",
    }
    data = (json.dumps(receipt, sort_keys=True, indent=2) + "\n").encode()
    if options.out:
        options.out.mkdir(parents=True, exist_ok=False)
        path = options.out / "receipt.json"
        path.write_bytes(data)
        Path(str(path) + ".sha256").write_text(digest(path) + "\n")
    else:
        assert (options.replay / "receipt.json").read_bytes() == data
    failed = [name for name, valid in checks.items() if not valid]
    print(json.dumps({"checks": len(checks), "failed": failed, "pins": len(pins), "replay": bool(options.replay)}))
    assert not failed, failed


if __name__ == "__main__":
    main()
