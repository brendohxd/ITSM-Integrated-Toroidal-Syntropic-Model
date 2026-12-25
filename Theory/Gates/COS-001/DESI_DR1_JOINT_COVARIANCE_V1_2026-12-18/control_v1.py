"""Replay a likelihood covariance control using public DESI DR1 products."""

import argparse
import hashlib
import json
import math
from pathlib import Path

import h5py
import numpy as np


HERE = Path(__file__).resolve().parent
URL = (
    "https://data.desi.lbl.gov/public/dr1/vac/dr1/full-shape-bao-clustering/"
    "v1.0/data/likelihood/"
)
SUMS = "dr1_vac_dr1_full-shape-bao-clustering_v1.0_data_likelihood.sha256sum"
BINS = {
    "BGS_BRIGHT-21.5_GCcomb_z0.1-0.4": ("qiso",),
    "ELG_LOPnotqso_GCcomb_z1.1-1.6": ("qpar", "qper"),
    "LRG_GCcomb_z0.4-0.6": ("qpar", "qper"),
    "LRG_GCcomb_z0.6-0.8": ("qpar", "qper"),
    "LRG_GCcomb_z0.8-1.1": ("qpar", "qper"),
    "QSO_GCcomb_z0.8-2.1": ("qiso",),
}


def names():
    for tag in BINS:
        tail = f"spectrum-poles-rotated+bao-recon_syst-rotation-hod-photo_{tag}_thetacut0.05.h5"
        yield tag, "likelihood_" + tail, "likelihood_shapefit_" + tail


def source_inventory(directory):
    sums = (directory / SUMS).read_bytes()
    official = {name: digest for digest, name in map(str.split, sums.decode().splitlines())}
    files = {SUMS: {"url": URL + SUMS, "sha256": hashlib.sha256(sums).hexdigest()}}
    for _, raw, compressed in names():
        for name in (raw, compressed):
            data = (directory / name).read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            if digest != official[name]:
                raise ValueError(f"Checksum differs from DESI list: {name}")
            files[name] = {"url": URL + name, "sha256": digest, "bytes": len(data)}
    return files


def read_ordered(group, layout):
    assert tuple(group["labels_values"].asstr()[:]) == tuple(layout)
    arrays = []
    for component, fields in layout.items():
        block = group[component]
        assert tuple(block["labels_values"].asstr()[:]) == tuple(fields)
        for label, count in fields.items():
            vector = block[label]["value"][:]
            assert vector.shape == (count,) and np.isfinite(vector).all()
            arrays.append(vector)
    return np.concatenate(arrays)


def unpack(path, layout, input_layout):
    with h5py.File(path) as product:
        vector = read_ordered(product["observable"], layout)
        for group in ("covariance/observable", "window/observable"):
            assert read_ordered(product[group], layout).size == vector.size
        theory = read_ordered(product["window/theory"], input_layout)
        covariance = product["covariance/value"][:]
        window = product["window/value"][:]
    assert covariance.shape == (vector.size, vector.size)
    assert window.shape == (vector.size, theory.size) and np.isfinite(window).all()
    marginal = np.sqrt(np.diag(covariance))
    assert np.isfinite(covariance).all() and np.all(marginal > 0)
    asymmetry = float(np.max(np.abs(covariance - covariance.T) / np.outer(marginal, marginal)))
    assert asymmetry < 1e-13
    return vector, (covariance + covariance.T) / 2, window, asymmetry


def split_covariance(covariance, n_left):
    a = covariance[:n_left, :n_left]
    b = covariance[:n_left, n_left:]
    d = covariance[n_left:, n_left:]
    la = np.linalg.cholesky(a)
    ld = np.linalg.cholesky(d)
    left_cross = np.linalg.solve(la, b)
    whitened = np.linalg.solve(ld, left_cross.T).T
    u, singular, vt = np.linalg.svd(whitened, full_matrices=False)
    assert 0 < singular[0] < 1
    schur = d - left_cross.T @ left_cross
    independent_schur = d - b.T @ np.linalg.solve(a, b)
    np.testing.assert_allclose(schur, independent_schur, rtol=1e-11, atol=1e-14)
    right_direction = np.linalg.solve(ld.T, vt[0])
    np.testing.assert_allclose(right_direction @ d @ right_direction, 1.0)
    np.testing.assert_allclose(right_direction @ schur @ right_direction, 1 - singular[0] ** 2)
    return la, ld, b, schur, u, singular, vt


def gaussian_terms(covariance, residual):
    lower = np.linalg.cholesky(covariance)
    standardized = np.linalg.solve(lower, residual)
    return np.array([standardized @ standardized, 2 * np.log(np.diag(lower)).sum()])


