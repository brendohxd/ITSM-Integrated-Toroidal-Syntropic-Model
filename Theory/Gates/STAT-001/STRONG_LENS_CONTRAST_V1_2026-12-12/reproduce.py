"""Matched affine contrast-likelihood calibration and a mass-sheet control."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
CONFIGURATIONS = (
    ("gaussian_equal", 500, 30, 0.05, 1.0, 601),
    ("gaussian_unequal", 1000, 100, 0.05, 2.0, 602),
    ("disk_unequal", 1000, 100, 0.10, 2.0, 603),
)


def lens(p, q):
    x = np.zeros((*p.shape, 4, 2))
    x[..., 0, 0] = 1 / p
    x[..., 0, 1] = 0.2
    x[..., 1, 1] = 1.5
    x[..., 2, 0] = -0.8
    x[..., 3, 0] = 0.3 * q
    x[..., 3, 1] = 1 / (p * q)
    t = np.stack((q, np.zeros_like(q), -q, np.full_like(q, 0.4)), axis=-1)
    return x, t


def coefficients(x, shift, sigma, source_scale):
    """Quadratic and determinant terms in a fixed image coordinate chart."""
    precision = np.diag(sigma**-2)
    weighted = precision @ x
    gram = x.swapaxes(-1, -2) @ weighted
    residual = precision - weighted @ np.linalg.solve(gram, weighted.swapaxes(-1, -2))
    log_gram = np.linalg.slogdet(gram)[1]
    contrasts = (residual, np.zeros_like(log_gram))
    posterior_gram = gram + np.eye(2) / 1000**2
    default = (precision - weighted @ np.linalg.solve(posterior_gram, weighted.swapaxes(-1, -2)),
               -0.5 * np.linalg.slogdet(posterior_gram)[1])
    harville = (residual, 0.5 * (np.linalg.slogdet(x.swapaxes(-1, -2) @ x)[1] - log_gram))
    cov = np.diag(sigma**2) + source_scale[..., None, None]**2 * (x @ x.swapaxes(-1, -2))
    exact = (np.linalg.inv(cov), -0.5 * np.linalg.slogdet(cov)[1])
    mapper = np.concatenate((np.broadcast_to(np.eye(4), x.shape[:-2] + (4, 4)), -shift[..., None]), axis=-1)
    return {name: ((mapper.swapaxes(-1, -2) @ matrix @ mapper).reshape(-1, 25), log_factor)
            for name, (matrix, log_factor) in
            zip(("contrast", "default", "harville", "exact_gaussian"), (contrasts, default, harville, exact))}


def generate(name, draws, families, noise, second_sigma_ratio, seed):
    rng = np.random.default_rng(seed)
    truth = rng.uniform(0.6, 1.4, (draws, 2))
    p, q = truth.T
    x, t = lens(p, q)
    source_scale = 0.4 * p**2 / q
    if name.startswith("gaussian"):
        beta = rng.normal(size=(draws, families, 2))
    else:
        angle = rng.uniform(0, 2 * np.pi, (draws, families))
        rho = np.sqrt(rng.random((draws, families)))
        beta = rho[..., None] * np.stack((np.cos(angle), np.sin(angle)), axis=-1)
    sigma = noise * np.array([1, 1, second_sigma_ratio, second_sigma_ratio])
    y = (beta * source_scale[:, None, None]) @ x.swapaxes(-1, -2) + t[:, None, :]
    y += rng.normal(size=y.shape) * sigma
    augmented = np.concatenate((y, np.ones((draws, families, 1))), axis=-1)
    scatter = (augmented.swapaxes(-1, -2) @ augmented).reshape(draws, 25)
    return truth, sigma, scatter


def quantiles(marginal, grid):
    cdf = np.cumsum(marginal, axis=-1) - 0.5 * marginal
    return np.array([np.interp([0.16, 0.50, 0.84], row, grid) for row in cdf])


def calibration(config, bins):
    name, _, families, _, _, _ = config
    truth, sigma, scatter = generate(*config)
    axis = 0.6 + 0.8 * (np.arange(bins) + 0.5) / bins
    p, q = (a.ravel() for a in np.meshgrid(axis, axis, indexing="ij"))
    x, shift = lens(p, q)
    result = {}
    intervals = {}
    for method, (quad, log_factor) in coefficients(x, shift, sigma, 0.4 * p**2 / q).items():
        if method == "exact_gaussian" and name.startswith("disk"):
            continue
        posterior = []
        for batch in np.array_split(scatter, 32):
            log_grid = -0.5 * (batch @ quad.T) + families * log_factor
            weight = np.exp(log_grid - np.max(log_grid, axis=1, keepdims=True)).reshape(-1, bins, bins)
            weight /= np.sum(weight, axis=(1, 2), keepdims=True)
            posterior.append(np.stack((quantiles(weight.sum(axis=2), axis), quantiles(weight.sum(axis=1), axis)), axis=1))
        bounds = np.concatenate(posterior, axis=0)
        intervals[method] = bounds
        low, median, high = bounds.transpose(2, 0, 1)
        z = (median - truth) / (0.5 * (high - low))
        result[method] = {"mean_z": np.mean(z, axis=0).tolist(),
                          "mean_z_mc_se": (np.std(z, axis=0, ddof=1) / np.sqrt(len(z))).tolist(),
                          "coverage_68": np.mean((low <= truth) & (truth <= high), axis=0).tolist()}
    if "exact_gaussian" in intervals:
        low, median, high = intervals["exact_gaussian"].transpose(2, 0, 1)
        for method, bounds in intervals.items():
            shift_from_exact = (bounds[..., 1] - median) / (0.5 * (high - low))
            result[method]["paired_median_shift_in_exact_half_widths"] = np.mean(shift_from_exact, axis=0).tolist()
    return result


def independent_checks():
    x, shift = lens(np.array(0.83), np.array(1.17))
    y = np.array([0.9, 0.32, -1.1, 0.75])
    sigma = np.array([0.05, 0.05, 0.1, 0.1])
    source_scale = np.array(0.4 * 0.83**2 / 1.17)
    model = coefficients(x, shift, sigma, source_scale)
    augmented = np.append(y, 1)
    data = np.outer(augmented, augmented).ravel()
    design = x / sigma[:, None]
    whitened = (y - shift) / sigma
    ortho = np.linalg.qr(design, mode="complete")[0]
    explicit_chi2 = np.linalg.norm(ortho[:, 2:].T @ whitened)**2
    explicit_error = abs(explicit_chi2 - float((model["contrast"][0] @ data).item()))
    gram_plus = design.T @ design + np.eye(2) / source_scale**2
    map_beta = np.linalg.solve(gram_plus, design.T @ whitened)
    square = np.linalg.norm(whitened - design @ map_beta)**2 + np.linalg.norm(map_beta / source_scale)**2
    determinant = 2 * np.sum(np.log(sigma)) + 4 * np.log(source_scale) + np.linalg.slogdet(gram_plus)[1]
    exact_quad, exact_log_factor = model["exact_gaussian"]
    gaussian_error = abs(-0.5 * (square + determinant) - float((-0.5 * (exact_quad @ data) + exact_log_factor).item()))
    assert explicit_error < 1e-10 and gaussian_error < 1e-10
    equal = coefficients(x, shift, np.full(4, 0.05), source_scale)
    x2, t2 = lens(np.array(1.23), np.array(0.91))
    equal2 = coefficients(x2, t2, np.full(4, 0.05), source_scale)
    assert abs(equal["harville"][1] - equal2["harville"][1]) < 1e-12
    unequal2 = coefficients(x2, t2, sigma, source_scale)
    unequal_shift = abs(model["harville"][1] - unequal2["harville"][1])
    assert unequal_shift > 0.01
    return {"qr_chi2_error": explicit_error, "completed_square_loglike_error": gaussian_error,
            "unequal_harville_logfactor_change": float(unequal_shift)}


def mass_sheet_control():
    radius, source, h0 = 1.0, 0.25, 0.7
    images = np.array([source + radius, source - radius])
    factors = np.array([0.8, 1.0, 1.2])
    alpha = radius * np.sign(images)
    phi = 0.5 * (images - source)**2 - radius * np.abs(images)
    delay = np.diff(phi)[0] / h0
    magnification = 1 / (1 - radius / np.abs(images))
    rows = []
    for factor in factors:
        mapped = images - factor * alpha - (1 - factor) * images
        transformed_phi = (0.5 * (images - factor * source)**2 -
                           factor * radius * np.abs(images) - 0.5 * (1 - factor) * images**2)
        transformed_delay = np.diff(transformed_phi)[0] / (factor * h0)
        image_inverse = np.array([np.diag((1.0, 1.0 / mag)) for mag in magnification])
        transformed_mu = 1 / np.linalg.det(factor * image_inverse)
        # Both images' source-to-image blocks scale as 1/factor.
        design = np.concatenate(np.linalg.inv(image_inverse), axis=0)
        gram = design.T @ design
        sheet_gram = (design / factor).T @ (design / factor)
        # Use a fixed, nonzero astrometric residual in image coordinates.
        astrometric_noise = np.array([0.095, -0.04, 0.12, 0.055])
        def contrast_chi2(matrix):
            ortho = np.linalg.qr(matrix, mode="complete")[0]
            return np.linalg.norm(ortho[:, 2:].T @ astrometric_noise)**2

        contrast_shift = contrast_chi2(design / factor) - contrast_chi2(design)
        default_ratio = np.sqrt(np.linalg.det(gram) / np.linalg.det(sheet_gram))
        assert np.allclose(mapped, factor * source, rtol=0, atol=1e-14)
        assert abs(transformed_delay - delay) < 1e-14
        assert np.allclose(transformed_mu, magnification / factor**2, rtol=1e-14, atol=0)
        assert abs(default_ratio - factor**2) < 1e-14
        assert abs(contrast_shift) < 1e-14
        rows.append({"sheet_factor": factor, "h0": factor * h0,
                     "signed_magnifications": transformed_mu.tolist(), "delay": transformed_delay,
                     "contrast_chi2_change": contrast_shift,
                     "flat_source_image_likelihood_ratio_per_family": default_ratio,
                     "flat_source_ratio_six_families": default_ratio**6})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    pins = json.loads((PACKAGE / "inputs.json").read_text(encoding="utf-8"))
    for name, digest in pins.items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    controls = independent_checks()
    sheet = mass_sheet_control()
    runs = {config[0]: {bins: calibration(config, bins) for bins in (81, 161)}
            for config in CONFIGURATIONS}
    for grids in runs.values():
        finest = grids[161]
        contrast = finest["contrast"]
        assert np.max(np.abs(contrast["mean_z"])) < 0.25
        assert np.all((np.array(contrast["coverage_68"]) >= 0.60) & (np.array(contrast["coverage_68"]) <= 0.76))
        for metric in ("mean_z", "coverage_68"):
            assert np.max(np.abs(np.array(contrast[metric]) - grids[81]["contrast"][metric])) < 0.04
        assert finest["default"]["mean_z"][0] > 0.35
    result = {"validation": "PASS_AFFINE_AND_SIS_MOCKS", "controls": controls, "mass_sheet": sheet,
              "configurations": CONFIGURATIONS, "calibration": runs, "physics_pass": False,
              "gate_effect": "NONE", "Rule9_cleared": False}
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "receipt.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
