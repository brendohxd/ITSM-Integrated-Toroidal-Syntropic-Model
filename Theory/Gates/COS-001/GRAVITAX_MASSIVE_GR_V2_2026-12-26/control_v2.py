"""Compare physical linear matter definitions in CAMB and GRAVITAX."""

import argparse
import hashlib
import json
from importlib.metadata import version
from pathlib import Path
import sys
from types import ModuleType

import numpy as np
from scipy.integrate import simpson
from scipy.special import spherical_jn

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "GRAVITAX_GR_NULL_V1_2026-12-12"
sys.path.insert(0, str(PRIOR))
from baseline import AS, BACKGROUND_Z, H0, K, LIGHT, NEFF, NS, OB, OC, TAU, TCMB, YHE, Z
from gravitax_run import reject_posix_cache_lock

MASS = ("0", "0.06", "0.15")
SAMPLE_K = np.unique(np.r_[K, 0.005, 0.3, 0.5])
GRID = np.unique(np.r_[np.geomspace(1e-4, 2.0, 96), SAMPLE_K])
INDICES = np.searchsorted(GRID, SAMPLE_K)
FIELDS = ("cb", "total")


def density(mass):
    return OC - mass / 93.14


def sigmas(power):
    y = GRID * (8 / (H0 / 100))
    window = 3 * spherical_jn(1, y) / y
    return np.sqrt(simpson(power * GRID**3 * window**2, x=np.log(GRID), axis=-1) / (2 * np.pi**2))


def result(power, hubble, drag, matter, metadata):
    assert all(np.shape(power[field]) == (len(Z), len(GRID)) and np.all(power[field] > 0) for field in FIELDS)
    return {"P_Mpc3": {field: power[field][:, INDICES].tolist() for field in FIELDS},
            "sigma8_matched_window": {field: sigmas(power[field]).tolist() for field in FIELDS},
            "H_km_s_Mpc": np.asarray(hubble).tolist(),
            "r_drag_Mpc": float(drag), "omega_m_h2": float(matter),
            "metadata": metadata}


def camb_run(mass, accuracy):
    import camb

    pars = camb.CAMBparams()
    pars.set_cosmology(H0=H0, ombh2=OB, omch2=density(mass), mnu=mass,
                      num_massive_neutrinos=3 if mass else 0,
                      neutrino_hierarchy="degenerate", nnu=NEFF, TCMB=TCMB, YHe=YHE, tau=TAU)
    pars.InitPower.set_params(As=AS, ns=NS, pivot_scalar=0.05)
    pars.set_matter_power(redshifts=list(Z[::-1]), kmax=2.4, k_per_logint=30)
    pars.set_accuracy(AccuracyBoost=accuracy, lAccuracyBoost=accuracy, lSampleBoost=accuracy)
    pars.WantCls = False
    results = camb.get_results(pars)
    power = {}
    for field, origin in (("cb", "delta_nonu"), ("total", "delta_tot")):
        interpolation = results.get_matter_power_interpolator(
            nonlinear=False, var1=origin, var2=origin, hubble_units=False, k_hunit=False
        )
        power[field] = interpolation.P(Z, GRID)
    return result(power, results.hubble_parameter(BACKGROUND_Z), results.get_derived_params()["rdrag"],
                  pars.ombh2 + pars.omch2 + pars.omnuh2,
                  {"camb": version("camb"), "accuracy_boost": accuracy,
                   "omega_nu_h2": float(pars.omnuh2),
                   "sigma8_CAMB_total": results.get_sigma8()[::-1].tolist()})


def gravitax_run(mass):
    if sys.platform == "win32":
        lock = ModuleType("fcntl")
        lock.LOCK_EX = 2
        lock.flock = reject_posix_cache_lock
        assert "fcntl" not in sys.modules
        sys.modules["fcntl"] = lock
    import jax
    import jax.numpy as jnp
    from gravitax import compute_pk, set_params
    from gravitax.background import compute_background, hubble, sound_horizon
    from gravitax.thermodynamics import compute_thermodynamics
    from gravitax.perturbations import tabulate_perturbation_inputs

    assert jax.default_backend() == "cpu"
    params = set_params(H0=H0, ombh2=OB, omch2=density(mass), tau=TAU, ns=NS, As=AS,
                        mnu=mass, nnu=NEFF, YHe=YHE, TCMB=TCMB, num_massive_neutrinos=3 if mass else 0,
                        neutrino_hierarchy="degenerate", pivot_scalar=0.05).to_cosmo_params()
    background = compute_background(params)
    thermal = compute_thermodynamics(background, params)
    spectrum = compute_pk(background, thermal, params, z_arr=Z, k_arr=GRID, precision="performance")
    np.testing.assert_array_equal(spectrum["k"], GRID)
    power = {"cb": np.asarray(spectrum["P_cb"]), "total": np.asarray(spectrum["P_m"])}
    np.testing.assert_array_equal(power["cb"], spectrum["P_k"])
    if not mass:
        np.testing.assert_allclose(power["cb"], power["total"], rtol=1e-13)
    nu_density = 0.0
    if mass:
        spline = tabulate_perturbation_inputs(background, thermal)["logrhonu_spline"]
        nu_density = float(background["grho_mnu"] * jnp.exp(spline.evaluate(jnp.float64(0)))
                           / (3 * (100 / LIGHT)**2))
    return result(power, [LIGHT * float(hubble(1 / (1 + z), background)) for z in BACKGROUND_Z],
                  sound_horizon(1 / (1 + thermal["z_drag"]), background),
                  OB + density(mass) + nu_density,
                  {"versions": {n: version(n) for n in ("gravitax", "jax", "jaxlib", "numpy", "scipy")},
                   "precision": "performance", "omega_nu_h2": nu_density,
                   "sigma8_package_cb": np.asarray(spectrum["sigma_8"]).tolist()})


