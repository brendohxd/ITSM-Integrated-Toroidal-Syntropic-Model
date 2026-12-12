"""DESI DR1 covariance-weighted tree-order Ly-alpha shape control."""

import argparse
import hashlib
from importlib.metadata import version
import json
from pathlib import Path

from astropy.io import fits
import camb
import numpy as np
from scipy.integrate import quad
from scipy.linalg import cholesky, solve_triangular
from scipy.special import roots_legendre


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
INPUTS = json.loads((PACKAGE / "inputs.json").read_bytes())
H = INPUTS["cosmology"]["h"]
TRANSFER = INPUTS["transfer"]
FILTER = INPUTS["flux"]["k_filter_h_Mpc"] * H
UPPER = 6 * FILTER


def dataset(path):
    pins = {ROOT / name: sha for name, sha in INPUTS["scientific_source_pins"].items()}
    pins[path] = INPUTS["fits_sha256"]
    for target, expected in pins.items():
        assert hashlib.sha256(target.read_bytes()).hexdigest() == expected, target
    with fits.open(path) as hdus:
        table = hdus["P1D_BLIND"].data
        z = np.array(table["Z"], dtype=float)
        k = np.array(table["K"], dtype=float)
        mask = (z >= 2.6) & (z <= 3.6) & (k > 0.001) & (k < 0.028)
        cut = np.ix_(mask, mask)
        total = hdus["COVARIANCE"].data[cut].astype(float)
        stat = hdus["COVARIANCE_STAT"].data[cut].astype(float)
        syst = hdus["COVARIANCE_SYST"].data[cut].astype(float)
        sigma = np.array(table["E_PK"][mask], dtype=float)
    metrics = {"full_rows": len(z), "selected_rows": int(mask.sum()),
               "symmetry_absolute_error": float(np.max(abs(total-total.T))),
               "stat_plus_sys_absolute_error": float(np.max(abs(total-stat-syst))),
               "diagonal_relative_error": float(np.max(abs(np.sqrt(total.diagonal())/sigma-1)))}
    return z[mask], k[mask], (total+total.T)/2, metrics


def camb_background(redshifts):
    cosmo = INPUTS["cosmology"]
    params = camb.CAMBparams()
    params.set_cosmology(H0=100*H, ombh2=cosmo["ombh2"], omch2=cosmo["omch2"],
                         mnu=cosmo["mnu_eV"], num_massive_neutrinos=1, nnu=3.044)
    params.InitPower.set_params(As=cosmo["As"], ns=cosmo["ns"], pivot_scalar=0.05)
    params.WantCls = False
    params.set_matter_power(redshifts=sorted(set(redshifts) | {3.0}, reverse=True), kmax=UPPER*1.03)
    result = camb.get_results(params)
    power = result.get_matter_power_interpolator(nonlinear=False, hubble_units=False, k_hunit=False)
    return result, power


def transfer_squared(q, step):
    transfer = (1-TRANSFER["delta"])*(1+(q/(step*H))**TRANSFER["beta"])**TRANSFER["gamma"]+TRANSFER["delta"]
    return transfer**2


def orthogonal_components(basis, signal, tolerance):
    u, s, _ = np.linalg.svd(basis, full_matrices=False)
    u = u[:, s > tolerance]
    retained = u @ (u.T @ signal)
    return retained, signal-retained, u.shape[1]


def power_projection(z, k, background, power, resolution):
    zfactor = (1+z)/4
    f = INPUTS["flux"]
    amplitude = f["amplitude"]*zfactor**f["amplitude_z"]
    beta = f["beta"]*zfactor**f["beta_z"]
    ct = f["counterterm_km_s"]*zfactor**f["counterterm_z"]
    velocity = background.hubble_parameter(z)/(1+z)
    parallel = k*velocity
    pivot = 0.009*background.hubble_parameter(3)/4
    x, w = roots_legendre(resolution)
    half = np.log(UPPER/parallel)/2
    q = parallel[:, None]*np.exp(half[:, None]*(1+x))
    p = power.P(np.broadcast_to(z[:, None], q.shape), q, grid=False)
    mu2 = (parallel[:, None]/q)**2
    jacobian = velocity[:, None]*half[:, None]*w*q**2/(2*np.pi)
    bias = 1+beta[:, None]*mu2
    common = jacobian*p*np.exp(-(q/FILTER)**2)
    weights = common*bias**2
    thermal = np.exp(-(k/f["k_thermal_s_km"])**2)
    prefactor = amplitude*thermal
    tree = weights.sum(axis=1)
    total = prefactor*(tree+ct)
    d_beta = prefactor*(2*common*bias*mu2).sum(axis=1)*beta/f["beta"]
    d_ct = prefactor*ct/f["counterterm_km_s"]
    nuisance = np.column_stack((total/f["amplitude"], np.log(zfactor)*total, d_beta,
                                np.log(zfactor)*d_beta*f["beta"], d_ct, np.log(zfactor)*prefactor*ct))
    compression = prefactor[:, None]*np.column_stack((tree, np.sum(weights*np.log(q/pivot), axis=1)))
    signals = {str(step): prefactor*np.sum(weights*(transfer_squared(q, step)-1), axis=1)
               for step in INPUTS["kstep_h_Mpc"]}
    signals["uniform"] = -0.3*compression[:,0]
    z0, v0, k0, b0 = z[0], velocity[0], k[0], beta[0]
    def integrand(qv):
        return qv*power.P(z0, qv)*np.exp(-(qv/FILTER)**2)*(1+b0*(k0*v0/qv)**2)**2/(2*np.pi)

    comoving = v0*quad(integrand, k0*v0, UPPER, epsabs=1e-8, epsrel=1e-8)[0]
    velocity_integral = quad(lambda qv: v0**2*integrand(qv*v0), k0, UPPER/v0, epsabs=1e-7, epsrel=1e-8)[0]
    return total, nuisance, compression, signals, {
        "quad_relative_error": float(abs(tree[0]/comoving-1)),
        "velocity_jacobian_relative_error": float(abs(velocity_integral/comoving-1)),
        "pivot_Mpc_inverse": float(pivot),
    }


