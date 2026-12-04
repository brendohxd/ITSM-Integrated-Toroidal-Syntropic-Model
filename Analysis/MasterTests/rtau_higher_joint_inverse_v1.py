"""Exact controls for extra-order recovery and the unchanged complement."""

from pathlib import Path

from sympy import Matrix, Rational, cos, diff, expand, integrate, pi, sin, symbols

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_HIGHER_JOINT_INVERSE_V1_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_strong_chart_rate_gap_v1_20261204/receipt.json"


def calculate():
    n = symbols("n", nonnegative=True)
    # Square of the sum can be bounded using only the two squares.
    margin = expand(4 * ((1+n)**3 + n*n*(1+n)**2) - (1+n)**4)
    x = symbols("x", real=True)
    inverse_weight = 1 + cos(x)/3
    flux = cos(x) + sin(2*x)
    c = -integrate(inverse_weight * flux, (x, 0, 2*pi)) / (2*pi)
    corrected = inverse_weight * (flux+c)

    A = Matrix([[2, 1], [1, 3]])
    B = Matrix([[1, 0, -1], [2, 1, 0]])
    C = Matrix([[1, 2], [0, -1], [3, 1]])
    E = 4 * Matrix.eye(3)
    D = (E - C * A.inv() * B).inv()
    r = Matrix([2, -1])
    g = Matrix([1, 3, -2])
    y = D * (g - C * A.inv() * r)
    f = A.inv() * (r - B*y)
    return {
        "extra_order_fourier_recovery_fits_the_stated_factor": (
            margin == 3*n**4 + 8*n**3 + 10*n*n + 8*n + 3
        ),
        "original_weighted_constant_enforces_periodicity": (
            c == -Rational(1, 6)
            and integrate(corrected, (x, 0, 2*pi)) == 0
            and integrate(inverse_weight*flux, (x, 0, 2*pi)) != 0
            and expand(diff(corrected / inverse_weight - flux, x)) == 0
        ),
        "same_finite_shape_solve_recovers_both_original_rows": (
            A*f + B*y == r and C*f + E*y == g and B*y != Matrix.zeros(2, 1)
        ),
    }, {
        "scope": "EXTRA_ORDER_PERIODIC_RECOVERY_AND_FIXED_COMPLEMENT_CONTROLS",
        "numerical_high_inverse_norm_and_displaced_radius": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_STRONG_PROJECTED_INVERSE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_PREPARED_ORDINARY_EXTRA_ORDER_V1_REPORT_2026-12-04.md",
    ))
