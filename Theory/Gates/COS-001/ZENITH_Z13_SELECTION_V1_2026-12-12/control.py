"""Reconstruct published ZENITH-z13 summaries and conditional count scenarios."""

import argparse
import hashlib
from importlib.metadata import version
import itertools
import json
from pathlib import Path

from astropy import units as u
from astropy.cosmology import FlatLambdaCDM, Planck18
import numpy as np
from scipy.integrate import quad


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
INPUTS = json.loads((PACKAGE / "inputs.json").read_bytes())
OBS = INPUTS["observation"]


def luminosity(magnitude):
    return 4*np.pi*(10*u.pc).to_value(u.cm)**2 * 10**(-0.4*(magnitude+48.6))


def source_control():
    z, z_lo, z_hi = OBS["z_spec"]
    theta, theta_lo, theta_hi = OBS["circular_radius_arcsec"]
    distance = Planck18.angular_diameter_distance(z).to_value(u.pc)
    radius = distance*(theta*u.arcsec).to_value(u.rad)
    break_snr = {label: (red[0]-blue[0])/np.hypot(red[1],blue[1])
                 for label, (red, blue, _) in OBS["flux_averages_nJy"].items()}
    visit_a, visit_b = [OBS["flux_averages_nJy"][name][0] for name in ("visit_8","visit_17")]
    ratio = visit_a[0]/visit_b[0]
    ratio_sd = ratio*np.hypot(visit_a[1]/visit_a[0], visit_b[1]/visit_b[0])
    red_difference = (visit_b[0]-visit_a[0])/np.hypot(visit_a[1], visit_b[1])
    magnitude = OBS["M_UV"][0]
    lum = luminosity(magnitude)
    observed_uv_wavelength = 0.15*(1+z)
    pivots, flux, errors = np.array(list(OBS["photometry_redward_nJy"].values())).T
    model_shape = (pivots/observed_uv_wavelength)**(OBS["beta"][0]+2)
    weights = 1/errors**2
    uv_njy = (weights*model_shape)@flux / (weights @ model_shape**2)
    uv_error = 1/np.sqrt(weights @ model_shape**2)
    photo_m = -2.5*np.log10(uv_njy*1e-32)-48.6
    photo_absolute = photo_m-Planck18.distmod(z).value+2.5*np.log10(1+z)
    absolute_inverse = -2.5*np.log10(lum/(4*np.pi*(10*u.pc).to_value(u.cm)**2))-48.6
    return {"break_snr": {name: float(x) for name, x in break_snr.items()},
            "visit_8_to_17_flux_ratio": float(ratio), "visit_ratio_delta_method_sd": float(ratio_sd),
            "common_flux_discrepancy_sigma": float(red_difference), "common_flux_chi2_1dof": float(red_difference**2),
            "z_phot_minus_spec": OBS["z_phot"][0]-z,
            "ly_alpha_break_microns": [0.121567*(1+zi) for zi in (z-z_lo,z,z+z_hi)],
            "Halpha_microns": 0.65628*(1+z), "radius_pc": float(radius),
            "radius_pc_at_angle_endpoints_fixed_z": [float(radius*(theta-theta_lo)/theta),float(radius*(theta+theta_hi)/theta)],
            "Lnu_erg_s_Hz": float(lum), "mean_within_Re_Lnu_erg_s_Hz_kpc2": float(lum/(2*np.pi*(radius/1000)**2)),
            "red_band_uv_pivot_nJy": float(uv_njy), "red_band_uv_pivot_sd_nJy": float(uv_error),
            "red_band_M_UV": float(photo_absolute), "red_band_minus_reported_M_UV": float(photo_absolute-magnitude),
            "AB_roundtrip_abs_error": float(abs(absolute_inverse-magnitude))}


def phi(family, m, lf):
    x = 10**(0.4*(lf["M_star"]-m))
    if family == "DPL":
        return lf["phi_star"]/(x**(-lf["alpha"]-1)+x**(-lf["beta"]-1))
    assert family == "Schechter"
    return np.log(10)*0.4*lf["phi_star"] * x**(lf["alpha"]+1) * np.exp(-x)


def nonzero_probability(mean, scatter):
    if scatter == 0:
        return float(-np.expm1(-mean))
    return float(-np.expm1(-np.log1p(mean*scatter**2)/scatter**2))


def count_control():
    box = INPUTS["conditional_box"]
    cosmo = FlatLambdaCDM(H0=70, Om0=0.3)
    solid_angle = (box["area_deg2"]*u.deg**2).to_value(u.sr)
    z1,z2 = box["redshift"]
    volume = solid_angle*quad(lambda z: cosmo.differential_comoving_volume(z).value,z1,z2,epsrel=1e-11)[0]
    chi1,chi2 = cosmo.comoving_distance([z1,z2]).value
    independent = solid_angle*(chi2**3-chi1**3)/3
    families = {}
    for family, lf in INPUTS["uvlf"].items():
        log_density = np.log10(quad(lambda m: phi(family,m,lf)*luminosity(m), -40,-17,epsrel=1e-11)[0])
        density = quad(lambda m: phi(family,m,lf), *box["M_UV"], epsabs=1e-15)[0]
        parent_mean = density*volume
        scenarios = []
        axes = (box["photometric_acceptance"],box["spectroscopic_acceptance"],box["fractional_field_scatter"])
        for cphot, cspec, scatter in itertools.product(*axes):
            mean = parent_mean*cphot*cspec
            scenarios.append({"photometric_acceptance": cphot, "spectroscopic_acceptance": cspec,
                              "fractional_field_scatter": scatter, "mean": float(mean),
                              "p_at_least_one": nonzero_probability(mean,scatter)})
        families[family] = {"rho_UV_log10_integrated": float(log_density),
                            "rho_UV_log10_difference": float(log_density-lf["rho_UV_log10"]),
                            "box_number_density_Mpc_inverse3": float(density), "box_parent_mean": float(parent_mean),
                            "conditional_scenarios": scenarios}
    return {"box_volume_Mpc3": float(volume), "volume_relative_error": float(abs(volume/independent-1)),
            "families": families}


def run():
    for name, digest in INPUTS["scientific_source_pins"].items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == digest, name
    source = source_control()
    counts = count_control()
    checks = {"radius": abs(source["radius_pc"]-OBS["circular_radius_pc"][0]) < 3,
              "AB_roundtrip": source["AB_roundtrip_abs_error"] < 1e-9,
              "volume": counts["volume_relative_error"] < 1e-9}
    for label, result in source["break_snr"].items():
        checks[label+"/break"] = abs(result-OBS["flux_averages_nJy"][label][2]) < 0.08
    for family, result in counts["families"].items():
        checks[family+"/rho_UV"] = abs(result["rho_UV_log10_difference"]) < 0.08
    return {"validation": "PASS_ZENITH_SOURCE_CONTROL" if all(checks.values()) else "CONTROL_DISCREPANCY",
            "checks": checks, "source": source, "conditional_counts": counts,
            "versions": {name: version(name) for name in ("numpy","scipy","astropy")},
            "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run()
    raw = json.dumps(result, indent=2, allow_nan=False)+"\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(raw)
    print(result["validation"], sum(result["checks"].values()), len(result["checks"]))
