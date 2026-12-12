import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.optimize import minimize_scalar
from scipy.special import log_ndtr

PACKAGE = Path(__file__).resolve().parent
C_KMS = 299792.458


def profile(velocity, width, sigma, shape):
    if shape == "gaussian":
        return np.exp(-0.5 * velocity**2 / (width**2 + sigma**2))
    ratio = sigma / width
    positive = -velocity / width + log_ndtr(velocity / sigma - ratio)
    negative = velocity / width + log_ndtr(-velocity / sigma - ratio)
    return np.exp(np.logaddexp(positive, negative) + 0.5 * ratio**2)


def data_for(table, rest, case, settings):
    wave = table["wave"]
    velocity = C_KMS * np.log(wave / (rest * (1 + case["redshift"])))
    absolute = np.abs(velocity)
    usable = ((absolute >= case["inner_mask_kms"]) &
              (absolute <= settings["outer_limit_kms"]) &
              np.isfinite(table["flux"]) & np.isfinite(table["err"]) & (table["err"] > 0))
    velocity = velocity[usable]
    vmin, vmax = settings["holdout_absolute_velocity_kms"]
    held = (np.abs(velocity) >= vmin) & (np.abs(velocity) < vmax)
    # F_lambda is proportional to F_nu / lambda^2. Fold in the log-velocity Jacobian.
    conversion = wave[usable] / (rest * (1 + case["redshift"])) / wave[usable]**2
    return velocity, table["flux"][usable] * conversion, table["err"][usable] * conversion, held


def score(data, width, sigma, shape):
    velocity, flux, error, held = data
    design = np.column_stack((np.ones_like(velocity), velocity / 5500,
                              profile(velocity, width, sigma, shape)))
    train = ~held
    weighted = design[train] / error[train, None]
    target = flux[train] / error[train]
    fitted = np.linalg.lstsq(weighted, target, rcond=None)[0]
    if fitted[2] < 0:
        fitted = np.r_[np.linalg.lstsq(weighted[:, :2], target, rcond=None)[0], 0.0]
    squared = ((flux - design @ fitted) / error)**2
    return float(squared[train].sum()), float(squared[held].sum()), float(fitted[2])


def optimum(objective, bounds):
    grid = np.geomspace(*bounds, 65)
    values = [objective(width) for width in grid]
    index = int(np.argmin(values))
    if index in (0, len(grid) - 1):
        return float(grid[index])
    result = minimize_scalar(objective, bounds=(grid[index - 1], grid[index + 1]),
                             method="bounded", options={"xatol": 1e-7})
    assert result.success
    return float(result.x)


def fit(samples, sigma, bounds, shape):
    common = optimum(lambda w: sum(score(data, w, sigma, shape)[0] for data in samples.values()), bounds)
    separate = {key: optimum(lambda w: score(data, w, sigma, shape)[0], bounds)
                for key, data in samples.items()}
    results = {}
    train_pixels = sum(int((~data[3]).sum()) for data in samples.values())
    for label, widths in (("shared", dict.fromkeys(samples, common)), ("independent", separate)):
        components = {key: score(data, widths[key], sigma, shape) for key, data in samples.items()}
        train = sum(entry[0] for entry in components.values())
        held = sum(entry[1] for entry in components.values())
        parameters = 3 * len(samples) + (1 if label == "shared" else len(samples))
        results[label] = {
            "width_kms": widths, "training_chi2": train, "heldout_chi2": held,
            "training_BIC": train + parameters * np.log(train_pixels),
            "per_line_train_heldout_amplitude": components,
        }
    assert results["independent"]["training_chi2"] <= results["shared"]["training_chi2"] + 1e-6
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    settings = json.loads((PACKAGE / "inputs.json").read_text(encoding="utf-8-sig"))
    tables = {}
    for name, (_, filename, expected) in settings["lines"].items():
        source = args.archive_dir / filename
        assert hashlib.sha256(source.read_bytes()).hexdigest() == expected, name
        with fits.open(source) as product:
            ext = product["SPEC1D"]
            assert [ext.columns[key].unit for key in ("wave", "flux", "err")] == ["um", "uJy", "uJy"]
            tables[name] = ext.data.copy()

    cases = []
    for case in [settings["nominal"], *settings["sensitivities"]]:
        sigma = C_KMS / (2 * np.sqrt(2 * np.log(2)) * case["resolving_power"])
        samples = {name: data_for(table, settings["lines"][name][0], case, settings)
                   for name, table in tables.items()}
        counts = {name: [int((~data[3]).sum()), int(data[3].sum())] for name, data in samples.items()}
        assert all(min(count) >= 8 for count in counts.values())
        fitted = {shape: fit(samples, sigma, settings["width_bounds_kms"], shape)
                  for shape in ("exponential", "gaussian")}
        cases.append({"settings": case, "pixel_counts_train_heldout": counts, "fits": fitted})

    synthetic = {}
    for index, (name, (velocity, _, error, held)) in enumerate(samples.items()):
        flux = 0.1 + velocity * 1e-5 + (index + 1) * profile(velocity, 850, sigma, "exponential")
        synthetic[name] = velocity, flux, error, held
    control = fit(synthetic, sigma, settings["width_bounds_kms"], "exponential")
    assert abs(control["shared"]["width_kms"]["Halpha"] - 850) < 1e-3
    assert control["shared"]["heldout_chi2"] < 1e-10
    result = {"cases": cases, "synthetic_common_exponential": control,
              "physics_pass": False, "gate_effect": "NONE", "Rule9": "DEFERRED"}
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n",
                           encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
