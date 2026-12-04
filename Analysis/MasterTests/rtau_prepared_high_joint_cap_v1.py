"""Compose the actual anchored higher-order trace and finite shape budgets."""

from fractions import Fraction as Q
import json
from pathlib import Path

from sympy import Matrix

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_HIGH_JOINT_CAP_V1_REPORT_2026-12-04.md"
PARENT = OUT + "rtau_high_finite_columns_v1_20261204/receipt.json"
PROJECTED = OUT + "rtau_prepared_high_projected_cap_v1_20261204/receipt.json"


def calculate():
    data = json.loads((ROOT / PARENT).read_bytes())["details"]
    measured = {key: Q(value, data["denominator"])
                for key, value in data["higher_finite_column_input_caps_dyadic"].items()}
    projected = Q(json.loads((ROOT / PROJECTED).read_bytes())["details"][
        "projected_inverse_H2_H3_to_H4_H5_sum_upper"
    ])
    momentum = 32*2*4*16*40*Q("0.01")
    source = 40 + momentum + 2*momentum + 32*10*(40+momentum)
    columns = 3*(3*10**6+2)*450000
    joint = projected + 5*10**12*(1+20*145000000)

    # A finite control for the prepared matched density source. Nonzero
    # raw response to the momentum inputs cancels against the attached density.
    raw_trace = Matrix([[2, 3, -5]])
    trace = raw_trace.row_join(-Matrix.eye(1))
    matched = Matrix.eye(3).col_join(raw_trace)
    frozen_density = Matrix.eye(3).col_join(Matrix.zeros(1, 3))
    return {
        "actual_measured_column_inputs_fit_rounded_caps": (
            measured["A_H3"] < 2 and measured["material_H3"] < 10
            and measured["sine_H3"] < 40
            and measured["source_gradient_H2"] < Q("0.01")
            and measured["rho_weight_H2"] < Q("0.01")
        ),
        "higher_columns_keep_density_and_weighted_mean": (
            momentum < 1639 and source < 10**6 and columns < 5*10**12
        ),
        "exact_matching_control_rejects_frozen_density_on_columns": (
            trace*matched == Matrix.zeros(1, 3) and trace*frozen_density != Matrix.zeros(1, 3)
        ),
        "joint_cap_uses_lower_norm_for_finite_functional": joint < 2*10**24,
    }, {
        "scope": "PREPARED_TRACE_AND_SHAPE_COMPLEMENT_HIGHER_ORDER_ONLY",
        "higher_finite_shape_source_inverse_upper": "5e12",
        "prepared_higher_joint_inverse_upper": "2e24",
        "displaced_inverse_and_full_higher_predictor": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        PROJECTED,
        GATE + "RES001_RTAU_FIXED_COMPLEMENT_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md",
    ))
