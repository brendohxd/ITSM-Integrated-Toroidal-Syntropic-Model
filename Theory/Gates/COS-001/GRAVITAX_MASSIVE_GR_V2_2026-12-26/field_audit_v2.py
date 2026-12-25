"""Compare the clustering-field definition effect with the neutrino density weight."""

import argparse
import json
from pathlib import Path

import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipts", type=Path)
    args = parser.parse_args()
    comparison = json.loads((args.receipts / "comparison.json").read_bytes())
    results = {}
    for solver in ("camb", "gravitax"):
        results[solver] = {}
        for mass in ("0.06", "0.15"):
            case = json.loads((args.receipts / f"{solver}_{mass}.json").read_bytes())
            frac = case["metadata"]["omega_nu_h2"] / case["omega_m_h2"]
            assert 0 < frac < 0.02
            total_over_cb = np.asarray(case["P_Mpc3"]["total"]) / case["P_Mpc3"]["cb"]
            asymptote = (1 - frac)**2
            small_scale = total_over_cb[:, -1]
            # In a single adiabatic mode on the positive transfer branch these are
            # the neutrino-to-cold transfer ratios implied by the two spectra.
            inferred = (np.sqrt(total_over_cb) - (1 - frac)) / frac
            np.testing.assert_allclose((1 - frac + frac * inferred)**2, total_over_cb)
            results[solver][mass] = {
                "neutrino_matter_fraction_today": frac,
                "smooth_neutrino_limit_total_over_cb": asymptote,
                "total_over_cb_at_last_k": small_scale.tolist(),
                "fractional_excess_over_smooth_limit_at_last_k": (small_scale / asymptote - 1).tolist(),
                "implied_relative_transfer_at_first_k": inferred[:, 0].tolist(),
                "implied_relative_transfer_at_last_k": inferred[:, -1].tolist(),
            }
    print(json.dumps({"sampled_z": comparison["reference_z"],
                      "first_and_last_k_Mpc_inverse": [comparison["k_Mpc_inverse"][0],
                                                      comparison["k_Mpc_inverse"][-1]],
                      "results": results}, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
