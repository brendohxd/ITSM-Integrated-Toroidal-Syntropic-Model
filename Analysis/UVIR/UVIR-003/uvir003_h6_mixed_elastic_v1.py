"""Evaluate the registered analytic mixed elastic four-leg configuration."""

import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np

import uvir003_local_four_leg_kernel as original


BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[2]
PINS = ROOT / "Theory/Gates/UVIR-003/UVIR003_H6_MIXED_ELASTIC_V1_INPUTS_2026-12-06.json"
RATIO = 50.0


def state_at(row, magnitude):
    return np.array([row["H"], row["rho"], row["rho_dot"], row["mu"], magnitude])


def channels(legs, matrices, momenta, hubble):
    poles = original.quadratic_poles(*matrices)
    for left, right, name in original.PARTITIONS:
        frequency = -sum(legs[index][1] for index in left)
        other_frequency = -sum(legs[index][1] for index in right)
        momentum = np.linalg.norm(momenta[list(left)].sum(axis=0))
        assert abs(frequency + other_frequency) < 1e-10
        kernel = original.inverse_kernel(frequency, *matrices)
        yield name, left, right, {
            "q_over_H": float(momentum / hubble),
            "internal_frequency_over_H": float(frequency / hubble),
            "opposite_frequency_closure_over_H": float(abs(frequency + other_frequency) / hubble),
            "normalized_pole_separation": float(np.min(abs(poles - frequency)) / max(abs(frequency), hubble)),
        }, kernel


def assemble(cubic, quartic, background, legs, matrices, momenta, q, internal_q):
    contact = complex(quartic.contact(original.tetrahedral_contact_values(background, q, legs)))
    constraint_inverse = original.constraint_inverse(background, internal_q)
    contributions = []
    for name, left, right, metadata, kernel in channels(legs, matrices, momenta, background["H"]):
        a, b = (legs[index] for index in left)
        c, d = (legs[index] for index in right)
        j_left, _ = original.physical_pair_source(cubic, background, q, internal_q, a, b)
        j_right, _ = original.physical_pair_source(cubic, background, q, internal_q, c, d)
        j_swapped, _ = original.physical_pair_source(cubic, background, q, internal_q, b, a)
        np.testing.assert_allclose(j_swapped, j_left, atol=1e-11, rtol=1e-10)
        inverse = np.linalg.inv(kernel)
        inverse_error = np.linalg.norm(kernel @ inverse - np.eye(4)) / np.linalg.norm(np.eye(4))
        assert inverse_error < 1e-10
        exchange = -complex(j_right.T @ inverse @ j_left)
        b_left = quartic.constraint_source(background, q, internal_q, a, b)
        b_right = quartic.constraint_source(background, q, internal_q, c, d)
        schur = -complex(b_right.T @ constraint_inverse @ b_left)
        contributions.append({
            "channel": name, **metadata, "inverse_closure": float(inverse_error),
            "exchange": original.complex_scalar(exchange), "schur": original.complex_scalar(schur),
        })
    exchange = sum(complex(row["exchange"]["real"], row["exchange"]["imag"]) for row in contributions)
    schur = sum(complex(row["schur"]["real"], row["schur"]["imag"]) for row in contributions)
    total = contact + schur + exchange
    scale = abs(contact) + sum(row["exchange"]["abs"] + row["schur"]["abs"] for row in contributions)
    assert scale > 0 and abs(total.imag) / scale < 1e-10
    return {
        "channels": contributions, "direct_contact": original.complex_scalar(contact),
        "constraint_schur_sum": original.complex_scalar(schur),
        "reduced_contact": original.complex_scalar(contact + schur),
        "exchange_sum": original.complex_scalar(exchange), "total": original.complex_scalar(total),
        "cancellation_ratio": abs(total) / scale,
    }


