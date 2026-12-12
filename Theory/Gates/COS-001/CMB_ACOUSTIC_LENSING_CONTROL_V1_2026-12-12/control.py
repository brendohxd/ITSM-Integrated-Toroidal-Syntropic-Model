"""Test acoustic compression against independently varied CMB lensing spectra."""

import argparse
import hashlib
from importlib.metadata import version
import json
from pathlib import Path

import camb
import numpy as np


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
INPUTS = json.loads((PACKAGE / "inputs.json").read_bytes())
MEAN = np.array(INPUTS["prior"]["mean"])
COVARIANCE = INPUTS["prior"]["covariance_scale"] * np.array(INPUTS["prior"]["covariance"])
PRIMARY = slice(100, 1501)
LOW_TT = slice(2, 31)
LENS = slice(40, 401)


def gaussian(coords, mean, covariance):
    residual = coords - mean
    chol = np.linalg.cholesky(covariance)
    whitened = np.linalg.solve(chol, residual)
    chi2 = float(whitened @ whitened)
    logpdf = -0.5 * (chi2 + mean.size * np.log(2 * np.pi) + 2 * np.log(chol.diagonal()).sum())
    return chi2, float(logpdf)


def acoustic_score(coords):
    chi2, logpdf = gaussian(coords, MEAN, COVARIANCE)
    delta = coords - MEAN
    direct_chi2 = float(delta @ np.linalg.solve(COVARIANCE, delta))
    transform = np.diag([0.01, 1.0, 1.0])
    radians_chi2, radians_logpdf = gaussian(transform @ coords, transform @ MEAN,
                                             transform @ COVARIANCE @ transform.T)
    return {"coords": coords.tolist(), "chi2": chi2, "logpdf": logpdf,
            "direct_chi2_error": abs(chi2 - direct_chi2),
            "radians_chi2_error": abs(chi2 - radians_chi2),
            "radians_logpdf_jacobian_error": float(abs(radians_logpdf + np.log(0.01) - logpdf))}


def model(w, lmax, boost, lens_accuracy):
    params = camb.CAMBparams()
    params.set_dark_energy(w=w, wa=0.0, dark_energy_model="ppf")
    fixed = INPUTS["fixed"]
    params.set_cosmology(thetastar=MEAN[0]/100, ombh2=MEAN[1], omch2=MEAN[2]-MEAN[1],
                         nnu=fixed["nnu"], mnu=fixed["mnu_ev"], num_massive_neutrinos=1,
                         tau=fixed["tau"], TCMB=fixed["TCMB"])
    params.InitPower.set_params(As=fixed["As"], ns=fixed["ns"], pivot_scalar=0.05)
    params.set_for_lmax(lmax, lens_potential_accuracy=lens_accuracy)
    params.NonLinear = camb.model.NonLinear_none
    params.set_accuracy(AccuracyBoost=boost, lSampleBoost=boost, lAccuracyBoost=boost)
    result = camb.get_results(params)
    derived = result.get_derived_params()
    zstar = derived["zstar"]
    distance = result.angular_diameter_distance(zstar) * (1 + zstar)
    score = acoustic_score(np.array([derived["thetastar"], params.ombh2, params.ombh2+params.omch2]))
    summary = {"w": w, "H0_km_s_Mpc": params.H0, "z_star": zstar, "r_star_Mpc": derived["rstar"],
               "D_M_star_Mpc": distance, "theta_star_100_ratio": 100 * derived["rstar"] / distance,
               "acoustic": score, "recombination": type(params.Recomb).__name__}
    return result, summary


def fractional_rms(values, reference):
    return np.sqrt(np.mean((values/reference-1)**2, axis=0))


