"""Evaluate conditional gas residuals and offsets for O19 and O28."""

import argparse
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import ndtr, roots_hermitenorm
from scipy.stats import norm


INPUT_SHA256 = "31e183c783987cddcc2f8de70b1eef4f51696d48e17230dd33de526ae4506114"


def expansion(z):
    return np.sqrt(0.3 * (1 + z)**3 + 0.7)


def separation(first, second, angular_distance_mpc, radius_kpc):
    ra1, dec1 = np.deg2rad(first)
    ra2, dec2 = np.deg2rad(second)
    angle = 2 * np.arcsin(np.sqrt(np.sin((dec2 - dec1) / 2)**2
                                  + np.cos(dec1) * np.cos(dec2) * np.sin((ra2 - ra1) / 2)**2))
    tangent = np.hypot((ra2 - ra1) * np.cos((dec1 + dec2) / 2), dec2 - dec1)
    np.testing.assert_allclose(angle, tangent, rtol=1e-7, atol=1e-12)
    kpc = angle * angular_distance_mpc * 1e3
    return {"arcsec": float(np.rad2deg(angle) * 3600), "kpc": float(kpc),
            "over_r500": float(kpc / radius_kpc)}


def offsets(cluster):
    z = cluster["z"]
    angular_distance_mpc = 299792.458 / 70 / (1 + z) * quad(lambda x: 1 / expansion(x), 0, z)[0]
    radius = cluster["r500_kpc"]
    peak, lens, galaxy = [cluster[k] for k in ("xray_peak_deg", "lensing_deg", "galaxy_barycentre_deg")]
    expected_radius = 1e3 * (4.30091e-9 * 10**cluster["log10_M500"]
                             / (250 * (70 * expansion(z))**2))**(1 / 3)
    assert abs(expected_radius / radius - 1) < 0.02
    return {"xray_lensing": separation(peak, lens, angular_distance_mpc, radius),
            "xray_galaxy": separation(peak, galaxy, angular_distance_mpc, radius),
            "lensing_galaxy": separation(lens, galaxy, angular_distance_mpc, radius),
            "r500_from_rounded_mass_kpc": float(expected_radius)}


def correlated_covariance(std, rho):
    correlation = np.array([[1., rho], [rho, 1.]])
    return np.outer(std, std) * correlation


def xray(cluster, relation, intrinsic_scale, lensing_scatter, prior_slope, xray_error_rho):
    e = expansion(cluster["z"])
    slopes = np.array([relation["L_slope"], relation["T_slope"]])
    log_l, log_t = np.log([cluster["L500_in_1e43_erg_s"] / (10 * e),
                           cluster["T500_core_excised_keV"]])
    scatter = relation["ln_lensing_mass_intrinsic_sigma"] if lensing_scatter else 0
    mass_variance = (cluster["M500_error_dex"] * np.log(10))**2 + scatter**2
    mass_mean = (cluster["log10_M500"] - 15) * np.log(10) - prior_slope * mass_variance
    reference = np.array([relation["ln_L_intercept"], relation["ln_T_intercept"]])
    reference += slopes * (np.log(e) + mass_mean)
    residual = np.array([log_l, log_t]) - reference
    mass_cov = mass_variance * np.outer(slopes, slopes)
    intrinsic = correlated_covariance(
        intrinsic_scale * np.array([relation["ln_L_intrinsic_sigma"],
                                    relation["ln_T_intrinsic_sigma"]]),
        relation["intrinsic_L_T_correlation"],
    )
    measurement = correlated_covariance(
        [cluster["L500_error_in_1e43_erg_s"] / cluster["L500_in_1e43_erg_s"],
         np.mean(cluster["T500_lower_upper_keV"]) / cluster["T500_core_excised_keV"]],
        xray_error_rho,
    )
    covariance = mass_cov + intrinsic + measurement
    marginal = residual / np.sqrt(np.diag(covariance))
    conditional_variance = covariance[1, 1] - covariance[0, 1]**2 / covariance[0, 0]
    conditional_mean_shift = covariance[1, 0] / covariance[0, 0] * residual[0]
    cold_given_luminosity = (residual[1] - conditional_mean_shift) / np.sqrt(conditional_variance)
    whitened = np.linalg.solve(np.linalg.cholesky(covariance), residual)
    np.testing.assert_allclose(whitened, [marginal[0], cold_given_luminosity], atol=1e-12)
    mahalanobis = whitened @ whitened
    np.testing.assert_allclose(mahalanobis, residual @ np.linalg.solve(covariance, residual), atol=1e-12)
    return {"conditional_inputs": {"intrinsic_scale": intrinsic_scale,
                                  "extra_lensing_scatter": lensing_scatter,
                                  "ln_mass_prior_slope": prior_slope,
                                  "measurement_LT_correlation": xray_error_rho},
            "median_Lref_in_1e43_erg_s": float(np.exp(reference[0]) * 10 * e),
            "median_Tref_keV": float(np.exp(reference[1])),
            "median_Tref_given_observed_L_keV": float(np.exp(reference[1] + conditional_mean_shift)),
            "ln_LT_residuals": residual.tolist(), "ln_LT_covariance": covariance.tolist(),
            "marginal_L_T_standardized": marginal.tolist(),
            "temperature_standardized_given_L": float(cold_given_luminosity),
            "joint_squared_distance": float(mahalanobis)}


