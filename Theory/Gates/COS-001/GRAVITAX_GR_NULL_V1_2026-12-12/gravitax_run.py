"""Run the GRAVITAX CPU side of the matched GR smoke test."""

from importlib.metadata import version
import sys
from types import ModuleType

import numpy as np

from baseline import AS, BACKGROUND_Z, H0, K, LIGHT, NEFF, NS, OB, OC, TAU, TCMB, YHE, Z, result_payload


def reject_posix_cache_lock(*args):
    raise RuntimeError("The native Windows matter-only control cannot use the POSIX CMB cache lock")


def gravitax_baseline(*, performance=False):
    if sys.platform == "win32":
        # GRAVITAX imports its CMB module eagerly. Its cache lock must stay
        # unused during this matter-only run. Fail if that path is entered.
        posix_lock = ModuleType("fcntl")
        posix_lock.LOCK_EX = 2
        posix_lock.flock = reject_posix_cache_lock
        assert "fcntl" not in sys.modules
        sys.modules["fcntl"] = posix_lock
    import jax
    from gravitax import compute_pk, set_params
    from gravitax.background import compute_background, conformal_time, hubble, sound_horizon
    from gravitax.thermodynamics import compute_thermodynamics

    assert jax.default_backend() == "cpu"
    params = set_params(H0=H0, ombh2=OB, omch2=OC, tau=TAU, ns=NS, As=AS,
                        mnu=0, nnu=NEFF, YHe=YHE, TCMB=TCMB, num_massive_neutrinos=0,
                        pivot_scalar=.05).to_cosmo_params()
    background = compute_background(params)
    thermal = compute_thermodynamics(background, params)
    grid = np.unique(np.concatenate((np.geomspace(1e-4, 2.0, 96), K)))
    options = {"precision": "performance"} if performance else {}
    spectrum = compute_pk(background, thermal, params, z_arr=Z, k_arr=grid, **options)
    k_out = np.asarray(spectrum["k"])
    sample_indices = np.searchsorted(k_out, K)
    np.testing.assert_array_equal(k_out[sample_indices], K)
    scale = 1/(1+BACKGROUND_Z)
    result = result_payload(
        [LIGHT*float(hubble(a, background)) for a in scale],
        [float(background["tau0"] - conformal_time(a, background)) for a in scale],
        np.asarray(spectrum["P_k"])[:, sample_indices], spectrum["sigma_8"],
    )
    result["z_drag"] = float(thermal["z_drag"])
    result["r_drag_Mpc"] = float(sound_horizon(1/(1+result["z_drag"]), background))
    result["versions"] = {name: version(name) for name in ("gravitax", "jax", "jaxlib", "numpy", "scipy")}
    result["device"] = jax.default_backend()
    result["precision"] = "performance" if performance else "default"
    result["sigma8_grid"] = {"k_min_Mpc_inverse": float(grid[0]), "k_max_Mpc_inverse": float(grid[-1]),
                             "points": int(grid.size)}
    return result
