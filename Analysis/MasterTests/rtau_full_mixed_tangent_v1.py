"""Check the lifted reciprocal rows and mixed changes in operator composition."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_FULL_MIXED_TANGENT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_ordinary_mixed_tangent_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE + "RES001_RTAU_" + name + ".md" for name in (
    "ORDINARY_MIXED_TANGENT_V1_REPORT_2026-11-30",
    "AUXILIARY_CLOCK_LIFT_V1_REPORT_2026-11-29",
    "MATERIAL_GEOMETRY_RATE_V1_REPORT_2026-11-30",
    "ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30",
    "SECOND_FORCE_ROW_V1_REPORT_2026-11-30",
    "FREQUENCY_SPLIT_SECOND_CHANGE_V1_REPORT_2026-11-30",
    "RECIPROCAL_MIXED_CORE_V1_REPORT_2026-11-29",
    "ACTUAL_WEAK_RATE_COMPOSITION_V1_REPORT_2026-11-30",
    "WEAK_WARD_CHARGE_TRANSPORT_V1_REPORT_2026-11-30",
    "TIME_TANGENT_FAST_RECOVERY_V1_REPORT_2026-11-30",
))


def calculate():
    z, t = sp.symbols("z t")
    v, stiffness, j, a, b = (sp.Function(name)(z, t) for name in ("v", "V", "j", "a", "b"))
    x, y, phi = (sp.Function(name)(z, t) for name in ("x", "y", "phi"))
    r, s, mean = sp.symbols("r s mean")
    P_delta = lambda value: -(stiffness * value.diff(z)).diff(z)
    clock_operator = lambda value: P_delta(value) / v
    eta = (a.diff(t) - b * a.diff(z)) / a
    lift_source = clock_operator(phi) + mean
    first_raw = j * clock_operator(y) + j * lift_source + r
    first_new = j * clock_operator(y + phi) + j * mean + r
    second_raw = -a * P_delta(x) + b * y.diff(z) + eta * y + s
    second_new = (
        -a * P_delta(x) + b * (y + phi).diff(z) + eta * (y + phi) + s
        + phi.diff(t) - b * phi.diff(z) - eta * phi
    )

    # Real Fourier convention for one nonzero mode pair and the original mean.
    D = sp.Matrix([[0, 0, 0], [0, 0, 2], [0, -2, 0]])
    P = -D / 4
    M0 = sp.diag(1, 0, 0)
    kron = sp.kronecker_product
    A_fast = sp.Matrix([[0, 2], [-3, 0]])
    A = sp.diag(0, A_fast)
    B_diag = sp.diag(5, -2, -2)
    C = sp.Matrix([[0, 0, sp.Rational(1, 8)], [0, 0, 0], [sp.Rational(1, 7), 0, 0]])
    B = B_diag + C * A - A * C
    full = -kron(A, D**2) + kron(B, D)
    diagonal = -kron(A, D**2) + kron(B_diag, D)
    first = sp.eye(9) + kron(C, P)
    defect = kron(C * B - B_diag * C, sp.eye(3) - M0)
    W = sp.Matrix([[0, 0, 0], [7, 0, 0], [-3, 0, 0]])
    K = -sp.diag(0, A_fast.inv()) * W
    correction = kron(K, P**2)
    reverse = kron(W, sp.eye(3))
    advection_tail = kron(K * B_diag - B_diag * K, P)
    retained_mean = kron(W, M0)

    return {
        "green_lift_reconstructs_first_reciprocal_row_with_weighted_mean": (
            sp.expand(first_raw - first_new) == 0 and j * mean != 0
        ),
        "lift_rate_has_both_advection_and_normalization_subtractions": (
            sp.expand(second_new - second_raw - phi.diff(t)) == 0
            and sp.expand(b * phi.diff(z) + eta * phi) != 0
        ),
        "ordinary_forward_flux_retains_lift_derivative": (
            sp.expand((y + phi).diff(z) - phi.diff(z) - y.diff(z)) == 0
        ),
        "exact_first_change_keeps_reverse_local_and_primitive_defect": (
            first.det() != 0 and first * full - diagonal * first == defect
        ),
        "second_change_keeps_mean_and_advection_tail_after_reverse_cancellation": (
            correction**2 == sp.zeros(9)
            and correction * reverse == reverse * correction == sp.zeros(9)
            and correction * diagonal - diagonal * correction + reverse
                == retained_mean + advection_tail
            and retained_mean != sp.zeros(9)
        ),
    }, {
        "scope": "CONDITIONAL_FULL_MIXED_L2_H1_TANGENT_AND_SPATIAL_ENERGY_COMPOSITION",
        "actual_compatible_background_existence_and_residence": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
