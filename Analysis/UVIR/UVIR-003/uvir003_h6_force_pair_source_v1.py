"""Project the existing analytic cubic kernel with external force legs."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

import uvir003_mode_projected_cubic_pair_source as original


BASE = Path(__file__).resolve().parent
PINS = {
    "uvir003_mode_projected_cubic_pair_source.py": "5438b438357ef293addefe16dd1d838d62f9498931d838bf58b0b55985137ef1",
    "outputs/uvir003_cubic_momentum_kernel_summary.json": "5ab0ca3aeb390c8b51bb0be8c5126c49a9c8bb53db5b7edcb6aa8e47e92d2386",
    "outputs/uvir003_controlled_exchange_domain_summary.json": "675d05941f87446c9d374b58ef922bc97412c80445ce12db9564fe9c22d91994",
    "outputs/uvir003_frw_background_summary.json": "155a6362db73e98e3a96add65bdf8175eee2f92c366f6d79add317c46a57c1b0",
    "outputs/uvir003_frw_background_trajectory.csv": "c2751cd32ca4be4924e74a5fbadffa8bf6d476856be660fa78dbd5af9f516232",
}


def covector(evaluator, background, q, left, right, sign, k_q):
    x, omega_x = original.signed_mode_leg(left, 1)
    y, omega_y = original.signed_mode_leg(right, sign)
    source = np.zeros(4, dtype=complex)
    for component, internal in enumerate(np.eye(4)):
        values = dict(background, q_1=q, q_2=q, q_3=q)
        original.set_leg(values, 1, x, omega_x)
        original.set_leg(values, 2, y, omega_y)
        original.set_leg(values, 3, internal, -(omega_x + omega_y))
        source[component] = evaluator.evaluate(values)
        original.set_leg(values, 1, y, omega_y)
        original.set_leg(values, 2, x, omega_x)
        swapped = evaluator.evaluate(values)
        np.testing.assert_allclose(swapped, source[component], rtol=1e-10, atol=1e-12)
    source[3] /= np.sqrt(k_q)
    return source


def source_set(evaluator, params, row, q, modes, k_q):
    # gamma/K_Q and M_star_sq fixed, so both representations have omega=q^2.
    omega = q**2
    force = {"vector": np.eye(4)[3] / np.sqrt(2 * omega * k_q), "omega": omega}
    np.testing.assert_allclose(2 * omega * k_q * force["vector"][3]**2, 1.0)
    background = original.background_values(params, row, k_q, k_q, 1.0)
    couplings = {}
    for sign in (1, -1):
        forces = covector(evaluator, background, q, force, force, sign, k_q)
        assert abs(forces[3]) == 0.0
        couplings[(sign, "two_force")] = forces
        for mode in modes:
            mixed = covector(evaluator, background, q, force, mode, sign, k_q)
            assert np.linalg.norm(mixed[:3]) == 0.0
            couplings[(sign, mode["label"])] = mixed
    return couplings


def calculate():
    for path, expected in PINS.items():
        assert hashlib.sha256((BASE / path).read_bytes()).hexdigest() == expected, path
    data = BASE / "outputs"
    cubic = original.load_json(data / "uvir003_cubic_momentum_kernel_summary.json")
    domain = original.load_json(data / "uvir003_controlled_exchange_domain_summary.json")
    assert cubic["subgate_status"] == "PASS_FACTORIZED_FINITE_Q_PHYSICAL_CUBIC_KERNEL"
    assert domain["subgate_status"] == "PASS_CONTROLLED_REAL_POLE_ADIABATIC_EXCHANGE_DOMAIN"
    ratios = (47.5, 50.0, 75.0, 100.0)
    assert set(ratios).issubset(domain["sampled_domain"]["admitted_initial_q_over_H_values"])
    frw, rows = original.load_inputs(
        data / "uvir003_frw_background_summary.json",
        data / "uvir003_frw_background_trajectory.csv",
    )
    params = original.background_parameters(frw, 1.0)
    params["zeta_align"] = 1.0
    row = rows[0]
    symbolic = original.symbolic_propagators()
    evaluator = original.CubicEvaluator(cubic)
    cases = []
    for ratio in ratios:
        q = ratio * row["H"]
        state = np.asarray([row["H"], row["rho"], row["rho_dot"], row["mu"], q])
        matrices = original.evaluate_physical_matrices(symbolic, params, state)
        modes = original.normalized_modes(*matrices, row["H"])
        for mode in modes:
            assert mode["kernel_residual"] < 1e-10
            mode["vector"] = np.append(mode["vector"], 0.0)
        sources = source_set(evaluator, params, row, q, modes, 1.0)
        repr_changed = source_set(evaluator, params, row, q, modes, 4.0)
        for key, value in sources.items():
            np.testing.assert_allclose(repr_changed[key], value, rtol=1e-10, atol=1e-12)
        magnitudes = {f"{label}_{sign:+}": float(np.linalg.norm(value))
                      for (sign, label), value in sources.items()}
        assert any(value > 0 for key, value in magnitudes.items() if "two_force" in key)
        assert any(value > 0 for key, value in magnitudes.items() if "physical_pair" in key)
        cases.append({"initial_q_over_H": ratio, "pair_source_magnitudes": magnitudes})
    return {
        "cases": cases,
        "input_sha256": PINS,
        "scope": "DIAGNOSTIC_ANALYTIC_CUBIC_EXTERNAL_FORCE_PAIR_SOURCE",
        "physical_exchange_and_matching": "OPEN",
        "review_status": "DEFERRED",
        "physics_pass": False,
        "gate_effect": "NONE",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--out", type=Path)
    action.add_argument("--replay", type=Path)
    args = parser.parse_args()
    result = calculate()
    payload = (json.dumps(result, sort_keys=True, indent=2) + "\n").encode()
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=False)
        with args.out.open("xb") as stream:
            stream.write(payload)
        args.out.with_suffix(".json.sha256").write_bytes(hashlib.sha256(payload).hexdigest().encode() + b"\n")
    else:
        assert args.replay.read_bytes() == payload
    for case in result["cases"]:
        print(case)
