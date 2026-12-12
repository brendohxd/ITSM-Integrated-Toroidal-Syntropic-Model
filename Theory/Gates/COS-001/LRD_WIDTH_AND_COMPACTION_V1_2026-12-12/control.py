"""Independently replay LRD catalogue regression and published mechanism controls."""

import argparse
import csv
import hashlib
from importlib.metadata import version
import json
from pathlib import Path

from astropy import constants as const
import numpy as np
from scipy.integrate import cumulative_trapezoid, quad, trapezoid
from scipy.optimize import brentq
from scipy.stats import norm


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
INPUTS = json.loads((PACKAGE / "inputs.json").read_bytes())
ENVELOPE = INPUTS["envelope"]


def load_catalog(directory):
    pins = {ROOT / name: sha for name, sha in INPUTS["scientific_source_pins"].items()}
    pins.update({directory / name: sha for name, (_, sha) in INPUTS["data"].items()})
    for path, sha in pins.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == sha, path
    with (directory / "Table1_full_44.csv").open(encoding="utf-8",newline="") as stream:
        rows = list(csv.DictReader(stream))
    by_name = {row["name"]: row for row in rows}
    data = json.loads((directory / "regression_inputs.json").read_bytes())["single_gaussian"]
    assert len(data) == len(by_name) == len(rows) == 44
    assert len({row["source_id"] for row in data}) == 44
    labels = np.array([row["cls"] for row in data])
    assert set(labels) == {"LRD","non-LRD"}
    cov = np.asarray([r["cov"] for r in data])
    for row in data:
        table = by_name[row["source_id"]]
        assert row["cls"] == {"LRD":"LRD","other":"non-LRD"}[table["cls"]]
        np.testing.assert_allclose(
            [row["luminosity_erg_s"],row["width_kms"]],
            [10**float(table["single_gaussian_logL_erg_s"]),float(table["single_gaussian_width_kms"])],
            rtol=1e-12,atol=0)
        np.testing.assert_allclose(np.ravel(row["cov"]),
            [float(table[f"single_gaussian_cov_{k}_dex2"]) for k in ("LL","LW","WL","WW")],
            rtol=0,atol=1e-14)
    np.testing.assert_allclose(cov,cov.transpose(0,2,1),rtol=0,atol=1e-14)
    assert np.all(np.linalg.eigvalsh(cov) > 0)
    return data, labels, cov


def likelihood_row(x, y, cov, b, scatter, floor):
    variance = scatter[:,None]**2 + floor**2 + cov[:,1,1]+b*b*cov[:,0,0]-2*b*cov[:,0,1]
    weights = 1/variance
    intercept = np.sum(weights*(y-b*x),axis=1)/weights.sum(axis=1)
    residual = y-b*x-intercept[:,None]
    loglike = -0.5*np.sum(residual**2*weights+np.log(2*np.pi*variance),axis=1)
    marginal = loglike+0.5*np.log(2*np.pi/weights.sum(axis=1))
    return loglike, marginal, intercept


def quantiles(grid, density):
    cdf = np.r_[0,cumulative_trapezoid(density,grid)]
    return np.interp([0.16,0.5,0.84,0.95],cdf/cdf[-1],grid).tolist()


def fit(x, y, cov, floor, resolution):
    slopes = np.linspace(-1,1,resolution)
    scatters = np.linspace(0,0.6,resolution)
    profile,marginal,intercept = [np.stack(a) for a in zip(*[
        likelihood_row(x,y,cov,b,scatters,floor) for b in slopes],strict=True)]
    weights = np.exp(marginal-marginal.max())
    slope_q = quantiles(slopes,trapezoid(weights,x=scatters,axis=1))
    scatter_q = quantiles(scatters,trapezoid(weights,x=slopes,axis=0))
    best = np.unravel_index(profile.argmax(),profile.shape)
    fixed = {}
    for name, b in (("constant_width",0.0),("constant_virial_mass",-0.47/2.06)):
        null,_,_ = likelihood_row(x,y,cov,b,scatters,floor)
        fixed[name] = {"slope":b, "profile_delta_minus2logL":float(2*(profile.max()-null.max()))}
    return {"slope_quantiles_16_50_84_95":slope_q,"scatter_quantiles_16_50_84_95":scatter_q,
            "profile_best_intercept":float(intercept[best]),"profile_best_slope":float(slopes[best[0]]),
            "profile_best_scatter":float(scatters[best[1]]),"fixed_slope_controls":fixed}


def half_light(xi_squared, fraction):
    core_sq = xi_squared**2
    linear_term = (2*fraction-1)*(1-core_sq)
    disc = np.sqrt(linear_term**2+4*core_sq)
    radius_sq = 2*core_sq/(disc+linear_term) if linear_term >= 0 else (disc-linear_term)/2
    return float(np.sqrt(radius_sq))


def virial_mass(lum, width):
    return 3.7e6*(lum/1e42)**0.47*(width/1000)**2.06