def log_ratio(a, b):
    return np.log(np.asarray(a) / np.asarray(b))


def compare(directory):
    names = ("camb", "gravitax", "camb_refined")
    data = {name: {mass: json.loads((directory / f"{name}_{mass}.json").read_bytes()) for mass in MASS}
            for name in names}
    batch = {}
    for mass in MASS:
        c, g, refined = (data[name][mass] for name in names)
        tests = {}
        for field in FIELDS:
            pc, pg, pr = (d["P_Mpc3"][field] for d in (c, g, refined))
            cm, gm = (data[name]["0"]["P_Mpc3"][field] for name in names[:2])
            tests[field] = {
                "absolute_max_fraction": float(np.max(abs(np.asarray(pg) / pc - 1))),
                "response_log_max_difference": float(np.max(abs(log_ratio(pg, gm) - log_ratio(pc, cm)))),
                "camb_refinement_log_max_difference": float(np.max(abs(log_ratio(pr, pc)))),
                "mass_response_at_k0p2_z0": [float(log_ratio(p, ref)[0, np.searchsorted(SAMPLE_K, .2)])
                                              for p, ref in ((pc, cm), (pg, gm))],
            }
        diagnostics = {
            "H_max_fraction": float(np.max(abs(np.asarray(g["H_km_s_Mpc"]) / c["H_km_s_Mpc"] - 1))),
            "cb_to_total_log_max_difference": float(np.max(abs(
                log_ratio(g["P_Mpc3"]["cb"], g["P_Mpc3"]["total"])
                - log_ratio(c["P_Mpc3"]["cb"], c["P_Mpc3"]["total"])))),
            "CAMB_cb_to_total_log_max": float(np.max(abs(log_ratio(c["P_Mpc3"]["cb"], c["P_Mpc3"]["total"])))),
            "matched_sigma8_max_fraction": {f: float(np.max(abs(np.asarray(g["sigma8_matched_window"][f])
                                                              / c["sigma8_matched_window"][f] - 1))) for f in FIELDS},
            "drag_radius_difference_Mpc": g["r_drag_Mpc"] - c["r_drag_Mpc"],
            "actual_omega_m_h2": {name: data[name][mass]["omega_m_h2"] for name in names[:2]},
        }
        accepted = (
            all(freq["absolute_max_fraction"] < .02 and freq["response_log_max_difference"] < .005
                for freq in tests.values())
            and diagnostics["H_max_fraction"] < .002
            and diagnostics["cb_to_total_log_max_difference"] < .001
        )
        batch[mass] = {"spectra": tests, "diagnostics": diagnostics, "comparison_criteria_met": accepted}
    return {"mass_eV": batch, "reference_z": Z.tolist(), "k_Mpc_inverse": SAMPLE_K.tolist(),
            "physics_pass": False, "gate_effect": "NONE", "Rule9": "DEFERRED"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("camb", "gravitax", "camb_refined", "compare"))
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--mass", choices=MASS)
    args = parser.parse_args()
    pins = json.loads((HERE / "source_pins.json").read_bytes())
    for name, expected in pins.items():
        assert hashlib.sha256((PRIOR / name).read_bytes()).hexdigest() == expected
    if args.mode == "compare":
        values, filename = compare(args.output_dir), "comparison.json"
    else:
        assert args.mass is not None
        mass = float(args.mass)
        values = gravitax_run(mass) if args.mode == "gravitax" else camb_run(mass, 2 if args.mode == "camb_refined" else 1)
        filename = f"{args.mode}_{args.mass}.json"
    with (args.output_dir / filename).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(values, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
