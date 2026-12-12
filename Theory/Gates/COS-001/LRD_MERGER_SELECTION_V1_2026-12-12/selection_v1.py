import argparse
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.constants import c, h, k, sigma
from scipy.integrate import quad

HERE = Path(__file__).resolve().parent
L_EDD_PER_MSUN = 1.26e38


def blackbody_per_angstrom(angstrom, temperature):
    wavelength = angstrom * 1e-10
    intensity = 2 * h * c**2 / (wavelength**5 * np.expm1(h * c / (wavelength * k * temperature)))
    return np.pi * intensity * 1e-10 / (sigma * temperature**4)


def ages(seed, feed, ratio, threshold, minimum_mass):
    # m = seed + feed*(1-exp(-age)); f_Edd = ratio*feed*exp(-age)/m.
    end = np.maximum(np.log((ratio + threshold) * feed / (threshold * (seed + feed))), 0)
    required = minimum_mass - seed
    if required >= feed:
        return 0.0, float(end)
    start = -np.log1p(-max(required, 0) / feed)
    return float(max(end - start, 0)), float(end)


def integrate_by_seed(feed, ratio, threshold, minimum_mass, lo, hi):
    edges = (minimum_mass - feed, minimum_mass,
             ratio * feed / threshold, minimum_mass * (1 + threshold / ratio) - feed)
    # The residence time can switch on at m_end = minimum_mass.
    points = sorted({np.log(x) for x in edges if lo < x < hi})
    return quad(lambda x: ages(np.exp(x), feed, ratio, threshold, minimum_mass)[0],
                np.log(lo), np.log(hi), points=points, epsabs=1e-10)[0] / np.log(hi / lo)


def integrate_by_age(feed, ratio, threshold, minimum_mass, lo, hi):
    maximum = ages(lo, feed, ratio, threshold, 0)[1]
    if maximum == 0:
        return 0.0

    def fraction(age):
        remaining = feed * np.exp(-age)
        growth = feed - remaining
        upper = min(hi, (ratio / threshold) * remaining - growth)
        lower = max(lo, minimum_mass - growth)
        return np.log(upper / lower) / np.log(hi / lo) if upper > lower else 0.0

    switches = [(lo + feed - minimum_mass) / feed, (hi + feed) / (feed * (1 + ratio / threshold)),
                (lo + feed) / (feed * (1 + ratio / threshold)),
                (hi + feed - minimum_mass) / feed, minimum_mass * threshold / (ratio * feed)]
    points = sorted({-np.log(x) for x in switches if np.exp(-maximum) < x < 1})
    return quad(fraction, 0, maximum, points=points, epsabs=1e-10)[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    data = json.loads((HERE / "inputs.json").read_text(encoding="utf-8-sig"))
    temp = data["effective_temperature_K"]
    phi = {wave: blackbody_per_angstrom(wave, temp) for wave in (4000, 5100, 5500)}
    # At equal observed total L_lambda(5500) and L_lambda(4000).
    contrast = ((5100 / 4000)**2 - (5100 / 5500)**2) * phi[5100] / (phi[5500] - phi[4000])
    scale = phi[5100] * L_EDD_PER_MSUN
    threshold = data["threshold"]
    assert threshold >= 1 and abs(threshold - 10**0.32) < 1e-12
    lo, hi = data["seed_lower_Msun"], data["seed_upper_Msun"]
    result = []
    max_disagreement = 0.0
    for feed, ratio, light in itertools.product(data["reservoir_yields_Msun"],
                                                data["tEdd_over_teff"],
                                                data["stellar_5100_erg_s_A"]):
        bright = max(data["brightness_erg_s_A"] - light, 0) / scale
        red = contrast * light / scale
        rounded = data["optical_contrast_rounded"] * light / scale
        limits = (0, bright, red, max(red, bright), max(rounded, bright))
        estimates = [integrate_by_seed(feed, ratio, threshold, limit, lo, hi) for limit in limits]
        check = [integrate_by_age(feed, ratio, threshold, limit, lo, hi) for limit in limits]
        max_disagreement = max(max_disagreement, float(np.max(np.abs(np.subtract(estimates, check)))))
        assert 0 <= estimates[3] <= min(estimates[1:3]) + 1e-12
        assert max(estimates[1:3]) <= estimates[0] + 1e-12
        result.append({"feed_Msun": feed, "tEdd_over_teff": ratio, "stellar_5100": light,
                       "minimum_mass_Msun": limits,
                       "mean_time_teff": dict(zip([*data["comparisons"], "all_rounded"], estimates))})
    assert max_disagreement < data["max_seed_integral_disagreement_teff"]
    payload = {"exact_optical_contrast": contrast, "L5100_per_Msun": scale,
               "max_integral_disagreement_teff": max_disagreement, "fixtures": result,
               "physics_pass": False, "gate_effect": "NONE", "Rule9": "DEFERRED"}
    args.output.write_text(json.dumps(payload, indent=2, allow_nan=False) + "\n",
                           encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