def mechanism_controls(catalog):
    temperatures = np.array(ENVELOPE["electron_temperature_K"])
    speeds = np.sqrt(2*const.k_B.value*temperatures/const.m_e.value)/1000
    coeff = 2*np.log(2)*speeds
    limits = coeff*np.array(ENVELOPE["tau_es"])
    edd_per_msun = (4*np.pi*const.G*const.M_sun*const.m_p*const.c/const.sigma_T).to_value("erg/s")
    objects = []
    for row in catalog:
        if row["cls"] != "LRD":
            continue
        width, lum = row["width_kms"], row["luminosity_erg_s"]
        virial = virial_mass(lum,width)
        mass_range = lum/(edd_per_msun*np.array(ENVELOPE["eta_Halpha"][::-1]))
        objects.append({"source":row["source_id"],"width_km_s":width,
                        "illustrative_band_membership":bool(limits[0] <= width <= limits[1]),
                        "conditional_tau_range":[float(width/coeff[-1]),float(width/coeff[0])],
                        "log10_virial_mass":float(np.log10(virial)),
                        "log10_Eddington_line_mass_range":np.log10(mass_range).tolist()})
    fraction_grid = [0,0.25,0.5,0.75,1.0]
    xi2 = ENVELOPE["xi_squared"]
    sizes = []
    for fc in fraction_grid:
        g = half_light(xi2,fc)
        equation = lambda r: fc*r*r/(r*r+xi2**2)+(1-fc)*r*r/(r*r+1)-0.5
        numeric = brentq(equation,xi2/2,1.1)
        sizes.append({"core_light_fraction":fc,"radius_over_disc_radius":g,"numeric_absolute_error":abs(g-numeric)})
    tail = []
    for fraction in (0.01,0.02,0.03):
        cut = norm.ppf(fraction)
        normal_mean = -norm.pdf(cut)/fraction
        numerical = quad(lambda t:t*norm.pdf(t),-np.inf,cut,epsabs=1e-13)[0]/fraction
        tail.append({"fraction":fraction,"min_mean_log_radius_offset_at_0p20dex":float(0.2*normal_mean),
                     "scatter_needed_for_minus_0p86dex":float(-0.86/normal_mean),
                     "numeric_absolute_error":float(abs(normal_mean-numerical))})
    bic = INPUTS["rosetta_BIC"]
    return {"published_scattering_fwhm_coeff_km_s":coeff.tolist(),"illustrative_scattering_band_km_s":limits.tolist(),
            "Eddington_erg_s_per_Msun_H":edd_per_msun,"per_lrd":objects,"size_controls":sizes,
            "spin_tail":tail,"rosetta_BIC_relative_to_shared_scattering":{name:value-bic["shared_scattering"] for name,value in bic.items()}}


def run(directory):
    catalog, labels, cov = load_catalog(directory)
    x,y = np.array([(d["x"],d["y"]) for d in catalog]).T
    mask = labels == "LRD"
    trim = mask.copy()
    bright = np.flatnonzero(mask)[np.argsort(x[mask])[-3:]]
    trim[bright] = False
    controls = {"formal_lrd":(mask,0),"formal_other":(~mask,0),
                "lrd_repeat_floor":(mask,0.060),"lrd_trim_brightest_three":(trim,0)}
    fits = {label:{res:fit(x[keep],y[keep],cov[keep],floor,res) for res in (401,801)}
            for label,(keep,floor) in controls.items()}
    mechanisms = mechanism_controls(catalog)
    formal = fits["formal_lrd"][801]
    checks = {"cohort":int(mask.sum())==29 and int((~mask).sum())==15,
              "formal-slope":abs(formal["slope_quantiles_16_50_84_95"][1]-0.17)<0.015,
              "formal-scatter":abs(formal["scatter_quantiles_16_50_84_95"][1]-0.054)<0.010,
              "virial-exponent":abs(np.log2(virial_mass(1e42,2000)/virial_mass(1e42,1000))-2.06)<1e-12,
              "plummer-roots":max(r["numeric_absolute_error"] for r in mechanisms["size_controls"])<1e-10,
              "spin-tail-integral":max(r["numeric_absolute_error"] for r in mechanisms["spin_tail"])<1e-10}
    for label, variants in fits.items():
        for param in ("slope_quantiles_16_50_84_95","scatter_quantiles_16_50_84_95"):
            checks[label+"/"+param] = abs(variants[401][param][1]-variants[801][param][1])<0.002
    return {"validation":"PASS_LRD_CONTROLS" if all(checks.values()) else "CONTROL_DISCREPANCY",
            "checks":{name:bool(passed) for name,passed in checks.items()},"fits":fits,
            "trimmed_ids":[catalog[i]["source_id"] for i in bright],
            "mechanism_controls":mechanisms,"versions":{name:version(name) for name in ("numpy","scipy","astropy")},
            "physics_pass":False,"gate_effect":"NONE","Rule9_cleared":False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args = parser.parse_args()
    result = run(args.data)
    raw = json.dumps(result,indent=2,allow_nan=False)+"\n"
    args.output.parent.mkdir(parents=True,exist_ok=True)
    with args.output.open("x",encoding="utf-8",newline="\n") as output:
        output.write(raw)
    print(result["validation"],sum(result["checks"].values()),len(result["checks"]))
