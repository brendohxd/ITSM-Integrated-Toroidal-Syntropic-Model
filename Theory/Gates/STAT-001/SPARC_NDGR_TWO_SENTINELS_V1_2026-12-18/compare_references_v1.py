"""Compare the original numerical receipt to rechecked publication entries."""

import argparse
import hashlib
import json
from pathlib import Path


REFERENCE = {
    "CamB": {"appendix_cyl": (1.08, -26.9), "figure_cyl": (1.07, -26.8),
             "figure_MOND": (36.12, -182.3)},
    "F583-1": {"appendix_cyl": (0.58, -86.6), "figure_cyl": (0.57, -86.4),
               "figure_MOND": (1.94, -98.2)},
}


def difference(actual, expected):
    chi, log_z = expected
    return {"chi2_per_point": actual["chi2_per_point"] - chi,
            "log_evidence": actual["log_evidence"] - log_z}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    raw = args.input.read_bytes()
    cases = json.loads(raw)["cases"]
    assert cases["F583-1"]["published_MOND_chi2_per_point"] == 2.60
    rows = {}
    for name, references in REFERENCE.items():
        result = cases[name]
        arms = result["cylindrical"]["arms"]
        assert all(item["converged"] for item in arms.values())
        deltas = {variant: {key: difference(value, references[key])
                            for key in ("appendix_cyl", "figure_cyl")}
                  for variant, value in arms.items()}
        for key in ("appendix_cyl", "figure_cyl"):
            assert abs(deltas["signed_floor"][key]["chi2_per_point"]) < 0.02
            assert abs(deltas["signed_floor"][key]["log_evidence"]) > 2.0
        mond_delta = difference(result["MOND"], references["figure_MOND"])
        assert abs(mond_delta["chi2_per_point"]) < 0.10
        assert abs(mond_delta["log_evidence"]) < 0.25
        rows[name] = {"references_chi2_logZ": references,
                      "cylindrical_differences": deltas, "MOND_differences": mond_delta}
    payload = {"source": "https://arxiv.org/pdf/2612.15602v1",
               "source_locations": "Figure 4 continuation, Tables 9 and 10",
               "raw_receipt_sha256": hashlib.sha256(raw).hexdigest(), "cases": rows,
               "correction": "Initial F583-1 MOND reference 2.60 belongs to F568-3. Correct F583-1 value is 1.94. The reference does not enter integration.",
               "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        output.write(json.dumps(payload, indent=2) + "\n")


if __name__ == "__main__":
    main()