def pressure_pair(first, second, mass_correlation):
    exponent = 5 / 3
    log_factor = (exponent * (first["log10_M200"] - second["log10_M200"]) * np.log(10)
                  + 2 / 3 * np.log(expansion(first["z"]) / expansion(second["z"])))
    a, b = first["M200_error_dex"], second["M200_error_dex"]
    log_factor_sigma = exponent * np.log(10) * np.sqrt(a*a + b*b - 2 * mass_correlation * a * b)
    first_y, second_y = [10**row["log10_Y200_Mpc2"] * 1e6 for row in (first, second)]
    first_sigma, second_sigma = [row["Y200_error_in_1e_6_Mpc2"] for row in (first, second)]
    factor_central = np.exp(log_factor)

    def sign_probability(standard_mass):
        factor = np.exp(log_factor + log_factor_sigma * standard_mass)
        return ndtr((factor * second_y - first_y) / np.hypot(first_sigma, factor * second_sigma))

    nodes, weights = roots_hermitenorm(64)
    gauss = weights @ sign_probability(nodes) / np.sqrt(2 * np.pi)
    adaptive = quad(lambda x: norm.pdf(x) * sign_probability(x), -12, 12, epsabs=1e-12)[0]
    np.testing.assert_allclose(gauss, adaptive, atol=1e-10)
    return {"assumed_between_mass_correlation": mass_correlation,
            "observed_Y200_in_1e_6_Mpc2": [first_y, second_y],
            "negative_Y200_probability_per_cluster": [float(ndtr(-first_y / first_sigma)),
                                                        float(ndtr(-second_y / second_sigma))],
            "expected_Y200_ratio_at_central_masses": float(factor_central),
            "observed_Y200_ratio_at_central_values": first_y / second_y,
            "O19_minus_scaled_O28_Y200_in_1e_6_Mpc2": float(first_y - factor_central * second_y),
            "conditional_probability_difference_negative": float(gauss),
            "quadrature_delta": float(abs(adaptive - gauss))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    raw = Path(__file__).with_name("inputs.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == INPUT_SHA256
    inputs = json.loads(raw)
    clusters = inputs["clusters"]
    relation = inputs["WtG_fixed_cosmology"]
    rows = {}
    for name, cluster in clusters.items():
        cases = [xray(cluster, relation, scale, lensing, slope, rho)
                 for scale, lensing, slope, rho in itertools.product(
                     (1., 2.), (False, True), (0., 2., 4.), (0., -0.5, 0.5))]
        rows[name] = {"baseline": cases[0], "sensitivity_grid": cases, "offsets": offsets(cluster)}
    payload = {"input_sha256": INPUT_SHA256, "numpy": np.__version__, "scipy": scipy.__version__,
               "xray_comparison": rows,
               "SZ_pair_diagnostic": [pressure_pair(clusters["O19"], clusters["O28"], rho)
                                       for rho in (0., -0.5, 0.5)],
               "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(json.dumps(payload, indent=2) + "\n")


if __name__ == "__main__":
    main()