def evaluate(z, k, covariance, background, power, resolution):
    total, nuisance, modes, signals, checks = power_projection(z, k, background, power, resolution)
    chol = cholesky(covariance, lower=True)
    wm = solve_triangular(chol, modes, lower=True)
    wn = solve_triangular(chol, nuisance, lower=True)
    threshold = 1e-10*np.linalg.norm(wm)
    _, residual_modes, nuisance_rank = orthogonal_components(wn, wm, 1e-10*np.linalg.norm(wn))
    result = {}
    for label, signal in signals.items():
        s = solve_triangular(chol, signal, lower=True)
        _, s_free, _ = orthogonal_components(wn, s, 1e-10*np.linalg.norm(wn))
        kept, lost, rank = orthogonal_components(wm, s, threshold)
        kept_free, lost_free, free_rank = orthogonal_components(residual_modes, s_free, threshold)
        assert abs(np.dot(kept,lost)) < 1e-8*max(1,np.dot(s,s))
        assert abs(np.dot(kept_free,lost_free)) < 1e-8*max(1,np.dot(s_free,s_free))
        result[label] = {"unmarginalized_sn": float(np.linalg.norm(s)),
            "unmarginalized_retained_fraction": float(np.dot(kept,kept)/np.dot(s,s)),
            "profiled_sn": float(np.linalg.norm(s_free)),
            "profiled_retained_fraction": float(np.dot(kept_free,kept_free)/np.dot(s_free,s_free))
            if np.linalg.norm(s_free) > 1e-8 else None,
            "compression_rank": rank, "profiled_compression_rank": free_rank}
        if label != "uniform":
            logk = np.linspace(np.log(0.5), np.log(2), 100)
            polynomial = np.polynomial.polynomial.polyfit(logk, np.log(transfer_squared(
                checks["pivot_Mpc_inverse"]*np.exp(logk), float(label))), 2)
            result[label]["local_delta_log_amplitude"] = float(polynomial[0])
            result[label]["local_delta_slope"] = float(polynomial[1])
    return {"resolution": resolution, "nuisance_rank": nuisance_rank,
            "min_tree_flux_with_counterterm": float(total.min()), "integral_checks": checks, "signals": result}


def run(path):
    z, k, covariance, data = dataset(path)
    background, power = camb_background(z)
    normal, higher = [evaluate(z, k, covariance, background, power, n) for n in INPUTS["resolution"]]
    numeric = {name: abs(value["profiled_sn"]-normal["signals"][name]["profiled_sn"])
               for name, value in higher["signals"].items()}
    checks = {
        "cohort": data["selected_rows"] == 324 and len(set(z)) == 6,
        "covariance-symmetry": data["symmetry_absolute_error"] <= 1.1e-8,
        "covariance-stat-sys": data["stat_plus_sys_absolute_error"] < 1e-8,
        "covariance-diagonal": data["diagonal_relative_error"] < 1e-12,
        "distance-unit-jacobian": higher["integral_checks"]["velocity_jacobian_relative_error"] < 1e-9,
        "independent-quadrature": higher["integral_checks"]["quad_relative_error"] < 5e-6,
        "profiled-resolution": max(numeric.values()) < 1e-3,
        "uniform-exact-compression": abs(higher["signals"]["uniform"]["unmarginalized_retained_fraction"]-1) < 1e-12,
        "uniform-nuisance-null": higher["signals"]["uniform"]["profiled_sn"] < 1e-8,
    }
    return {"validation": "PASS_DESI_TREE_SHAPE_CONTROL" if all(checks.values()) else "CONTROL_DISCREPANCY",
            "checks": checks, "dataset": data, "versions": {p: version(p) for p in ("numpy", "scipy", "astropy", "camb")},
            "resolution_profiled_sn_differences": numeric, "standard": normal, "higher": higher,
            "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run(args.data)
    raw = json.dumps(result, indent=2, allow_nan=False)+"\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(raw)
    print(result["validation"], sum(result["checks"].values()), len(result["checks"]))
