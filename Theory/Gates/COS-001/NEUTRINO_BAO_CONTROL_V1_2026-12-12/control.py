"""Evaluate conditional neutrino-mass response against the full DESI DR2 BAO covariance."""

import argparse
import hashlib
from importlib.metadata import version
import json
from pathlib import Path

import camb
import numpy as np
from scipy.integrate import quad
from scipy.linalg import solve_triangular


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
INPUTS = json.loads((PACKAGE / "inputs.json").read_bytes())
FAMILIES = ("LambdaCDM", "PEDE", "MEDE", "CPL")
C_KM_S = 299792.458


def checked_data():
    paths = {ROOT / name: digest for name, digest in INPUTS["scientific_source_pins"].items()}
    paths.update({PACKAGE / "data" / name: digest for name, digest in INPUTS["bao_digests"].items()})
    for path, digest in paths.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, path
    base = PACKAGE / "data/desi_gaussian_bao_ALL_GCcomb_"
    source = np.loadtxt(str(base) + "mean.txt", dtype=str, skiprows=1)
    covariance = np.loadtxt(str(base) + "cov.txt")
    z, observed = source[:, :2].astype(float).T
    kinds = source[:, 2]
    assert covariance.shape == (13, 13) and np.array_equal(covariance, covariance.T)
    assert set(kinds) == {"DV_over_rs", "DM_over_rs", "DH_over_rs"}
    return z, kinds, observed, covariance


def late_history(family, a):
    x = -np.log10(a)
    if family == "PEDE":
        w = -1-(1+np.tanh(x))/(3*np.log(10))
        # exp form avoids cancellation against 1 at very high redshift.
        density = 2/(1+np.exp(2*x))
    elif family == "MEDE":
        delta, zt = (INPUTS["mede"][key] for key in ("delta", "zt"))
        offset = -np.log10(1+zt)
        w = -1-delta*np.tanh(x+offset)
        density = (np.cosh(x+offset)/np.cosh(offset))**(-3*delta*np.log(10))
    elif family == "CPL":
        w0, wa = (INPUTS["cpl"][key] for key in ("w0", "wa"))
        w = w0+wa*(1-a)
        density = a**(-3*(1+w0+wa))*np.exp(3*wa*(a-1))
    else:
        assert family == "LambdaCDM"
        w, density = np.full_like(a, -1), np.ones_like(a)
    return w, density


def background(family, mass, steps, boost):
    params = camb.CAMBparams()
    if family in ("MEDE", "PEDE"):
        a = np.geomspace(1e-8, 1, steps)
        params.set_dark_energy_w_a(a, late_history(family, a)[0], dark_energy_model="ppf")
    elif family == "CPL":
        params.set_dark_energy(w=INPUTS["cpl"]["w0"], wa=INPUTS["cpl"]["wa"], dark_energy_model="ppf")
    params.set_accuracy(AccuracyBoost=boost)
    params.set_cosmology(thetastar=INPUTS["theta_star_100"]/100, ombh2=INPUTS["ombh2"],
                         omch2=INPUTS["ombch2"]-INPUTS["ombh2"], nnu=INPUTS["nnu"],
                         TCMB=INPUTS["TCMB"], tau=INPUTS["tau"], mnu=mass,
                         num_massive_neutrinos=3, neutrino_hierarchy="degenerate")
    return params, camb.get_background(params)


def evaluate(family, mass, settings, measurements, chol):
    z, kinds, observed, covariance = measurements
    params, result = background(family, mass, *settings)
    derived = result.get_derived_params()
    drag = derived["rdrag"]
    dm = result.comoving_radial_distance(z)
    dh = C_KM_S / result.hubble_parameter(z)
    dv = np.cbrt(z * dm**2 * dh)
    model = np.select([kinds == "DM_over_rs", kinds == "DH_over_rs"], [dm, dh], default=dv) / drag
    independently_integrated = np.array([quad(lambda zp: C_KM_S / result.hubble_parameter(zp),
                                               0, target, epsabs=1e-8)[0] for target in z])
    a = np.concatenate((1/(1+z), [0.1, 0.01, 1/1101]))
    rho, _ = result.get_dark_energy_rho_w(a)
    residual = model - observed
    white = solve_triangular(chol, residual, lower=True)
    chisq = float(white @ white)
    return {"H0_km_s_Mpc": params.H0, "theta_star_100": derived["thetastar"], "r_drag_Mpc": drag,
            "mass_eV": mass, "chi2_bao": chisq, "prediction": model.tolist(), "residual": residual.tolist(),
            "distance_relative_error": float(np.max(np.abs(dm/independently_integrated-1))),
            "rho_de_relative_error": float(np.max(np.abs(rho/late_history(family, a)[1]-1))),
            "chi2_solve_error": abs(chisq - float(residual @ np.linalg.solve(covariance, residual)))}


def run():
    measurements = checked_data()
    z, kinds, observed, covariance = measurements
    chol = np.linalg.cholesky(covariance)
    results = {}
    checks = {}
    for label, settings in INPUTS["resolution"].items():
        models = {}
        for family in FAMILIES:
            series = [evaluate(family, mass, settings, measurements, chol) for mass in INPUTS["masses_eV"]]
            for result in series:
                tag = f"{label}/{family}/{result['mass_eV']:.3f}"
                result["chi2_delta_vs_0p06"] = result["chi2_bao"] - series[0]["chi2_bao"]
                checks[tag + "/angle"] = abs(result["theta_star_100"] - INPUTS["theta_star_100"]) < 2e-5
                checks[tag + "/distance"] = result["distance_relative_error"] < 2e-5
                checks[tag + "/density"] = result["rho_de_relative_error"] < 2e-5
                checks[tag + "/score"] = result["chi2_solve_error"] < 1e-10
            models[family] = series
        for series in models.values():
            for point, reference in zip(series, models["LambdaCDM"], strict=True):
                point["chi2_delta_vs_same_mass_LCDM"] = point["chi2_bao"] - reference["chi2_bao"]
        results[label] = models
    for family in FAMILIES:
        for standard, higher in zip(results["standard"][family], results["higher"][family], strict=True):
            tag = f"{family}/{standard['mass_eV']:.3f}/resolution"
            checks[tag] = abs(standard["chi2_bao"] - higher["chi2_bao"]) < 0.05
    return {"validation": "PASS_MATCHED_BAO_CONTROL" if all(checks.values()) else "CONTROL_DISCREPANCY",
            "versions": {name: version(name) for name in ("camb", "numpy", "scipy")},
            "data": {"z": z.tolist(), "quantity": kinds.tolist(), "observed": observed.tolist()},
            "checks": checks, "results": results, "physics_pass": False,
            "gate_effect": "NONE", "Rule9_cleared": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    receipt = run()
    raw = json.dumps(receipt, indent=2, allow_nan=False) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(raw)
    print(receipt["validation"], sum(receipt["checks"].values()), len(receipt["checks"]))
