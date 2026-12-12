"""Full-covariance supernova bias-template replay on released light curves."""

import argparse
import hashlib
from importlib.metadata import version
from io import StringIO
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.interpolate import BSpline
from scipy.linalg import cholesky, cho_solve, solve_triangular
from scipy.special import ndtr


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
INPUTS = json.loads((PACKAGE / "inputs.json").read_bytes())


def check_inputs(directory):
    pins = {ROOT / key: value for key, value in INPUTS["scientific_source_pins"].items()}
    pins.update({directory / name: value for name, (_, value) in INPUTS["sources"].items()})
    for path, digest in pins.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest.lower(), path


def read_snana(path):
    lines = path.read_text().splitlines()
    names = next(line.split()[1:] for line in lines if line.startswith("VARNAMES:"))
    rows = "\n".join(line[4:] for line in lines if line.startswith("SN:"))
    return pd.read_csv(StringIO(rows), sep=r"\s+", names=names, dtype={"CID": str})


def precision(path):
    with np.load(path, allow_pickle=False) as source:
        n = int(source["nsn"][0])
        matrix = np.zeros((n, n))
        matrix[np.triu_indices(n)] = source["cov"]
    return matrix + np.triu(matrix, 1).T


def des_sample(directory):
    hd = read_snana(directory / "des_hd.csv")
    meta = read_snana(directory / "des_meta.csv")
    for col in ("zHD", "zHEL"):
        meta = meta.rename(columns={col: col + "_meta"})
    data = hd.merge(meta, on=["CID", "IDSURVEY"], suffixes=("_hd", ""), sort=False,
                    validate="one_to_one")
    assert len(data) == len(hd) == len(meta) == 1820
    assert data.CID.equals(hd.CID) and data.IDSURVEY.equals(hd.IDSURVEY)
    for col in ("zHD", "zHEL"):
        np.testing.assert_array_equal(data[col], data[col + "_meta"])
    stat = precision(directory / "des_stat.npz")
    assert np.count_nonzero(stat - np.diag(stat.diagonal())) == 0
    zcut = data.zHEL >= 0.025
    variance = 1/stat.diagonal()
    removed = zcut & (variance > 1000)
    idx = np.flatnonzero(zcut & ~removed)
    removed_pcc_min = float(data.loc[removed, "PROBCC_BEAMS"].min())
    invtot = precision(directory / "des_tot.npz")
    # Subselect the covariance, not the packed precision. Solve only the
    # selected identity columns instead of forming the whole inverse.
    covariance = cho_solve((cholesky(invtot, lower=True), True), np.eye(len(data))[:, idx])[idx, :]
    covariance = (covariance+covariance.T)/2
    data = data.iloc[idx]
    low = data.IDSURVEY.to_numpy() != 10
    deep = data.FIELD.str.contains(r"C3|X3").to_numpy()
    groups = np.select([low, deep], ["low", "deep"], default="shallow")
    return data, covariance, groups, "biasCor_mu", {
        "precut": len(hd), "zcut": int(zcut.sum()), "variance_cut": int(len(hd[zcut])-len(idx)),
        "removed_pcc_min": removed_pcc_min,
    }


def pantheon_sample(directory):
    data = pd.read_csv(directory / "pantheon.dat", sep=r"\s+", dtype={"CID": str})
    raw = np.loadtxt(directory / "pantheon.cov")
    assert raw[0] == len(data) == 1701
    covariance = raw[1:].reshape((len(data), len(data)))
    zcut = data[data.zHEL >= 0.025]
    unique = zcut.sort_values("mBERR", kind="stable").drop_duplicates("CID")
    sample = unique[~unique.CID.isin(INPUTS["pantheon_alias_removals"])].sort_index()
    idx = sample.index.to_numpy()
    groups = np.where(sample.IDSURVEY.isin(INPUTS["pantheon_lowz_surveys"]), "low", "main")
    return sample, covariance[np.ix_(idx, idx)], groups, "biasCor_m_b", {
        "precut": len(data), "zcut": len(zcut), "cid_unique": len(unique),
        "alias_removals": INPUTS["pantheon_alias_removals"],
    }