def run_resolution(settings):
    models = {name: model(w, *settings) for name, w in INPUTS["fixtures"].items()}
    reference = models["LambdaCDM"][0]
    fixed_kernel = reference.get_lens_potential_cls()[:, 0]
    native_ref = reference.get_lensed_scalar_cls(lmax=1500)
    unlensed_ref = reference.get_unlensed_scalar_cls(lmax=1500)
    ref_remap = reference.get_lensed_cls_with_spectrum(fixed_kernel, lmax=1500)
    spectra = {}
    for name, (result, summary) in models.items():
        unlensed = result.get_unlensed_scalar_cls(lmax=1500)
        native = result.get_lensed_scalar_cls(lmax=1500)
        remap = result.get_lensed_cls_with_spectrum(fixed_kernel, lmax=1500)
        pp = result.get_lens_potential_cls(lmax=400)[:, 0]
        spectra[name] = {
            **summary,
            "pp_rms": float(fractional_rms(pp[LENS], fixed_kernel[LENS])),
            "tt_ee_rms_unlensed": fractional_rms(unlensed[PRIMARY, :2], unlensed_ref[PRIMARY, :2]).tolist(),
            "tt_ee_rms_native_lensed": fractional_rms(native[PRIMARY, :2], native_ref[PRIMARY, :2]).tolist(),
            "tt_ee_rms_fixed_kernel": fractional_rms(remap[PRIMARY, :2], ref_remap[PRIMARY, :2]).tolist(),
            "low_ell_tt_rms_unlensed": float(fractional_rms(unlensed[LOW_TT, 0], unlensed_ref[LOW_TT, 0])),
            "pp_ratio_samples": {str(ell): float(pp[ell]/fixed_kernel[ell]) for ell in (40, 100, 200, 400)},
        }
    return {"models": spectra,
            "native_self_remapping_rms": fractional_rms(ref_remap[PRIMARY, :2], native_ref[PRIMARY, :2]).tolist()}


def run():
    for name, digest in INPUTS["scientific_source_pins"].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    resolution = {name: run_resolution(settings) for name, settings in INPUTS["resolution"].items()}
    checks = {}
    for label, run_result in resolution.items():
        checks[f"{label}/native-self-remapping"] = max(run_result["native_self_remapping_rms"]) < 1e-6
        for name, result in run_result["models"].items():
            prefix = f"{label}/{name}"
            score = result["acoustic"]
            checks[f"{prefix}/angle-match"] = abs(score["coords"][0] - MEAN[0]) < 2e-5
            checks[f"{prefix}/distance-angle"] = abs(result["theta_star_100_ratio"] - score["coords"][0]) < 2e-5
            for key, error in score.items():
                if key.endswith("_error"):
                    checks[f"{prefix}/{key}"] = error < 1e-10
            if name != "LambdaCDM":
                checks[f"{prefix}/held-out-pp"] = result["pp_rms"] > 0.02
                checks[f"{prefix}/matched-kernel"] = max(result["tt_ee_rms_fixed_kernel"]) < 0.005
    for name in ("w_minus_0p8", "w_minus_1p2"):
        base, higher = (resolution[label]["models"][name] for label in ("standard", "higher"))
        checks[f"{name}/pp-resolution"] = abs(base["pp_rms"] - higher["pp_rms"]) < 0.01
        tt_ee_delta = np.asarray(base["tt_ee_rms_fixed_kernel"]) - higher["tt_ee_rms_fixed_kernel"]
        checks[f"{name}/tt-ee-resolution"] = float(np.max(np.abs(tt_ee_delta))) < 0.002
    # Off-center data exercise correlated directions, unlike the angle-matched fixtures.
    displaced = acoustic_score(MEAN + np.sqrt(COVARIANCE.diagonal()) * np.array([0.5, -1.0, 1.5]))
    checks["off-center/covariance-and-unit-controls"] = all(
        error < 1e-10 for key, error in displaced.items() if key.endswith("_error")
    )
    return {"validation": "PASS_ACOUSTIC_LENSING_CONTROL" if all(checks.values()) else "CONTROL_DISCREPANCY",
            "versions": {name: version(name) for name in ("camb", "numpy", "scipy")},
            "checks": {name: bool(passed) for name, passed in checks.items()},
            "results": resolution, "off_center": displaced,
            "physics_pass": False, "Rule9_cleared": False, "gate_effect": "NONE"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    evidence = run()
    raw = json.dumps(evidence, indent=2, allow_nan=False) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(raw)
    print(evidence["validation"], sum(evidence["checks"].values()), len(evidence["checks"]))
