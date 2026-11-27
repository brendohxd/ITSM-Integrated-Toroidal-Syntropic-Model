"""Decode the certified pivots exactly and bound the compatible trace family."""

from fractions import Fraction as Q
from pathlib import Path
import json

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ODD_DENSITY_PIVOT_V2_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_odd_density_pivot_v2_20261127/receipt.json"
GAUGE = "Analysis/MasterTests/outputs/rtau_density_gauge_exclusion_v1_20261127/receipt.json"


def endpoint(entry):
    sign, mantissa, exponent, _ = entry
    return (-1)**sign*mantissa*Q(2)**exponent


def bounds(interval):
    return tuple(map(endpoint,interval["endpoints"]))


def calculate():
    d = json.loads((ROOT/PARENT).read_bytes())
    gauge = json.loads((ROOT/GAUGE).read_bytes())
    odd = d["details"]["odd_columns"]
    a = bounds(odd["sin3"]["longitudinal_pivot"])
    b = bounds(odd["sin4"]["longitudinal_pivot"])
    observed = d["details"]["certified_nonzero_pivot_ratio"]
    assert a[0]>0 and observed is not None
    divisions = [v/u for v in b for u in a]
    rat_low,rat_high = bounds(observed["interval"])
    exact_low,exact_high = min(divisions),max(divisions)
    e3 = Q(743,10**6)
    e4 = Q(490,10**6)
    tol = Q(126,10**5)
    ratio_upper = Q(2789,1000)
    checks = {
        "strictly_positive_sine_three_denominator":a[0]>Q(2537,10**9),
        "ratio_encloses_exact_binary_endpoint_division":
            rat_low<=exact_low<=exact_high<=rat_high,
        "ratio_outward_rounding":rat_low>=-Q(2742,1000) and rat_high<=ratio_upper,
        "rank_one_odd_row_has_only_one_pivot_needed":d["details"]["odd_rank"]==1,
        "registered_individual_trace_radii":
            Q(odd["sin3"]["trace_H1_error_upper"])<e3 and Q(odd["sin4"]["trace_H1_error_upper"])<e4,
        "unit_source_correlated_trace_trial_tube":
            2*(e3*e3+e4*e4)<tol*tol,
        "sine_four_coefficient_cannot_vanish":
            Q(47,100)**2*(1+ratio_upper**2)<2,
        "gauge_exclusion_pins_present":all(c["passed"] for c in gauge["checks"]),
    }
    return checks,{
        "exact_compatible_family":"sqrt(2)*(r sin(3z) - sin(4z))/sqrt(1+r^2)",
        "r_interval":["-2.742","2.789"],
        "same_r_in_the_verified_trial_polynomials":True,
        "joint_compatible_trace_H1_error_less_than":str(tol),
        "sin4_coefficient_magnitude_greater_than":"47/100",
        "numeric_point_coefficients":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(GAUGE,))
