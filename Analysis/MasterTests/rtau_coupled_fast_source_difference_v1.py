"""Independent exact controls of the affine and canonical subtractions."""

from pathlib import Path

from sympy import Function, Matrix, Rational, cos, expand, sin, symbols

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_COUPLED_FAST_SOURCE_DIFFERENCE_V1_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_material_difference_v1_20261204/receipt.json"


def calculate():
    mx, mp = Matrix([[3, 1], [1, 2]]), Matrix([[2, 1], [1, 4]])
    bx, bp = Matrix([1, 2]), Matrix([3, -1])
    pix, pip = Matrix([5, 7]), Matrix([2, 3])
    nx, np = Rational(5, 4), Rational(4, 5)
    extraction = Matrix([[2, 0]])
    yx, yp = mx.inv()*(pix-bx), mp.inv()*(pip-bp)
    affine = nx*extraction*mx.inv()*(pix-pip-bx+bp-(mx-mp)*yp)
    lapse = (nx-np)*extraction*yp

    z = symbols("z", real=True)
    dx, dp = 2+cos(z), 2+sin(z)
    zx, zp = sin(2*z), cos(3*z)
    current = (dx*zx.diff(z)).diff(z) - (dp*zp.diff(z)).diff(z)
    decomposed = (dx*(zx-zp).diff(z, 2)+(dx-dp)*zp.diff(z, 2)
                  +dx.diff(z)*(zx-zp).diff(z)+(dx-dp).diff(z)*zp.diff(z))

    hx, hp = mx, mp
    ex, ep = Matrix([3, 5]), Matrix([2, -1])
    etax, etap = hx*ex+bx, hp*ep+bp
    finite_difference = hx.inv()*(etax-etap-bx+bp-(hx-hp)*ep)
    return {
        "material_rate_retains_full_legendre_and_lapse_differences": nx*extraction*yx-np*extraction*yp == affine+lapse,
        "freezing_lapse_fails_the_control": lapse != Matrix.zeros(1, 1),
        "original_finite_mean_equation_recovers_difference": finite_difference == ex-ep,
        "canonical_current_difference_keeps_predictor_second_derivative": expand(current-decomposed) == 0,
    }, {
        "scope": "EXACT_SOURCE_SUBTRACTIONS_AND_CONDITIONAL_SPATIAL_ORDERS",
        "propagated_reconstruction_and_differentiated_energy": "OPEN",
        "actual_chart_transition": "NOT_CERTIFIED",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_CLOCK_MEAN_ELIMINATION_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md",
    ))