def direction_controls(covariance, la, ld, u, rho, vt, draws):
    a = draws[:, 0]
    b = rho * a + math.sqrt(1 - rho * rho) * draws[:, 1]
    controls = {}
    for label, sign in (("in_phase", 1), ("opposite_phase", -1)):
        direction = np.r_[la @ u[:, 0], sign * ld @ vt[0]]
        variance = (1 + sign * rho) / 2
        joint_variance = 1 / (direction @ np.linalg.solve(covariance, direction))
        np.testing.assert_allclose(joint_variance, variance, rtol=1e-10)
        amplitude = (a + sign * b) / 2
        coverage = math.erf(1 / math.sqrt(4 * variance))
        sampled_coverage = np.mean(np.abs(amplitude) <= math.sqrt(0.5))
        assert abs(sampled_coverage - coverage) < 0.004
        np.testing.assert_allclose(np.var(amplitude), variance, rtol=0.015)
        controls[label] = {
            "diagonal_to_joint_sigma": float(math.sqrt(0.5 / variance)),
            "coverage_exact": coverage,
            "coverage_sampled": float(sampled_coverage),
        }
    return controls


def run(directory):
    draws = np.random.default_rng(20261218).standard_normal((2**18, 2))
    results = {}
    for tag, raw, compressed in names():
        bao = dict.fromkeys(BINS[tag], 1)
        spectrum = {"spectrum": {"0": 36, "2": 36}, "baorecon": bao}
        theory = {"spectrum": {"0": 349, "2": 349, "4": 349}, "baorecon": bao}
        observed, cov, window, raw_asymmetry = unpack(directory / raw, spectrum, theory)
        n_bao = len(bao)
        n_spectrum = observed.size - n_bao
        np.testing.assert_array_equal(window[-n_bao:, -n_bao:], np.eye(n_bao))
        assert not np.any(window[-n_bao:, :-n_bao])
        assert not np.any(window[:-n_bao, -n_bao:])
        la, ld, cross, schur, u, singular, vt = split_covariance(cov, n_spectrum)
        residual_spectrum = la @ np.linspace(-0.7, 0.9, n_spectrum)
        residual_bao = observed[-n_bao:] - 1
        joint = gaussian_terms(cov, np.r_[residual_spectrum, residual_bao])
        a = cov[:n_spectrum, :n_spectrum]
        conditional_residual = residual_bao - cross.T @ np.linalg.solve(a, residual_spectrum)
        factored = gaussian_terms(a, residual_spectrum) + gaussian_terms(schur, conditional_residual)
        np.testing.assert_allclose(joint, factored, rtol=1e-11, atol=1e-11)
        precision = np.linalg.solve(cov, np.eye(observed.size))
        np.testing.assert_allclose(precision[-n_bao:, -n_bao:] @ schur, np.eye(n_bao), atol=1e-11)
        d = cov[-n_bao:, -n_bao:]
        shape = {"shapefit": dict.fromkeys(("qiso", "qap", "df", "dm"), 1)}
        point, shape_cov, shape_window, shape_asymmetry = unpack(directory / compressed, shape, shape)
        np.testing.assert_array_equal(shape_window, np.eye(4))
        shape_residual = point - [1, 1, 1, 0]
        shape_chi2 = gaussian_terms(shape_cov, shape_residual)[0]
        np.testing.assert_allclose(shape_chi2, shape_residual @ np.linalg.solve(shape_cov, shape_residual))
        shape_singular = split_covariance(shape_cov, 2)[5]
        results[tag] = {
            "spectrum_rows": n_spectrum,
            "bao_labels": list(bao),
            "released_covariance_normalized_asymmetry": raw_asymmetry,
            "canonical_correlations": singular.tolist(),
            "conditional_to_marginal_bao_sigma": np.sqrt(np.diag(schur) / np.diag(d)).tolist(),
            "leading_conditional_to_marginal_sigma": float(np.sqrt(1 - singular[0] ** 2)),
            "joint_gaussian_chi2_logdet": joint.tolist(),
            "conditional_factor_chi2_logdet": factored.tolist(),
            "directions": direction_controls(cov, la, ld, u, singular[0], vt, draws),
            "shapefit_dilation_growth_shape_correlations": shape_singular.tolist(),
            "shapefit_unit_coordinate_chi2": float(shape_chi2),
            "shapefit_covariance_normalized_asymmetry": shape_asymmetry,
        }
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_dir", type=Path)
    args = parser.parse_args()
    sources = source_inventory(args.data_dir)
    assert sources == json.loads((HERE / "inputs.json").read_bytes())
    source_pins = {
        f"Theory/Gates/COS-001/{HERE.name}/{name}": hashlib.sha256((HERE / name).read_bytes()).hexdigest()
        for name in ("CONTRACT.md", "control_v1.py", "inputs.json")
    }
    print(json.dumps({
        "source_pins": source_pins,
        "draw_count": 2**18,
        "draw_seed": 20261218,
        "bins": run(args.data_dir),
        "physics_pass": False,
        "gate_effect": "NONE",
        "Rule9": "DEFERRED",
    }, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
