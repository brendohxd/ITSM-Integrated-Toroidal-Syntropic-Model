"""Replay the released eBOSS data-vector Fisher and audit covariance masking."""

import argparse
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import re

import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.linalg import block_diag, cholesky, cho_solve, solve_triangular


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
INPUTS = json.loads((PACKAGE / "inputs.json").read_bytes())


def check_inputs(directory):
    pins = {ROOT / name: sha for name, sha in INPUTS["scientific_source_pins"].items()}
    pins.update({directory / name: sha for name, (_, sha) in INPUTS["sources"].items()})
    for path, sha in pins.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == sha, path


def load_eboss(directory):
    data = np.loadtxt(directory / "Pk1D_data.dat", skiprows=1)
    systematics = np.loadtxt(directory / "Pk1D_syst.dat", skiprows=1)
    correlation = np.loadtxt(directory / "Pk1D_cor.dat")
    assert data.shape == (455, 6) and systematics.shape == (455, 8) and correlation.shape == (455, 35)
    redshift, k, flux, stat = data[:, :4].T
    assert np.all(flux > 0) and np.all(stat > 0)
    blocks = correlation.reshape(-1, 35, 35)
    np.testing.assert_allclose(blocks, blocks.transpose(0, 2, 1), rtol=0, atol=1e-14)
    np.testing.assert_array_equal(np.diagonal(blocks, axis1=1, axis2=2), np.ones((13, 35)))
    assert all(len(set(z)) == 1 for z in redshift.reshape(-1, 35))
    np.testing.assert_array_equal(k.reshape(-1, 35), np.broadcast_to(k[:35], (13, 35)))
    sd = np.sqrt(stat**2 + np.sum(systematics**2, axis=1))
    covariance = block_diag(*blocks)*np.outer(sd, sd)
    return redshift, k, flux, covariance


def response(directory, redshift, k):
    sources = {float(re.search(r"_z(.+)\.csv", name)[1].replace("p", ".")): directory / name
               for name in INPUTS["sources"] if name.startswith("union3")}
    curves = []
    redshift_knots = sorted(sources)
    for z in redshift_knots:
        curve = np.loadtxt(sources[z], delimiter=",")
        curve = curve[np.argsort(curve[:, 0])]
        assert np.all(np.diff(curve[:, 0]) > 0)
        curves.append(curve)
    lower = max(curve[0, 0] for curve in curves)
    upper = min(curve[-1, 0] for curve in curves)
    common_grid = np.geomspace(lower, upper, 100)
    ratios = [np.interp(common_grid, curve[:, 0], curve[:, 1]) for curve in curves]
    interpolator = RegularGridInterpolator((redshift_knots, np.log10(common_grid)), np.asarray(ratios),
                                           bounds_error=False, fill_value=0.0)
    clamped = interpolator(np.column_stack((redshift, np.log10(np.maximum(k, lower)))))
    historical = interpolator(np.column_stack((redshift, np.log10(k))))
    return clamped, historical, lower, upper, redshift_knots


def white(covariance, vector):
    return solve_triangular(cholesky(covariance, lower=True), vector, lower=True)


def score(covariance, vector):
    v = white(covariance, vector)
    return float(v @ v)


def mask_compare(covariance, signal, outside, boost):
    inside = ~outside
    kept = covariance[np.ix_(inside, inside)]
    cross = covariance[np.ix_(outside, inside)]
    removed = covariance[np.ix_(outside, outside)]
    kept_chol = cholesky(kept, lower=True)
    schur = removed-cross @ cho_solve((kept_chol, True), cross.T)
    expected_removed = cross @ cho_solve((kept_chol, True), signal[inside])
    deletion = score(kept, signal[inside])
    scale = np.where(outside, np.sqrt(boost), 1)
    direct = score(covariance*np.outer(scale, scale), signal)
    decomposed = deletion+score(schur, signal[outside]/np.sqrt(boost)-expected_removed)
    limit = deletion+score(schur, expected_removed)
    return {"unmodified_information": score(covariance, signal), "boosted_information": direct,
            "deleted_information": deletion, "boosted_schur_information": decomposed,
            "infinite_boost_information": limit, "infinite_excess": limit-deletion,
            "outside_bins": int(outside.sum()), "kept_bins": int(inside.sum())}