def smooth_components(z, bias, groups):
    smooth = np.empty_like(bias)
    for group in sorted(set(groups)):
        mask = groups == group
        member_z = z[mask]
        count = 3 if group == "low" else 4
        knots = np.quantile(member_z, np.linspace(0, 1, count))
        t = np.r_[np.repeat(knots[0], 4), knots[1:-1], np.repeat(knots[-1], 4)]
        design = BSpline.design_matrix(member_z, t, 3).toarray()
        coeff = np.linalg.lstsq(design, bias[mask], rcond=None)[0]
        smooth[mask] = design @ coeff
    return smooth


def distance_moduli(data, omega, nodes):
    x, w = np.polynomial.legendre.leggauss(nodes)
    z = data.zHD.to_numpy()
    weights = z[:, None] * w/2
    integrand_factor = (1 + z[:, None]*(1+x)/2)**3-1
    output = np.empty((len(z), len(omega)))
    for start in range(0, len(omega), 20):
        batch = omega[start:start+20]
        integral = np.sum(weights/np.sqrt(1+batch[:, None, None]*integrand_factor), axis=-1)
        dl = (1+data.zHEL.to_numpy()) * (299792.458/70) * integral
        output[:, start:start+len(batch)] = (5*np.log10(dl)+25).T
    return output


def summarize(omega, whitened, design, priors):
    q, r = np.linalg.qr(design, mode="reduced")
    qty = q.T @ whitened
    nuisance = solve_triangular(r, qty)
    residual = whitened - q @ qty
    chi2 = np.einsum("ij,ij->j", residual, residual)
    mode = int(np.argmin(chi2))
    relative = (chi2-chi2[mode])/2
    weights = np.exp(-relative)
    weights[[0,-1]] /= 2
    weights /= weights.sum()
    mean = float(omega @ weights)
    width = float(np.sqrt((omega-mean)**2 @ weights))
    inverse = solve_triangular(r, np.eye(len(r)))
    conditional_var = np.sum(inverse**2, axis=1)
    nuisance_mean = nuisance @ weights
    nuisance_sd = np.sqrt((nuisance-nuisance_mean[:, None])**2 @ weights + conditional_var)
    # Nuisance integration contributes a constant determinant for a
    # fixed design. Its normalization cancels within this Omega curve.
    # The union bound checks whether the stated top hats can affect it.
    union = 0.0
    for i, lo, hi in priors:
        sd = np.sqrt(conditional_var[i])
        union += float((ndtr((lo-nuisance[i])/sd)+ndtr((nuisance[i]-hi)/sd)) @ weights)
    return {"omega_mean": mean, "omega_sd": width, "omega_mode": float(omega[mode]),
            "chi2_min": float(chi2[mode]), "nuisance_mean": nuisance_mean.tolist(),
            "nuisance_sd": nuisance_sd.tolist(), "log_design_gram_det": float(2*np.log(np.abs(r.diagonal())).sum()),
            "prior_excluded_probability_bound": union, "endpoint_weight": float(weights[0]+weights[-1])}


