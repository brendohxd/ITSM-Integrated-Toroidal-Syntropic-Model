"""Exact control of fast rate order versus graph-energy cancellation."""

from fractions import Fraction as Q
from pathlib import Path

from sympy import Matrix, diag, symbols

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_FAST_DEFECT_ORDER_V1_REPORT_2026-12-04.md"
PARENT = OUT + "rtau_higher_static_predictor_v1_20261204/receipt.json"


def calculate():
    c, d, k = symbols("c d k", positive=True)
    generator = k**2 * Matrix([[0, c], [-d, 0]])
    weight = diag(d, c)
    waves = (1, 8, 64)
    h4_to_h3_squared = [Q(n**4, 1+n*n) for n in waves]
    h4_to_h2_squared = [Q(n**4, (1+n*n)**2) for n in waves]
    recovery_h3_from_h1_squared = [Q((1+n*n)**2, n**4) for n in waves]
    return {
        "positive_pair_symmetrizer_cancels_energy_work_without_zeroing_generator": (
            weight*generator+generator.T*weight == Matrix.zeros(2)
            and generator.det() == c*d*k**4
        ),
        "one_extra_fast_derivative_does_not_bound_original_strong_rate": (
            h4_to_h3_squared[-1] > h4_to_h3_squared[-2] > 1
            and all(0 < gain < 1 for gain in h4_to_h2_squared)
        ),
        "rate_recovery_controls_nonzero_modes_and_keeps_constant_mode_separate": (
            all(1 < gain <= 4 for gain in recovery_h3_from_h1_squared)
            and generator.subs(k, 0) == Matrix.zeros(2)
        ),
    }, {
        "scope": "ORIGINAL_FAST_PRINCIPAL_ORDER_AND_FROZEN_MODE_CONTROLS",
        "one_extra_order_fast_rate_range": "H2",
        "direct_original_strong_defect_fast_range": "H3_NOT_CERTIFIED",
        "moving_error_recovery_and_physical_interval": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_UNIFORM_FAST_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_REPORT_2026-11-30.md",
    ))
