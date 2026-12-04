"""Exact composition of the higher-order prepared projected inverse budget."""

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_HIGH_PROJECTED_CAP_V1_REPORT_2026-12-04.md"
PARENT = OUT + "rtau_higher_inverse_coefficients_v2_20261204/receipt.json"
SPATIAL = OUT + "rtau_prepared_sobolev_caps_v2_20261130/receipt.json"


def calculate():
    spatial = json.loads((ROOT / SPATIAL).read_bytes())["details"]
    out = json.loads((ROOT / PARENT).read_bytes())["details"]
    d = spatial["cap_denominator"]
    d2 = out["denominator"]
    p = spatial["whole_circle_norm_caps_dyadic"]
    a = out["aux_sobolev_dyadic"]
    # The archived ordinary bound is the Euclidean Sobolev group norm.
    # sqrt(12) times the norm is less than eight in the component sum.
    k3 = Q(433087528, 3)
    projector = 16*10*(1+3*16*10**2)
    lower_momentum = 4*16*(2*10**4+1)+16*10**4
    m2 = 2*10**12
    f4 = (42+64*m2)*k3 + 4
    total = (1+301*Q("0.14"))*f4 + 602
    return {
        "archived_ordinary_and_clock_inputs_fit_component_bounds": (
            12*Q(p["ordinary_pi_H2"], d)**2 < 64
            and Q(p["clock_pi_H3"], d) < 1 and Q(p["ordinary_q_H3"], d) < 3
            and 16*10*8 < 10**4 and 2*16*10*8 < 10**4
        ),
        "weighted_H2_momentum_lift_includes_the_finite_normalizer": projector*lower_momentum < m2,
        "measured_auxiliary_caps_fit_high_order_budget": (
            2*32*Q(a["H_a_H3"], d2) + 50*Q(a["G_a_H4"], d2) < Q("0.14")
            and 3*2*50*Q(a["V_inverse_H4"], d2) < 301
        ),
        "prepared_projected_inverse_cap": total < 10**24,
    }, {
        "scope": "PREPARED_PROJECTED_INVERSE_EXTRA_ORDER_ONLY",
        "momentum_lift_to_H2_upper": "2e12",
        "projected_inverse_H2_H3_to_H4_H5_sum_upper": "1e24",
        "higher_finite_shape_and_predictor_neighborhood": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        SPATIAL,
        GATE + "RES001_RTAU_HIGHER_INVERSE_COEFFICIENTS_V2_REPORT_2026-12-04.md",
        GATE + "RES001_RTAU_STRONG_PROJECTED_INVERSE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_REPORT_2026-11-30.md",
    ))
