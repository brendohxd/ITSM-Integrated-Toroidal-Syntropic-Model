"""Localize the H4 normalized generator discrepancy on the archived background."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import solve_sylvester

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--out", type=Path, required=True)
args = parser.parse_args()
root = Path(__file__).resolve().parents[4]
base = root / "Analysis/UVIR/UVIR-003"
sys.path.insert(0, str(base))
import uvir003_source_observable_retarded_response as old
from uvir003_propagator_adiabaticity_transfer import second_order_generator

pins = json.loads(Path(__file__).with_name("inputs.json").read_bytes())
for name, digest in pins.items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name
out = base / "outputs"
frw, archive = old.load_inputs(out / "uvir003_frw_background_summary.json", out / "uvir003_frw_background_trajectory.csv")
rows = archive[618:622]
times = np.array([row["t"] for row in rows])
assert list(times[1:3]) == [6.19, 6.20]
params = old.background_parameters(frw, 1.0)
params["zeta_align"] = 1.0
symbolic = old.symbolic_propagators()
branch = frw["representative_branch"]
p = branch["parameters"]
comoving_q = 0.01 * archive[0]["a"] * archive[0]["H"]

def state(row):
    return np.array([row["H"], row["rho"], row["rho_dot"], row["mu"], comoving_q / row["a"]])

def rate(s):
    h, rho, v, mu, q = s
    slope = p["m_squared"] * rho + p["lambda4"] * rho**3 / 2 + p["lambda6"] * rho**5 / (4*p["Lambda"]**2)
    return np.array([-(v*v + rho*rho*mu*mu)/(2*params["M_cos_sq"]), v,
                     -3*h*v + rho*mu*mu - slope, -(3*h+2*v/rho)*mu, -h*q])

def matrices(s):
    return old.evaluate_physical_matrices(symbolic, params, s)

def normalize(s, k):
    return old.observable_normalization(k, s[0])[0]

def right_divide(a, b):
    return np.linalg.solve(b.T, a.T).T

def norm(a):
    return float(np.linalg.norm(a, ord=2))

states = [state(row) for row in rows]
mat = [matrices(s) for s in states]
normalizations = [normalize(s, m[0]) for s, m in zip(states, mat, strict=True)]
sample_k, sample_p, sample_n = [np.gradient(np.stack(values), times, axis=0, edge_order=2)
                                for values in ([m[0] for m in mat], [m[1] for m in mat], normalizations)]

def directional(s, step):
    samples = np.array([matrices(s + j*step*rate(s))[:2] for j in (-2,-1,1,2)])
    a,b,c,d = samples
    return (a-8*b+8*c-d)/(12*step)

def components(k, n, kd, pd, nd):
    z = np.zeros_like(k)
    dk = np.block([[z,z],[z,-np.linalg.solve(k,kd)]])
    dp = np.block([[z,z],[-np.linalg.solve(k,pd),z]])
    return [right_divide(n@dk,n), right_divide(n@dp,n), right_divide(nd,n)]

records = []
for i in (1,2):
    s = states[i]
    k, mixed, c = mat[i]
    h = s[0]
    n = normalizations[i]
    kd, pd = directional(s, 5e-5)
    kd2, pd2 = directional(s, 1e-4)
    root_k = n[:3,:3]
    dr = solve_sylvester(root_k, root_k, kd)
    zero = np.zeros_like(k)
    nd = np.block([[dr,zero],[zero,dr/h - root_k*rate(s)[0]/h**2]])
    archived_direct = right_divide(sample_n[i] + n@second_order_generator(k,sample_k[i],mixed,sample_p[i],c,h),n)
    local_direct = right_divide(nd + n@second_order_generator(k,kd,mixed,pd,c,h),n)
    k_term,p_term,n_term = components(k,n,kd-sample_k[i],pd-sample_p[i],nd-sample_n[i])
    delta = local_direct-archived_direct
    np.testing.assert_allclose(k_term+p_term+n_term,delta,atol=1e-8,rtol=1e-10)
    np.testing.assert_allclose(root_k@dr+dr@root_k,kd,atol=1e-10)
    def summary(m):
        return {"norm":norm(m),"xi_position_to_velocity":float(m[3,0])}
    records.append({"t":float(times[i]),"delta":summary(delta),
                    "kinetic":summary(k_term),"mixed":summary(p_term),"normalization":summary(n_term),
                    "archived_entry":float(archived_direct[3,0]),"local_entry":float(local_direct[3,0]),
                    "mixed_stencil_change":norm(pd-pd2),"kinetic_stencil_change":norm(kd-kd2),
                    "archived_mixed_xi_diagonal_samples":[float(v[1][0,0]) for v in mat],
                    "archived_mixed_xi_diagonal_rate":float(sample_p[i,0,0]),
                    "local_mixed_xi_diagonal_rate":float(pd[0,0])})
with args.out.open("x", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps({"samples":records,"physics_pass":False,"gate_effect":"NONE","review_status":"DEFERRED"},indent=2)+"\n")
