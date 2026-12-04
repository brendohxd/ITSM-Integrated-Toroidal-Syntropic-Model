"""Check direct fixed-source extraction and the registered derivative budget."""

from fractions import Fraction as Q
from pathlib import Path

from sympy import Matrix, eye, symbols

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_DIRECT_REFERENCE_DEFECT_V1_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_finite_error_transfer_v1_20261204/receipt.json"


def calculate():
    t = symbols("t")
    residual = Matrix([[0, 1, 0]])
    column = Matrix([1, 1, 0])
    projection = eye(3)-column*residual
    kernel_velocity = Matrix([1, 0, 2])
    source_path = t*kernel_velocity+t**2*column
    original_source_rate = kernel_velocity+t*Matrix([1, 2, 3])
    defect = projection*(source_path.diff(t)-original_source_rate)

    projection_cap = 1+2*10**5*450000*10**50
    derivative_cap = projection_cap*64*2*10**300*2*10**3
    endpoint = Q(1, 10**401)
    return {
        "shape_correction_drops_out_of_the_affine_coordinate": projection*source_path == t*kernel_velocity,
        "differentiate_projected_rate_without_predictor_curvature": (
            defect.diff(t) == -projection*original_source_rate.diff(t)
            and source_path.diff(t, 2) != Matrix.zeros(3, 1)
        ),
        "three_row_projection_and_direct_derivative_caps": projection_cap < 10**61 and derivative_cap < 10**367,
        "integrated_cap_improves_while_chart_overlap_is_unresolved": (
            derivative_cap*endpoint < Q(1, 10**34)
            and Q(1, 10**34) < 10**28
            and Q(1, 10**34) > Q(5, 10**311)
        ),
    }, {
        "scope": "DIRECT_WEAK_REFERENCE_DEFECT_DERIVATIVE_ON_REGISTERED_PREDICTOR",
        "integral_upper_cap": "1e-34",
        "actual_chart_transition": "NOT_CERTIFIED",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_PREDICTOR_DEFECT_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_PREPARED_STRONG_RATE_V1_REPORT_2026-11-30.md",
    ))
