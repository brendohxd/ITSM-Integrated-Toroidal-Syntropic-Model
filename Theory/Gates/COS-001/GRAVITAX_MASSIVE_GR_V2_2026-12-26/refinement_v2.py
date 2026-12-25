"""Check the massive GRAVITAX residual at tighter settings on fixed nodes."""

import argparse
import json
from pathlib import Path
import sys
from types import ModuleType

import numpy as np

from control_v2 import AS, H0, NEFF, NS, OB, TAU, TCMB, YHE, Z, SAMPLE_K, density, reject_posix_cache_lock

K = np.array([.005, .01, .2, .3, .5])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("mass", choices=("0.06", "0.15"))
    args = parser.parse_args()
    if sys.platform == "win32":
        lock = ModuleType("fcntl")
        lock.LOCK_EX = 2
        lock.flock = reject_posix_cache_lock
        assert "fcntl" not in sys.modules
        sys.modules["fcntl"] = lock
    import jax
    from gravitax import compute_pk, set_params
    from gravitax.background import compute_background
    from gravitax.thermodynamics import compute_thermodynamics

    assert jax.default_backend() == "cpu"
    mass = float(args.mass)
    params = set_params(H0=H0, ombh2=OB, omch2=density(mass), tau=TAU, ns=NS, As=AS,
                        mnu=mass, nnu=NEFF, YHe=YHE, TCMB=TCMB, num_massive_neutrinos=3,
                        neutrino_hierarchy="degenerate", pivot_scalar=.05).to_cosmo_params()
    background = compute_background(params)
    thermal = compute_thermodynamics(background, params)
    # The broad k guard nodes only stabilize the unused sigma8 interpolation.
    grid = np.unique(np.r_[K, np.geomspace(1e-4, 2, 23)])
    run = compute_pk(background, thermal, params, z_arr=Z, k_arr=grid, precision="performance",
                     lmax_pk=35, rtol=2e-5, atol=2e-5)
    index = np.searchsorted(grid, K)
    old_index = np.searchsorted(SAMPLE_K, K)
    np.testing.assert_array_equal(SAMPLE_K[old_index], K)
    np.testing.assert_array_equal(run["k"], grid)
    previous = json.loads((args.data / f"gravitax_{args.mass}.json").read_bytes())
    camb = json.loads((args.data / f"camb_refined_{args.mass}.json").read_bytes())
    output = {}
    for field, key in (("cb", "P_cb"), ("total", "P_m")):
        fine = np.asarray(run[key])[:, index]
        coarse = np.asarray(previous["P_Mpc3"][field])[:, old_index]
        reference = np.asarray(camb["P_Mpc3"][field])[:, old_index]
        output[field] = {"refined_power": fine.tolist(),
                         "refined_minus_performance_log_power": np.log(fine / coarse).tolist(),
                         "refined_minus_refined_CAMB_log_power": np.log(fine / reference).tolist()}
    print(json.dumps({"mass_eV": mass, "k_Mpc_inverse": K.tolist(), "redshifts": Z.tolist(),
                      "lmax_pk": 35, "rtol": 2e-5, "atol": 2e-5, "fields": output}, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
