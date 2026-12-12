import json
import hashlib
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

root = Path.cwd()
base = root / "Analysis/UVIR/UVIR-003"
sys.path.insert(0, str(base))
import uvir003_source_observable_retarded_response as original
from uvir003_propagator_adiabaticity_transfer import canonical_generator, second_order_generator

pins = root / "Theory/Gates/UVIR-003/UVIR003_H4_CONTINUOUS_EXIT_V1_INPUTS_2026-12-06.json"
frozen = json.loads(pins.read_bytes())
for name, digest in frozen["inputs"].items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name
out = base / "outputs"
frw, rows = original.load_inputs(out / "uvir003_frw_background_summary.json",
                                 out / "uvir003_frw_background_trajectory.csv")
reference = json.loads((out / "h4_exit_state_v1_20261206/receipt.json").read_bytes())["cases"][0]
assert reference["case"] == "baseline"
start = reference["exit_index"]
left, right = [row["t"] for row in rows[start:start+2]]
assert (left, right) == (6.19, 6.2)
times = np.linspace(left, right, 9)
branch = frw["representative_branch"]
p = branch["parameters"]
initial = branch["initial_conditions"]
charge = initial["conserved_charge"]
mass_sq = branch["derived_parameters"]["M_cos_squared"]
initial_state = [initial[key] for key in ("a", "rho", "rho_dot", "H")]
params = original.background_parameters(frw, 1.0)
params["zeta_align"] = 1.0
symbolic = original.symbolic_propagators()
series = original.build_generator_series(symbolic, params, rows, 0.01)
momentum = series["comoving_momentum"]
a0, a1 = series["exact_generators"][start:start+2]
c0, c1 = original.build_projection_series(symbolic, params, rows[start:start+2], momentum)["readouts"]
identity = np.eye(6)
zero = np.zeros((3, 3))

def rhs(t, state):
    a, rho, velocity, hubble = state
    mu = charge / (a**3 * rho**2)
    slope = p["m_squared"] * rho + p["lambda4"] * rho**3 / 2
    slope += p["lambda6"] * rho**5 / (4 * p["Lambda"]**2)
    return np.array([a * hubble, velocity, -3 * hubble * velocity + rho * mu**2 - slope,
                     -(velocity**2 + rho**2 * mu**2) / (2 * mass_sq)])

def coefficients(state):
    a, rho, velocity, hubble = state
    mu = charge / (a**3 * rho**2)
    k, mixed, coord = original.evaluate_physical_matrices(
        symbolic, params, np.array([hubble, rho, velocity, mu, momentum / a]))
    return k, mixed, coord

def maps(state, k, mixed):
    a, _, _, hubble = state
    norm, minimum = original.observable_normalization(k, hubble)
    assert minimum > 0
    x_to_z = np.block([[np.eye(3), zero], [a**3 * mixed, a**3 * k]])
    z_to_u = np.linalg.solve(x_to_z.T, norm.T).T
    _, readout = original.normalized_source_and_readout(k, hubble)
    return z_to_u, readout, minimum

def integrate(rtol, atol, step):
    bg = solve_ivp(rhs, (0, right), initial_state, method="DOP853", rtol=rtol,
                   atol=atol, dense_output=True)
    assert bg.success

    def rate(t, flat):
        state = bg.sol(t)
        return (canonical_generator(*coefficients(state), state[0]) @ flat.reshape(6, 6)).ravel()

    def affine(t, flat):
        f = (t - left) / (right - left)
        return ((a0 + f * (a1 - a0)) @ flat.reshape(6, 6)).ravel()

    enter, _, _ = maps(bg.sol(left), *coefficients(bg.sol(left))[:2])
    z = solve_ivp(rate, (left, right), identity.ravel(), t_eval=times,
                  method="DOP853", rtol=rtol, atol=atol, max_step=step)
    u = solve_ivp(affine, (left, right), identity.ravel(), t_eval=times,
                  method="DOP853", rtol=rtol, atol=atol, max_step=step)
    assert z.success and u.success
    records = []
    for t, z_flat, affine_flat in zip(times, z.y.T, u.y.T, strict=True):
        state = bg.sol(t)
        transform, readout, minimum = maps(state, *coefficients(state)[:2])
        full = np.linalg.solve(enter.T, (transform @ z_flat.reshape(6, 6)).T).T
        f = (t - left) / (right - left)
        affine_full = affine_flat.reshape(6, 6)
        affine_readout = c0 + f * (c1 - c0)
        records.append((state, full, readout @ full, affine_full, affine_readout @ affine_full, minimum))
    np.testing.assert_allclose(records[0][1], identity, rtol=0, atol=1e-10)
    return records

def norm(matrix):
    return float(np.linalg.norm(matrix, ord=2))

coarse = integrate(1e-10, 1e-12, 0.005)
fine = integrate(1e-12, 1e-14, 0.0025)
records = []
for t, (state, full, read, affine_full, affine_read, minimum), previous in zip(times, fine, coarse, strict=True):
    records.append(dict(t=float(t), full_discrepancy=norm(full-affine_full),
                        readout_discrepancy=norm(read-affine_read), canonical_readout=norm(read),
                        affine_readout=norm(affine_read), readout_refinement=norm(read-previous[2]),
                        full_refinement=norm(full-previous[1]), minimum_kinetic=float(minimum)))
archived = np.array([[row[key] for key in ("a", "rho", "rho_dot", "H")] for row in rows[start:start+2]])
assert max(row["readout_refinement"] for row in records) < 1e-5
def same_time_generator(state, h):
    derivative = rhs(0, state)
    k, mixed, coord = coefficients(state)
    h0 = state[-1]
    transform, _ = original.observable_normalization(k, h0)
    sampled = []
    for shift in (-2, -1, 1, 2):
        probe = state + shift * h * derivative
        pk, pp, _ = coefficients(probe)
        pn, _ = original.observable_normalization(pk, probe[-1])
        sampled.append(np.stack([pk, pp], axis=0))
        # The normalization may have a different shape than K and P.
        if shift == -2:
            norms = []
        norms.append(pn)
    def diff(items):
        a, b, c, d = items
        return (a - 8*b + 8*c - d) / (12*h)
    kd, pd = diff(sampled)
    un = diff(norms)
    gx = second_order_generator(k, kd, mixed, pd, coord, h0)
    return np.linalg.solve(transform.T, (un + transform @ gx).T).T

g = same_time_generator(fine[0][0], 1e-4)
g_fine = same_time_generator(fine[0][0], 5e-5)
delta = fine[-1][1] - fine[-1][3]
left_vec, singular, right_vec = np.linalg.svd(delta)
print(json.dumps(dict(exit_generator_discrepancy=norm(g_fine-a0),
    derivative_refinement=norm(g_fine-g), largest_difference_entry=list(map(int,np.unravel_index(np.argmax(np.abs(g_fine-a0)), g.shape))),
    endpoint_difference_singular_values=singular.tolist(),
    endpoint_difference_left=left_vec[:,0].tolist(), endpoint_difference_right=right_vec[0,:].tolist(),
    endpoint_reference_full=norm(fine[-1][3]), endpoint_canonical_full=norm(fine[-1][1]),
    records=records, maximum_endpoint_background_difference=float(
    np.max(np.abs(np.stack([fine[0][0], fine[-1][0]]) - archived))),
    physics_pass=False, gate_effect="NONE", review_status="DEFERRED"), indent=2))