def main_result():
    frozen = json.loads(PINS.read_bytes())
    for path, expected in frozen["source_sha256"].items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected, path
    outputs = BASE / "outputs"
    frw, rows = original.load_inputs(outputs / "uvir003_frw_background_summary.json",
                                     outputs / "uvir003_frw_background_trajectory.csv")
    symbolic = original.symbolic_propagators()
    params = original.background_parameters(frw, 1.0)
    params["zeta_align"] = 1.0
    row = rows[0]
    hubble = row["H"]
    q = RATIO * hubble
    momenta = q * np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)
    assert np.linalg.norm(momenta.sum(axis=0)) < 1e-12 * q
    internal_q = 2 * q / math.sqrt(3)
    first = original.evaluate_physical_matrices(symbolic, params, state_at(row, q))
    inside = original.evaluate_physical_matrices(symbolic, params, state_at(row, internal_q))
    modes = original.normalized_modes(*first, hubble)
    kinematic_residue = modes[1]["residue_normalization"]
    assert abs(kinematic_residue - 1) < 1e-10 and modes[1]["kernel_residual"] < 1e-10

    def mixed_inputs(k_q):
        matrices = original.add_force_block(inside, internal_q, k_q, k_q, 1.0)
        omega = q**2
        force = np.eye(4, dtype=complex)[3] / math.sqrt(2 * omega * k_q)
        assert abs(2 * k_q * omega * abs(force[3])**2 - 1) < 1e-12
        assert abs(k_q * omega**2 - k_q * q**4) < 1e-12 * k_q * omega**2
        plus, frequency = original.full_mode_leg(modes[1], 1)
        legs = [(force, omega), (plus, frequency), (force.conj(), -omega), (plus.conj(), -frequency)]
        assert abs(math.fsum(leg[1] for leg in legs)) < 1e-12
        background = original.background_values(params, row, k_q, k_q, 1.0)
        background["V_rhorhorhorho"] = original.fourth_potential_derivative(params, row["rho"])
        return background, legs, matrices

    background, legs, matrices = mixed_inputs(1.0)
    domain = original.audit_ratio(symbolic, params, rows, internal_q / hubble, 1.0, 1.0, 1.0, 0.1, 10.0)
    kinematics = [dict(channel=name, **data) for name, _, _, data, _ in channels(legs, matrices, momenta, hubble)]
    minimum_separation = min(record["normalized_pole_separation"] for record in kinematics)
    assert all(abs(record["q_over_H"] - internal_q / hubble) < 1e-12 for record in kinematics)
    results = {
        "scope": "REGISTERED_LOCAL_FROZEN_TIME_ANALYTIC_MIXED_ELASTIC_KERNEL",
        "source_sha256": frozen["source_sha256"],
        "manifest_sha256": hashlib.sha256(PINS.read_bytes()).hexdigest(),
        "external_q_over_H": RATIO,
        "external_frequencies_over_H": [leg[1] / hubble for leg in legs],
        "coupled_external_normalized_residue": kinematic_residue,
        "coupled_external_pole_residual": modes[1]["kernel_residual"],
        "kinematics": kinematics, "internal_domain": domain,
        "physics_pass": False, "gate_effect": "NONE", "review_status": "DEFERRED",
    }
    if not domain["admitted_controlled_exchange_trajectory"] or minimum_separation <= 1e-4:
        return {**results, "status": "HOLD_MIXED_CHANNEL_ADMISSION"}

    cubic = original.CubicEvaluator(original.load_json(outputs / "uvir003_cubic_momentum_kernel_summary.json"))
    quartic = original.QuarticEvaluator(original.load_json(outputs / "uvir003_reduced_quartic_momentum_kernel_summary.json"))

    def compare(first, second):
        keys = ("direct_contact", "constraint_schur_sum", "exchange_sum", "reduced_contact", "total")
        errors = {}
        for key in keys:
            a, b = (complex(item[key]["real"], item[key]["imag"]) for item in (first, second))
            errors[key] = original.relative_error(a, b)
        assert max(errors.values()) < 1e-9, errors
        return errors

    baseline = assemble(cubic, quartic, background, legs, matrices, momenta, q, internal_q)
    scaled_background, scaled_legs, scaled_matrices = mixed_inputs(4.0)
    rescaled = assemble(cubic, quartic, scaled_background, scaled_legs, scaled_matrices, momenta, q, internal_q)
    permutation = [1, 0, 3, 2]
    relabeled = assemble(cubic, quartic, background, [legs[i] for i in permutation], matrices, momenta[permutation], q, internal_q)
    old = original.assemble_case(cubic, quartic, symbolic, params, background, modes, RATIO, q, internal_q, 0, 1, 1.0, 1.0, 1.0)
    control_legs = [original.full_mode_leg(modes[index], sign) for index, sign in ((0, 1), (1, 1), (0, -1), (1, -1))]
    control = assemble(cubic, quartic, background, control_legs, matrices, momenta, q, internal_q)
    control_fields = {
        "direct_contact": "analytic_quartic_contact", "constraint_schur_sum": "constraint_schur_sum",
        "exchange_sum": "physical_exchange_sum", "reduced_contact": "reduced_quartic_contact",
        "total": "exchange_plus_reduced_contact",
    }
    return {
        **results,
        "status": "LOCAL_NONZERO" if baseline["cancellation_ratio"] > 1e-9 else "LOCAL_NUMERICAL_CANCELLATION",
        "assembly": baseline,
        "normalization_change_error": compare(baseline, rescaled),
        "species_relabeling_error": compare(baseline, relabeled),
        "coupled_only_original_control_error": compare(control, {key: old[value] for key, value in control_fields.items()}),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--out", type=Path)
    action.add_argument("--replay", type=Path)
    args = parser.parse_args()
    result = main_result()
    body = (json.dumps(result, indent=2, sort_keys=True) + "\n").encode()
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=False)
        with args.out.open("xb") as stream:
            stream.write(body)
        args.out.with_suffix(".json.sha256").write_bytes(hashlib.sha256(body).hexdigest().encode() + b"\n")
    else:
        assert args.replay.read_bytes() == body
    print(result["status"], result["kinematics"], result.get("assembly", {}).get("total"))
