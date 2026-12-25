"""Check whether the observed transport endpoints can reorder the clocks."""

import json
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    saved = json.loads((here / "receipt.json").read_bytes())
    clocks = saved["clocks"]
    fixed = "fel"
    result = {}
    for strength in ("low", "high"):
        ref = clocks[f"{fixed}_{strength}"]
        for model in ("atomic", "fermion"):
            target = clocks[f"{model}_{strength}"]
            rows = {}
            for shell in ("4", "8", "12"):
                shell_result = {}
                for observable in ("knudsen", "density"):
                    for name, lhs in target["shells"][shell][observable].items():
                        rhs = ref["shells"][shell][observable][name]
                        if lhs["status"] != "bracketed" or rhs["status"] != "bracketed":
                            continue
                        for clock, crossing in ((target, lhs), (ref, rhs)):
                            a, b = crossing["time_bracket"]
                            assert 0 < a <= crossing["linear_threshold_time"] <= b <= clock["terminal_time"]
                            assert a <= crossing["log_threshold_time"] <= b
                            ua, ub = crossing["snapshot_values"]
                            assert (ua - float(name)) * (ub - float(name)) <= 0
                        la, lb = lhs["time_bracket"]
                        ra, rb = rhs["time_bracket"]
                        shell_result[f"{observable}_{name}"] = [la / rb, lb / ra]
                rows[shell] = shell_result
            result[f"{model}_{strength}"] = {
                "compared_with": f"{fixed}_{strength}",
                "archived_terminal_ratio": target["terminal_time"] / ref["terminal_time"],
                "unchanged_total_clock_ratio": (
                    target["unchanged_model_total_ratio"] / ref["unchanged_model_total_ratio"]
                ),
                "matched_time_ratio_brackets": rows,
            }
    atomic = clocks["atomic_high"]
    stop_time = atomic["terminal_time"]
    # Bound the largest possible redefinition from the recorded transport threshold.
    gate = atomic["shells"]["8"]["knudsen"]["1.0"]["time_bracket"]
    analytic_clock = atomic["unchanged_model_total_ratio"] * saved["elastic_clock"]
    result["atomic_high_knudsen_one_endpoint"] = {
        "remaining_time_bracket": [stop_time - gate[1], stop_time - gate[0]],
        "analytic_minus_archive_terminal": analytic_clock - stop_time,
        "maximum_remaining_over_discrepancy": (stop_time - gate[0]) / (analytic_clock - stop_time),
    }
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
