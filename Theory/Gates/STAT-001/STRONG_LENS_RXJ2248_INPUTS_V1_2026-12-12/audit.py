"""Audit the public RXJ2248 astrometry and Gaussian normalization."""

import argparse
import csv
import hashlib
import json
import math
import re
from collections import defaultdict
from pathlib import Path


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]


def rows(filename):
    with (PACKAGE / "data" / filename).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def likelihood(squares, errors):
    chi2 = math.fsum(value / sigma**2 for value, sigma in zip(squares, errors, strict=True))
    normalization = math.fsum(math.log(2 * math.pi * sigma**2) for sigma in errors)
    return {"chi2": chi2, "log_likelihood": -chi2 / 2 - normalization}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    for name, digest in json.loads((PACKAGE / "inputs.json").read_text()).items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    constraints = rows("arc_constraints.csv")
    source = {row["id"]: row for row in constraints if row["active"] == "true"}
    residuals = rows("lenstool_residuals.csv")
    points = {row["image_id"]: row for row in residuals if row["narcs"] == "1"}
    summaries = {row["family_index"]: row for row in residuals if row["narcs"] != "1"}
    assert source.keys() == points.keys()
    assert len(constraints) == 64 and len(source) == 55 and len(summaries) == 20
    assert len(residuals) == len(points) + len(summaries)
    active_families = defaultdict(list)
    squares, lower, upper, errors = [], [], [], []
    for label, point in points.items():
        row = source[label]
        index = point["family_index"]
        active_families[index].append(label)
        assert abs(float(row["z"]) - float(point["z_display"])) <= 0.001
        assert 0 < float(row["sigma_a_arcsec"]) == float(row["sigma_b_arcsec"])
        assert point["warnings"] == "0"
        errors.append(float(row["sigma_a_arcsec"]))
        x, y = (abs(float(point[key])) for key in ("dx_arcsec", "dy_arcsec"))
        squares.append(x*x + y*y)
        lower.append(max(0.0, x-0.005)**2 + max(0.0, y-0.005)**2)
        upper.append((x+0.005)**2 + (y+0.005)**2)
    assert active_families.keys() == summaries.keys()
    for key, names in active_families.items():
        assert len(names) == int(summaries[key]["narcs"])
        assert len({re.match(r"\d+", name)[0] for name in names}) == 1
        assert len({source[name]["z"] for name in names}) == 1
    rms = math.sqrt(math.fsum(squares) / len(points))
    registered = likelihood(squares, errors)
    broad_bounds = [likelihood(bounds, errors) for bounds in (lower, upper)]
    family_chi2 = math.fsum(float(row["chi2"]) for row in summaries.values())
    assert abs(rms - 0.55) < 0.005
    assert abs(family_chi2 - 69.90) < 0.2 and abs(registered["chi2"] - 69.90) < 0.2
    assert abs(registered["log_likelihood"] - (-58.43)) < 0.1
    assert broad_bounds[1]["log_likelihood"] <= -58.43 <= broad_bounds[0]["log_likelihood"]
    result = {"validation": "PASS_CATALOGUE_AND_PUBLISHED_RESIDUALS",
              "published_reference": {"chi2": 69.90, "rms_arcsec": 0.55, "log_likelihood": -58.43},
              "active_images": len(points), "active_families": len(active_families),
              "inactive_entries": len(constraints) - len(points), "redshift_range": [
                  min(float(row["z"]) for row in source.values()),
                  max(float(row["z"]) for row in source.values())],
              "double_error_images": [name for name in source if float(source[name]["sigma_a_arcsec"]) > 0.9],
              "image_rms_arcsec": rms, "sum_published_family_chi2": family_chi2,
              "matched_noise": registered, "residual_rounding_bounds": broad_bounds,
              "fixed_residual_noise_controls": {str(sigma): likelihood(squares, [sigma]*len(points))
                                                for sigma in (0.48, 0.2)},
              "family_8_share_of_catalogue_chi2": [float(summaries[key]["chi2"]) / family_chi2
                                                   for key, names in active_families.items() if "8a" in names][0],
              "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "receipt.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