def evaluate(data, covariance, groups, bias_column):
    chol = cholesky(covariance, lower=True)
    whiten = lambda values: solve_triangular(chol, values, lower=True)
    bias = data[bias_column].to_numpy()
    smooth = smooth_components(data.zHD.to_numpy(), bias, groups)
    low = (groups == "low").astype(float)
    main_drift = smooth*(1-low)
    base_design = np.column_stack((-data.x1, data.c, np.ones(len(data)),
                                   np.where(data.HOST_LOGMASS >= 10, -0.5, 0.5)))
    design = whiten(np.column_stack((base_design, main_drift, low)))
    y = whiten(data.mB.to_numpy()-bias)
    offsets = whiten(np.column_stack((bias, smooth, bias-smooth)))
    variants = {
        "fiducial": (y, [0,1,2,3], []),
        "full_off": (y+offsets[:,0], [0,1,2,3], []),
        "smooth_off": (y+offsets[:,1], [0,1,2,3], []),
        "scatter_off": (y+offsets[:,2], [0,1,2,3], []),
        "drift": (y, [0,1,2,3,4], [(4,-4,4)]),
        "anchor": (y, [0,1,2,3,5], [(4,-1,1)]),
        "both": (y, [0,1,2,3,4,5], [(4,-4,4),(5,-1,1)]),
    }
    results = {}
    for label, size, nodes in (("standard", 1001, 24), ("higher", 2001, 48)):
        grid = np.linspace(0.05, 0.65, size)
        theory_white = whiten(distance_moduli(data, grid, nodes))
        fits = {name: summarize(grid, v[:, None]-theory_white, design[:, cols], priors)
                for name, (v, cols, priors) in variants.items()}
        fid = fits["fiducial"]
        for metrics in fits.values():
            metrics["shift_sigma"] = (metrics["omega_mean"]-fid["omega_mean"])/fid["omega_sd"]
            metrics["width_ratio"] = metrics["omega_sd"]/fid["omega_sd"]
            metrics["delta_chi2"] = metrics["chi2_min"]-fid["chi2_min"]
        j = int(np.argmin(abs(grid-fid["omega_mode"])))
        dmu = (theory_white[:, j+1]-theory_white[:, j-1])/(grid[j+1]-grid[j-1])
        q, _ = np.linalg.qr(design[:, :4], mode="reduced")
        u = dmu-q @ (q.T @ dmu)
        fisher_sigma = 1/np.linalg.norm(u)
        fits["local_projection"] = {
            "sigma_omega": float(fisher_sigma),
            "shift_sigma_fiducial": [(float(u @ col)*fisher_sigma**2)/fid["omega_sd"] for col in offsets.T],
            "projected_nuisance_norm": float(np.linalg.norm(q.T @ u)),
        }
        results[label] = fits
    return results


def run(directory):
    check_inputs(directory)
    results, checks, cohort, ledger = {}, {}, {}, []
    for name, loader in (("Pantheon+", pantheon_sample), ("DES-Dovekie", des_sample)):
        data, covariance, groups, bias, counts = loader(directory)
        counts["groups"] = {grp: int((groups == grp).sum()) for grp in sorted(set(groups))}
        cohort[name] = counts
        for idx, cid, survey, group in zip(data.index, data.CID, data.IDSURVEY, groups, strict=True):
            ledger.append(f"{name}\t{idx}\t{cid}\t{survey}\t{group}")
        results[name] = evaluate(data, covariance, groups, bias)
        lower, higher = (results[name][key] for key in ("standard", "higher"))
        published = INPUTS["published"][name]
        checks[f"{name}/cohort"] = len(data) == published["n"]
        shift = higher["full_off"]["shift_sigma"]
        checks[f"{name}/full-off-sign"] = shift > 0
        checks[f"{name}/full-off-shift"] = abs(shift-published["full_shift_sigma"]) < 0.45
        for variant in higher.keys()-{"local_projection"}:
            for param in ("omega_mean", "omega_sd"):
                checks[f"{name}/{variant}/{param}-resolution"] = abs(higher[variant][param]-lower[variant][param]) < 1e-4
            checks[f"{name}/{variant}/prior-tail"] = higher[variant]["prior_excluded_probability_bound"] < 1e-6
            checks[f"{name}/{variant}/grid-tail"] = higher[variant]["endpoint_weight"] < 1e-9
        if name == "DES-Dovekie":
            checks["DES-Dovekie/drift-width"] = abs(higher["drift"]["width_ratio"]-published["drift_width_ratio"]) < 0.20
            checks["DES-Dovekie/anchor-offset"] = abs(higher["anchor"]["nuisance_mean"][4]-published["anchor_offset_mag"]) < 0.012
    return {"validation": "PASS_SN_TEMPLATE_CONTROL" if all(checks.values()) else "CONTROL_DISCREPANCY",
            "versions": {pkg: version(pkg) for pkg in ("numpy", "scipy", "pandas")},
            "cohort": cohort, "checks": dict(sorted(checks.items())), "results": results,
            "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}, ledger


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--cohort", type=Path, required=True)
    args = parser.parse_args()
    receipt, ledger = run(args.data)
    raw = json.dumps(receipt, indent=2, allow_nan=False)+"\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(raw)
    with args.cohort.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write("sample\trelease_row_0based\tcandidate\tsurvey\tgroup\n" + "\n".join(ledger) + "\n")
    print(receipt["validation"], sum(receipt["checks"].values()), len(receipt["checks"]))
