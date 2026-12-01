# Rational bounds for simultaneous strong trace and finite shape reconstruction.

from fractions import Fraction as Q
import json
from pathlib import Path

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).relative_to(ROOT).as_posix()
OUT = "Analysis/MasterTests/outputs/"
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_JOINT_SHAPE_RADIUS_V1_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_clock_mean_elimination_audit_v1_20261201/receipt.json"
TRACE = OUT + "rtau_scalar_trace_radius_v1_20261130/receipt.json"
FINITE = OUT + "rtau_finite_compatible_radius_v1_20261130/receipt.json"
LIFT = OUT + "rtau_strong_clock_momentum_lift_v1_20261130/receipt.json"


def details(path):
    return json.loads((ROOT / path).read_bytes())["details"]


def calculate():
    trace, finite, lift = map(details, (TRACE, FINITE, LIFT))
    trace_disk = Q(trace["complex_majorant_ball"])
    shape_disk = Q("1e-57")
    trace_inverse = trace["root_trace_inverse_H1_to_H3"]
    trace_first = Q(trace["uniform_trace_source_to_H3_Lipschitz_cap"]) / (2 * trace_inverse)
    trace_second = 8 * trace_first / trace_disk
    finite_first = 2 * 10**4 / shape_disk
    finite_second = 16 * 10**4 / shape_disk**2
    columns = 2 * 10**5 * (finite["uniform_finite_amplitude_inverse_upper"] // 2)
    source_part = columns * (1 + finite_first * trace_inverse)
    inverse = trace_inverse * (1 + trace_first * source_part) + source_part
    inverse_cap = 10**170
    second_cap = 10**121
    radius = Q("1e-310")
    eta = inverse_cap * second_cap * 2 * radius
    return {
        "unreduced_analytic_input_contains_trace_and_source_together": (
            shape_disk < trace_disk / 2
            and 4 * shape_disk < Q(lift["sufficient_input_radius_with_trace_supplied"])
            and 2 * (1 + 4 * lift["combined_reconstructed_field_lipschitz_cap"])
            * shape_disk < Q(finite["clock_input_radius"])
        ),
        "simultaneous_schur_correction_in_combined_norm": (
            columns == 90000000000 and inverse < inverse_cap
        ),
        "unreduced_hessian_majorant_on_half_disk": (
            trace_second + finite_second < second_cap and 2 * radius < shape_disk / 2
        ),
        "joint_tangent_removes_linear_anchor_residual": (
            eta < Q(1, 4)
            and inverse_cap * second_cap * radius**2 / 2 < radius / 8
        ),
        "charge_change_is_bounded_on_the_real_compatible_graph": (
            finite_first * 2 * radius < Q("1e-248")
        ),
    }, {
        "scope": "STATIC_JOINT_TRACE_AND_THREE_ROW_SHAPE_CHART",
        "joint_tangent_radius": "1e-310",
        "joint_inverse_bound_at_anchor_on_chosen_complement": "1e170",
        "normalized_charge_positivity_condition": "I_* > 2e-248, or shrink radius below I_* / (4 * finite_first)",
        "shape_drift_and_residence": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (TRACE, FINITE, LIFT))
