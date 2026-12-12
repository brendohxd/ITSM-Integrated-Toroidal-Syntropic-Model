"""Reconcile published ND-GR appendix tables with the full SPARC catalogue."""

import argparse
import csv
import hashlib
import json
import re
import statistics
import subprocess
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
PDF_HASH = "4158e9f3bc4c73fda1ead8cf0005464cf0d9932973314d0ab256ab77a1da9ec6"
CATALOGUE = "Data/SPARC_catalogue_archive_candidate_v1_20261101/nuisance_inputs.csv"
NUMBER = r"-?\d+\.\d+"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_table(lines, names, width):
    parsed = {}
    for line in lines:
        cells = line.split()
        if len(cells) == width + 1 and cells[0] in names:
            assert all(re.fullmatch(NUMBER, cell) for cell in cells[1:]), line
            assert cells[0] not in parsed, line
            parsed[cells[0]] = tuple(map(Decimal, cells[1:]))
    return parsed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    assert sha256(args.pdf) == PDF_HASH, "arXiv PDF changed"
    pins = json.loads((PACKAGE / "inputs.json").read_text(encoding="utf-8"))["files"]
    assert all(sha256(ROOT / name) == digest for name, digest in pins.items())
    with (ROOT / CATALOGUE).open(encoding="utf-8", newline="") as source:
        galaxies = {row["Name"]: row for row in csv.DictReader(source)}
    counts = {}
    for path in sorted(pins):
        if path.endswith("_rotmod.dat"):
            name = Path(path).name.removesuffix("_rotmod.dat")
            lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
            rows = [line.split() for line in lines if line.strip() and not line.lstrip().startswith("#")]
            assert all(len(row) == 8 and float(row[2]) > 0 for row in rows), name
            counts[name] = len(rows)
    assert galaxies.keys() == counts.keys() and len(counts) == 175
    names = set(counts)
    appendix = subprocess.check_output(
        ["pdftotext", "-enc", "UTF-8", "-layout", "-f", "64", "-l", "72", str(args.pdf), "-"],
        encoding="utf-8",
    )
    fit = read_table(appendix.splitlines(), names, 4)
    evidence = read_table(appendix.splitlines(), names, 6)
    failures = defaultdict(dict)
    table11 = appendix.split("The cumulative Bayesian evidences are strongly influenced", 1)[1]
    model_pairs = re.findall(r"([A-Za-z0-9-]+)\s+(ND-GR\S+|NFW\S+)\s+(1\.\d+|2\.\d+)", table11)
    for name, model, rhat in model_pairs:
        assert name in names and model not in failures[name] and Decimal(rhat) >= Decimal("1.04")
        failures[name][model] = rhat
    short = {name for name, count in counts.items() if count < 6}
    assert len(short) == 10 and len(failures) == 22 and len(model_pairs) == 24
    assert not short.intersection(failures)
    assert fit.keys() == evidence.keys() == names - short - failures.keys()
    assert len(fit) == 143
    columns = list(zip(*fit.values()))
    medians = list(map(statistics.median, columns))
    observed_sums = [sum(column) for column in zip(*evidence.values())]
    published_sums = list(map(Decimal, ("-15128.5", "-15477.3", "2320.3", "1971.6", "-3503.1", "-3851.9")))
    roundoff_bound = Decimal("0.05") * (len(evidence) + 1)
    discrepancies = [observed - expected for observed, expected in zip(observed_sums, published_sums)]

    args.output.mkdir(parents=True, exist_ok=True)
    with (args.output / "coverage.csv").open("w", encoding="utf-8", newline="") as output:
        ledger = csv.writer(output, lineterminator="\n")
        ledger.writerow(["galaxy", "radial_points", "quality", "inclination_deg", "cohort_status", "table11_model_rhat"])
        for name, count in sorted(counts.items()):
            status = "fewer_than_six" if name in short else "published_convergence_failure" if name in failures else "published_common_sample"
            details = ";".join(f"{model}={rhat}" for model, rhat in sorted(failures.get(name, {}).items()))
            ledger.writerow([name, count, galaxies[name]["Qual"], galaxies[name]["i"], status, details])
    result = {
        "validation": "PASS_COHORT_ONLY",
        "catalogue_count": len(names),
        "short_curve_count": len(short),
        "convergence_exclusion_count": len(failures),
        "retained_count": len(fit),
        "retained_quality_counts": dict(Counter(galaxies[name]["Qual"] for name in fit)),
        "retained_low_inclination_count": sum(float(galaxies[name]["i"]) < 30 for name in fit),
        "table9_recomputed_medians_sph_tidal_cyl_mond_nfw_shmr": medians,
        "table10_recomputed_sums": observed_sums,
        "table10_difference_from_printed_sums": discrepancies,
        "table10_rounding_bound": roundoff_bound,
        "table10_all_sums_reconcile_with_rounding": all(abs(delta) <= roundoff_bound for delta in discrepancies),
        "table10_positive_delta_counts_mond_then_nfw_shmr": [sum(value > 0 for value in col) for col in list(zip(*evidence.values()))[2:]],
        "table10_rounded_zero_names_cyl_vs_nfw_shmr": sorted(
            name for name, values in evidence.items() if values[5] == 0
        ),
        "physics_pass": False,
        "gate_effect": "NONE",
        "Rule9_cleared": False,
    }
    (args.output / "receipt.json").write_text(json.dumps(result, default=str, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
