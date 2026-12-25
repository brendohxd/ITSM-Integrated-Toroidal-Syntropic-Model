"""Apply the conditioning correction and test a constant invalid-draw penalty."""

import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
SENTINELS = HERE.parent / "SPARC_NDGR_TWO_SENTINELS_V1_2026-12-18"


def main():
    parent = json.loads((HERE / "receipt.json").read_bytes())["galaxies"]
    pins = json.loads((HERE / "source_pins.json").read_bytes())
    loaded = {}
    for filename in ("receipt.json", "reference_audit.json"):
        path = SENTINELS / filename
        raw = path.read_bytes()
        key = next(k for k in pins if k.endswith(f"/{SENTINELS.name}/{filename}"))
        assert hashlib.sha256(raw).hexdigest() == pins[key]
        loaded[filename] = json.loads(raw)["cases"]
    result = {}
    for name, sentinel in loaded["receipt.json"].items():
        arms = sentinel["cylindrical"]["arms"]
        reject, floor = arms["signed_reject"], arms["signed_floor"]
        ref = loaded["reference_audit.json"][name]["references_chi2_logZ"]
        mass = parent[name]["real_speed_prior_mass"]
        log_floor = floor["log_evidence"]
        log_reject = reject["log_evidence"]
        scale_reject = math.exp(log_reject - log_floor)
        assert abs(scale_reject + floor["posterior_invalid_mass"] - 1) < 1e-10
        conditioned = log_reject - math.log(mass)
        rows = {}
        for key in ("appendix_cyl", "figure_cyl"):
            chi, log_evidence = ref[key]
            # Required penalty multiplying likelihood on the invalid draws.
            # Use the rounded published evidence interval, without fitting a new likelihood.
            interval = []
            for endpoint in (log_evidence - 0.05, log_evidence, log_evidence + 0.05):
                total = math.exp(endpoint - log_floor)
                penalty = (total - scale_reject) / (1 - scale_reject)
                assert 0 <= penalty <= 1
                raw_first = scale_reject * reject["chi2_per_point"]
                changed_chi = (raw_first + penalty * (floor["chi2_per_point"] - raw_first)) / total
                assert math.isclose(log_floor + math.log(scale_reject + penalty * (1 - scale_reject)), endpoint)
                interval.append({"required_invalid_likelihood_multiplier": penalty,
                                 "implied_chi2_per_point": changed_chi})
            rows[key] = {"published_chi2_per_point": chi, "published_log_evidence": log_evidence,
                         "conditioned_minus_published_log_evidence": conditioned - log_evidence,
                         "evidence_rounding_interval_and_center": interval,
                         "implied_chi2_range_over_rounded_evidence": sorted(
                             [interval[0]["implied_chi2_per_point"], interval[-1]["implied_chi2_per_point"]]
                         )}
        result[name] = {"real_speed_prior_mass": mass, "conditional_reject_log_evidence": conditioned,
                        "conditional_reject_chi2_per_point": reject["chi2_per_point"],
                        "checks_against_published_values": rows}
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
