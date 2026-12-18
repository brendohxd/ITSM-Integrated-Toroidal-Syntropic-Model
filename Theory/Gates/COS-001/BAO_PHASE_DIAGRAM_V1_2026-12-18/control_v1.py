"""Independent DESI phase fit and matched acoustic-anchor backgrounds."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar
from scipy.special import ndtr, ndtri, softmax, roots_legendre
from scipy.stats import qmc


ROOT = Path(__file__).resolve().parents[4]
SOURCE = "Theory/Gates/COS-001/NEUTRINO_BAO_CONTROL_V1_2026-12-12/data"
PREFIX = f"{SOURCE}/desi_gaussian_bao_ALL_GCcomb_"
PINS = {
    PREFIX + "mean.txt": "9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585",
    PREFIX + "cov.txt": "252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509",
}
POWERS = (14, 16)
SEEDS = (119, 593, 1151, 1901)
REPORTED = np.array([1.096, 1.173, 1.252])


def read_data():
    for path, digest in PINS.items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, path
    table = np.loadtxt(ROOT / (PREFIX + "mean.txt"), dtype=str)
    indices = np.concatenate([np.flatnonzero(table[:, 2] == key) for key in ("DM_over_rs", "DH_over_rs")])
    redshifts = table[indices[:6], 0].astype(float)
    np.testing.assert_array_equal(redshifts, table[indices[6:], 0].astype(float))
    native = table[indices, 1].astype(float)
    old_cov = np.loadtxt(ROOT / (PREFIX + "cov.txt"))[np.ix_(indices, indices)]
    new_cov = old_cov.copy()
    updated = native.copy()
    ly_indices = [5, 11]
    for index in ly_indices:
        assert np.count_nonzero(old_cov[index]) == 2
    updated[ly_indices] = [39.32, 8.600]
    new_cov[np.ix_(ly_indices, ly_indices)] = [[0.33**2, 0.225 * 0.33 * 0.066],
                                               [0.225 * 0.33 * 0.066, 0.066**2]]
    assert len(redshifts) == 6 and not np.any(redshifts == 0.295)
    return redshifts, (updated, new_cov), (native, old_cov)


def design(x):
    # These column rescalings keep the normal matrix numerically balanced.
    pivot = 0.05
    return np.stack((x, np.full_like(x, pivot), pivot**2 / x, pivot**3 / x**2), axis=-1)


def condition(covariance, num):
    xcov = covariance[:num, :num]
    xfactor = np.linalg.cholesky(xcov)
    conditional_regression = np.linalg.solve(xcov, covariance[:num, num:]).T
    conditional_cov = covariance[num:, num:] - conditional_regression @ covariance[:num, num:]
    whitening = np.linalg.solve(np.linalg.cholesky(conditional_cov), np.eye(num))
    return xfactor, conditional_regression, whitening


def evaluations(native_data, covariance, redshifts, normal, likelihood):
    count = len(redshifts)
    original_dm, original_dh = np.split(native_data, 2)
    if likelihood == "phase":
        jacobian = np.concatenate((-1 / original_dm**2, -1 / (redshifts * original_dh**2)))
        covariance = covariance * np.outer(jacobian, jacobian)
        observed_x, observed_y = 1 / original_dm, 1 / (redshifts * original_dh)
        xfactor, regression, whitening = condition(covariance, count)
        differences = normal @ xfactor.T
        latent_angle = observed_x + differences
        independent_y = observed_y + differences @ regression.T
        columns = design(latent_angle)
        log_measure = np.zeros(len(normal))
    else:
        xfactor, regression, _ = condition(covariance, count)
        # The native conditional in DH is Gaussian but the model is linear in
        # 1/(z DH). Use a separate nonlinear-distance approximation only for
        # the native background fit. Here retain exact transverse inversion
        # and use the radial delta method at the conditional observed DH.
        differences = normal @ xfactor.T
        latent_angle = 1 / (original_dm + differences)
        conditional_dh = original_dh + differences @ regression.T
        independent_y = 1 / (redshifts * conditional_dh)
        radial_jacobian = -1 / (redshifts * conditional_dh**2)
        columns = design(latent_angle) / radial_jacobian[..., None]
        independent_y = independent_y / radial_jacobian
        _, _, whitening = condition(covariance, count)
        # The division by the radial derivative above linearizes the residual
        # in native distance units. The remaining Jacobian is d(angle)/d(DM/rd).
        log_measure = 2 * np.log(latent_angle).sum(axis=1)
    assert np.all(latent_angle > 0)
    wy = independent_y @ whitening.T
    wx = whitening @ columns
    normal_matrix = wx.transpose(0, 2, 1) @ wx
    score = wx.transpose(0, 2, 1) @ wy[..., None]
    rhs = np.concatenate((score, np.broadcast_to(np.eye(4)[:, 0][None, :, None], score.shape)), axis=2)
    solved = np.linalg.solve(normal_matrix, rhs)
    coeff = solved[:, :, 0]
    error = np.sqrt(solved[:, 0, 1])
    np.testing.assert_allclose(coeff[0], np.linalg.lstsq(wx[0], wy[0], rcond=None)[0], atol=1e-9)
    residual = wy - (wx @ coeff[..., None])[..., 0]
    log_determinant = np.linalg.slogdet(normal_matrix)[1]
    log_weights = log_measure - (np.sum(residual**2, axis=1) + log_determinant) / 2
    return coeff[:, 0], error, log_weights


def quantiles(means, std, log_weights):
    weights = softmax(log_weights)
    def cumulative(value):
        return weights @ ndtr((value - means) / std)
    result = np.array([brentq(lambda x: cumulative(x) - prob, -10., 10., xtol=1e-10)
                       for prob in (0.16, 0.5, 0.84)])
    return result, float(1 / (weights @ weights))


def fit(native, covariance, redshifts, likelihood):
    results = []
    for seed in SEEDS:
        draws = qmc.Sobol(len(redshifts), scramble=True, seed=seed).random_base2(max(POWERS))
        normal = ndtri(ndtr(-6.) + draws * (ndtr(6.) - ndtr(-6.)))
        evaluated = [evaluations(native, covariance, redshifts, part, likelihood)
                     for part in np.array_split(normal, 8)]
        means, std, log_weights = [np.concatenate(v) for v in zip(*evaluated)]
        results.append([(p, *quantiles(means[:2**p], std[:2**p], log_weights[:2**p])) for p in POWERS])
    high = np.array([row[-1][1] for row in results])
    low = np.array([row[0][1] for row in results])
    spread = np.ptp(high, axis=0)
    shift = abs(high.mean(axis=0) - low.mean(axis=0))
    assert np.max(np.maximum(spread, shift)) < 0.005
    return {"c1_p16_median_p84": high.mean(axis=0).tolist(), "replicate_spread": spread.tolist(),
            "resolution_change": shift.tolist(), "effective_counts": [r[-1][2] for r in results]}


def expansion(z, matter, shape):
    h = 0.7
    scale = 1 / (1 + z)
    radiation = 3.0337e-5 / h**2
    masses = np.array([0.0087, 0.0501])
    n = 1.8367
    transition = 5.28e-4 / masses
    nu = masses / (93.14 * h**2)
    nu_evolution = ((scale[..., None]**n + transition**n) / (1 + transition**n))**(1 / n)
    w0, wa = shape
    dark = (1 - matter - radiation - nu.sum()) * (1 + z)**(3 * (1 + w0 + wa)) * np.exp(-3 * wa * z / (1 + z))
    return np.sqrt(dark + matter / scale**3 + (radiation + nu_evolution @ nu) / scale**4)


def distance(z, matter, shape, order=48):
    nodes, weights = roots_legendre(order)
    log_end = np.log1p(z)
    grid = np.expm1(log_end[..., None] * (nodes + 1) / 2)
    return log_end / 2 * ((1 + grid) / expansion(grid, matter, shape) @ weights)


def anchor(matter, shape):
    return float(0.010410 * distance(np.array(1090.), matter, shape) + 3.36e-4 / np.sqrt(matter))


def gr_curve(matter, count):
    shape = (-1., 0.)
    ruler = anchor(matter, shape)
    test_z = np.array([0.51, 1.48, 2.33, 1090.])
    direct = [quad(lambda zz: 1 / expansion(np.array(zz), matter, shape), 0, z, epsabs=1e-11)[0]
              for z in test_z]
    np.testing.assert_allclose(distance(test_z, matter, shape), direct, rtol=1e-9)
    x = np.linspace(0.025, 0.1, count)
    z = np.array([brentq(lambda yy: distance(np.array(yy), matter, shape) - ruler / xx,
                         0.01, 4.) for xx in x])
    y = ruler * expansion(z, matter, shape) / z
    coeff = np.linalg.lstsq(design(x), y, rcond=None)[0]
    low_z = np.array(1e-6)
    assert abs(float(expansion(low_z, matter, shape) * distance(low_z, matter, shape) / low_z) - 1) < 1e-6
    return {"coefficients": (coeff * [1., .05, .05**2, .05**3]).tolist(),
            "max_curve_absolute_residual": float(np.max(abs(design(x) @ coeff - y))),
            "rd_H0_over_c": ruler}


def background_score(redshifts, data, covariance, shape):
    chol = np.linalg.cholesky(covariance)
    def chi(matter):
        ruler = anchor(matter, shape)
        predicted = np.concatenate((distance(redshifts, matter, shape) / ruler,
                                    1 / (expansion(redshifts, matter, shape) * ruler)))
        white = np.linalg.solve(chol, data - predicted)
        return white @ white
    result = minimize_scalar(chi, bounds=(.25, .35), method="bounded", options={"xatol": 1e-11})
    assert result.success
    at_best = min((result.fun, result.x), (chi(.25), .25), (chi(.35), .35))
    return {"chi2": float(at_best[0]), "Omega_m": float(at_best[1])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    redshifts, (updated, cov), (original, original_cov) = read_data()
    count = len(redshifts)
    fits = {"updated_phase": fit(updated, cov, redshifts, "phase"),
            "native_transverse_sensitivity": fit(updated, cov, redshifts, "native"),
            "original_lya": fit(original, original_cov, redshifts, "phase"),
            "diagonal": fit(updated, np.diag(cov.diagonal()), redshifts, "phase")}
    for index, z in enumerate(redshifts):
        keep = np.arange(count) != index
        indices = np.tile(keep, 2)
        fits[f"without_z_{z}"] = fit(updated[indices], cov[np.ix_(indices, indices)], redshifts[keep], "phase")
    curves = {}
    for matter in (.25, .2957, .35):
        coarse, fine = gr_curve(matter, 120), gr_curve(matter, 240)
        assert abs(coarse["coefficients"][0] - fine["coefficients"][0]) < 0.001
        curves[str(matter)] = fine
    result = {"source_pins": PINS, "source_lya": "https://arxiv.org/pdf/2607.27410",
              "software": {"numpy": np.__version__, "scipy": scipy.__version__},
              "redshifts": redshifts.tolist(), "updated_distance_pair_ordered": updated.tolist(),
              "updated_distance_covariance": cov.tolist(), "c1_fits": fits,
              "literature_updated_quantiles": REPORTED.tolist(), "LCDM_curves": curves,
              "LCDM_native_score": background_score(redshifts, updated, cov, (-1., 0.)),
              "fixed_CPL_native_score": background_score(redshifts, updated, cov, (-.81, -.71)),
              "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
