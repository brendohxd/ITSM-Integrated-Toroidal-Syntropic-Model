import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OWNER = ROOT / "Analysis/Casimir/CBR-001"
sys.path.insert(0, str(OWNER))
from cbr001_stage3b_ratio_test import CasimirInterpolator, Q_TARGET, RatioIntegrator


def run():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    names = ("cbr001_stage3b_ratio_test.py", "stage2_outputs/cbr001_stage2_scan.csv",
             "stage3b_outputs/cbr001_stage3b_summary.json")
    pins = {name: hashlib.sha256((OWNER / name).read_bytes()).hexdigest() for name in names}
    expected = dict(zip(names, (
        "63d6b0c3ac76fb93d68388205fa6cdea9563796faec48ccaacf1b81eff0e21c5",
        "fe648629545f40a29ca3bdc93a5978c59d85210d9157918eb191d45e2056a4d9",
        "9a5e80d2f713f01b02b7ea14c2460a344bcb2fcfdf814ea6696677d465c2ce3b",
    )))
    assert pins == expected
    prior = json.loads((OWNER / names[2]).read_bytes())
    baseline = next(row for row in prior["thresholds"] if row["r0"] == 1.5)
    source = CasimirInterpolator(OWNER / names[1])
    results = []
    for samples, rtol, atol in ((2001,1e-10,1e-14), (2001,1e-12,1e-15), (4001,1e-12,1e-15),
                                (8001,1e-12,1e-15), (16001,1e-12,1e-15),
                                (32001,1e-12,1e-15), (64001,1e-12,1e-15),
                                (64001,2e-13,2e-16)):
        solver = RatioIntegrator(source, np.linspace(0, 20, samples), rtol, atol)

        def evaluate(epsilon):
            result = solver.run(1.5, epsilon)
            if not result.valid:
                raise ValueError(result.invalid_reason)
            return result

        def objective(epsilon):
            return evaluate(epsilon).max_q - Q_TARGET

        root = brentq(objective, baseline["bracket_low"], baseline["bracket_high"],
                      xtol=1e-13, rtol=1e-13)
        peak = evaluate(root)
        endpoints = [root - 1e-9, root + 1e-9]
        bracket_scores = [objective(point) for point in endpoints]
        assert bracket_scores[0] < 0 < bracket_scores[1]
        late = float(peak.q[-1])
        assert abs(late - 1) < 1e-8
        results.append({"samples": samples, "rtol": rtol, "atol": atol,
                        "threshold": root, "peak_N": float(peak.N[np.argmax(peak.q)]),
                        "q_at_20": late, "sign_bracket": endpoints, "bracket_scores": bracket_scores})
    assert abs(results[0]["threshold"] - baseline["epsilon_threshold"]) < 1e-8
    result = {"source_pins_relative_to_CBR001": pins, "cases": results,
              "prior_release_sensitivity": "FAIL_18_OF_19", "physics_pass": False, "gate_effect": "NONE"}
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    run()
