"""Generate and compare two GR Einstein–Boltzmann baselines."""

import argparse
import hashlib
import json
from importlib.metadata import version
from pathlib import Path

import numpy as np
from scipy.integrate import quad


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
H0, OB, OC = 67.66, 0.02242, 0.11933
TCMB, NEFF, YHE = 2.7255, 3.044, 0.245
AS, NS, TAU = np.exp(3.047)*1e-10, 0.9665, 0.0544
Z = np.array([0., 1., 2.])
K = np.geomspace(.01, .2, 16)
BACKGROUND_Z = np.array([0., 0.5, 1., 2., 10., 100., 1000.])
LIGHT = 299792.458


def friedmann(z):
    h = H0 / 100
    photon = 2.47298e-5 * (TCMB/2.7255)**4 / h**2
    radiation = photon * (1 + NEFF*(7/8)*(4/11)**(4/3))
    matter = (OB+OC)/h**2
    return H0 * np.sqrt(radiation*(1+z)**4 + matter*(1+z)**3 + 1-matter-radiation)


def result_payload(hubble, distances, power, sigma8):
    return {"H_km_s_Mpc": np.asarray(hubble).tolist(),
            "comoving_distance_Mpc": np.asarray(distances).tolist(),
            "linear_P_Mpc3": np.asarray(power).tolist(),
            "sigma8": np.asarray(sigma8).tolist()}


def camb_baseline():
    import camb

    params = camb.CAMBparams()
    params.set_cosmology(H0=H0, ombh2=OB, omch2=OC, nnu=NEFF, YHe=YHE, TCMB=TCMB,
                         mnu=0, num_massive_neutrinos=0, tau=TAU)
    params.InitPower.set_params(As=AS, ns=NS, pivot_scalar=0.05)
    params.set_matter_power(redshifts=list(Z[::-1]), kmax=2.0)
    params.WantCls = False
    results = camb.get_results(params)
    spectrum = results.get_matter_power_interpolator(nonlinear=False, hubble_units=False, k_hunit=False)
    result = result_payload(results.hubble_parameter(BACKGROUND_Z),
                            results.comoving_radial_distance(BACKGROUND_Z),
                            spectrum.P(Z, K), results.get_sigma8()[::-1])
    result["r_drag_Mpc"] = results.get_derived_params()["rdrag"]
    result["z_drag"] = results.get_derived_params()["zdrag"]
    result["versions"] = {"camb": version("camb"), "numpy": version("numpy"), "scipy": version("scipy")}
    return result


def max_difference(values, reference):
    return float(np.max(np.abs(np.asarray(values)/np.asarray(reference)-1)))


def compare(camb, gravitax):
    expansion = friedmann(BACKGROUND_Z)
    distance = [LIGHT * quad(lambda zp: 1/friedmann(zp), 0, z, epsabs=1e-11)[0] for z in BACKGROUND_Z[1:]]
    tests = {name: {"H_relative_max_vs_friedmann": max_difference(data["H_km_s_Mpc"], expansion),
                    "distance_relative_max_vs_friedmann": max_difference(data["comoving_distance_Mpc"][1:], distance)}
             for name, data in (("camb", camb), ("gravitax", gravitax))}
    power = max_difference(gravitax["linear_P_Mpc3"], camb["linear_P_Mpc3"])
    sigma8 = max_difference(gravitax["sigma8"], camb["sigma8"])
    drag = max_difference(gravitax["r_drag_Mpc"], camb["r_drag_Mpc"])
    passes = all(value < .002 for solver in tests.values() for value in solver.values())
    return {"validation": "PASS_GR_SMOKE_CONTROL" if passes and power < .02 and sigma8 < .01 else "GR_SMOKE_DISCREPANCY",
            "independent_background_checks": tests, "linear_power_max_relative_difference": power,
            "sigma8_max_relative_difference": sigma8, "r_drag_relative_difference": drag,
            "z": Z.tolist(), "k_Mpc_inverse": K.tolist(),
            "background_z": BACKGROUND_Z.tolist(), "camb": camb, "gravitax": gravitax,
            "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("solver", choices=("camb", "gravitax", "compare"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--performance", action="store_true",
                        help="Use the alternate GRAVITAX Rodas5P solver configuration")
    args = parser.parse_args()
    for name, digest in json.loads((PACKAGE / "inputs.json").read_text()).items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    args.output.mkdir(parents=True, exist_ok=True)
    if args.solver == "camb":
        report = camb_baseline()
    elif args.solver == "gravitax":
        from gravitax_run import gravitax_baseline

        report = gravitax_baseline(performance=args.performance)
    else:
        report = compare(*(json.loads((args.output / f"{name}.json").read_text())
                           for name in ("camb", "gravitax_performance")))
    receipt_name = "gravitax_performance" if args.solver == "gravitax" and args.performance else args.solver
    (args.output / f"{receipt_name}.json").write_text(json.dumps(report, indent=2) + "\n",
                                                      encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