def overlap(covariance, signal, k):
    # Use the comparison literature's pivot, in s/km.
    tilted = signal*np.log(k/0.009)
    s, t = white(covariance, np.column_stack((signal, tilted))).T
    amplitude = float((s @ t)/(s @ s))
    orthogonal = t-amplitude*s
    equal_norm = orthogonal*np.linalg.norm(s)/np.linalg.norm(orthogonal)
    return {"tilt_template_amplitude": amplitude,
            "tilt_orthogonal_fraction_of_squared_norm": float((orthogonal @ orthogonal)/(t @ t)),
            "equal_norm_residual_to_template_norm": float(np.linalg.norm(equal_norm)/np.linalg.norm(s)),
            "equal_norm_residual_template_amplitude": float((s @ equal_norm)/(s @ s))}


def run(directory):
    check_inputs(directory)
    z, k, power, covariance = load_eboss(directory)
    ratios, historical_ratios, lower, upper, redshift_knots = response(directory, z, k)
    signal = power*ratios
    reference = (directory / "fisher_data_vector_all_z.txt").read_text()
    total_reference = float(re.search(r"S/N BOSS DR14:\s+(\S+)", reference)[1])
    per_z_reference = {float(zi): float(s) for zi, s in re.findall(r"z=(\S+)\s+S/N=(\S+)", reference)}
    historical_signal = power * historical_ratios
    per_z = {float(zi): np.sqrt(score(covariance[np.ix_(z == zi, z == zi)], historical_signal[z == zi])).item()
             for zi in np.unique(z)}
    total = np.sqrt(score(covariance, historical_signal)).item()
    primary = (z >= 2.6) & (z <= 4.0)
    masked_bins = k[primary] < 0.003-1e-12
    c_primary = covariance[np.ix_(primary, primary)]
    s_primary = signal[primary]
    k_primary = k[primary]
    comparison = mask_compare(c_primary, s_primary, masked_bins, 1000)
    large_boost = mask_compare(c_primary, s_primary, masked_bins, 1e16)
    diagonal = mask_compare(np.diag(c_primary.diagonal()), s_primary, masked_bins, 1000)
    keep = ~masked_bins
    shape = overlap(c_primary[np.ix_(keep, keep)], s_primary[keep], k_primary[keep])
    checks = {
        "published-total-data-vector": abs(total-total_reference) < 1e-5,
        "per-redshift-data-vector": set(per_z) == set(per_z_reference) and
        all(abs(s-per_z_reference[zi]) < 1e-5 for zi, s in per_z.items()),
        "split-resolution": abs(total**2-sum(s*s for s in per_z.values())) < 1e-11,
        "after-domain-zero": bool(np.all(ratios[z > max(redshift_knots)] == 0)),
        "unchanged-supported-template": bool(np.all(ratios[k >= lower] == historical_ratios[k >= lower])),
        "mask-count": comparison["outside_bins"] == 32 and comparison["kept_bins"] == 248,
        "schur-finite": abs(comparison["boosted_information"]-comparison["boosted_schur_information"]) < 1e-10,
        "large-boost-limit": abs(large_boost["boosted_information"]-comparison["infinite_boost_information"]) < 1e-6,
        "diagonal-limit": abs(diagonal["infinite_excess"]) < 1e-12,
        "equal-norm-shape": abs(shape["equal_norm_residual_to_template_norm"]-1) < 1e-12,
        "orthogonal-shape": abs(shape["equal_norm_residual_template_amplitude"]) < 1e-12,
    }
    return {"validation": "PASS_EBOSS_TEMPLATE_CONTROL" if all(checks.values()) else "CONTROL_DISCREPANCY",
            "checks": checks, "versions": {name: version(name) for name in ("numpy", "scipy")},
            "historical_data_vector_sn": total, "published_sn": total_reference,
            "current_clamped_data_vector_sn": np.sqrt(score(covariance, signal)).item(),
            "historical_data_vector_sn_by_z": per_z,
            "published_sn_by_z": per_z_reference, "k_template_support_s_km": [lower, upper],
            "z_template_knots": redshift_knots, "primary_mask_comparison": comparison,
            "large_boost_comparison": large_boost, "diagonal_check": diagonal, "shape_check": shape,
            "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    receipt = run(args.data)
    raw = json.dumps(receipt, indent=2, allow_nan=False)+"\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(raw)
    print(receipt["validation"], sum(receipt["checks"].values()), len(receipt["checks"]))
