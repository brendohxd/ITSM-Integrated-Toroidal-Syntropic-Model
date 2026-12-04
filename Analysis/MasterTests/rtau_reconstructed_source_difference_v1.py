"""Exact periodic controls for the reconstructed lapse and shift differences."""

from pathlib import Path

from sympy import Matrix, Rational, cos, diag, integrate, pi, simplify, sin, symbols

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_RECONSTRUCTED_SOURCE_DIFFERENCE_V1_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_coupled_fast_source_difference_v1_20261204/receipt.json"


def calculate():
    z = symbols("z", real=True)

    def mean(expr):
        return integrate(expr.expand(), (z, 0, 2*pi))/(2*pi)

    bar_x, bar_p = 2+cos(z), 3+sin(z)
    jx, jp = 4+cos(z), 2+sin(z)
    ix, ip = mean(bar_x*jx), mean(bar_p*jp)
    target = Rational(5, 2)
    nx, np = target*bar_x/ix, target*bar_p/ip
    lapse_difference = target*(bar_x-bar_p)/ix - np*(ix-ip)/ix

    kx, kp = diag(2+cos(z), 2, 3), diag(2+sin(z), 3, 4)
    ux, up = Matrix([cos(z), sin(z), 2]), Matrix([sin(z), cos(z), 1])
    r = diag(1, 1, Rational(1, 2))
    mx, mp = kx.applyfunc(mean), kp.applyfunc(mean)
    dx = mx.inv()*(kx*r*ux).applyfunc(mean)
    dp = mp.inv()*(kp*r*up).applyfunc(mean)
    finite = mx.inv()*(kx*r*(ux-up)+(kx-kp)*(r*up-dp)).applyfunc(mean)
    gradient = kx*(finite-r*(ux-up))+(kx-kp)*(dp-r*up)
    direct = kx*(dx-r*ux)-kp*(dp-r*up)
    return {
        "lapse_difference_preserves_the_same_charge": (
            simplify(lapse_difference-nx+np) == 0 and mean(nx*jx) == mean(np*jp) == target
        ),
        "lapse_normalization_correction_is_nonzero": ix != ip,
        "weighted_finite_modulus_difference_matches_direct_solve": finite == dx-dp,
        "shift_difference_matches_and_requires_finite_partner": (
            (gradient-direct).applyfunc(simplify) == Matrix.zeros(3, 1)
            and gradient.applyfunc(mean) == Matrix.zeros(3, 1)
            and (gradient-kx*finite).applyfunc(mean) != Matrix.zeros(3, 1)
        ),
    }, {
        "scope": "EXACT_CHARGE_AND_WEIGHTED_PERIODIC_SHIFT_DIFFERENCES",
        "propagated_norm_and_finite_projection": "OPEN",
        "actual_chart_transition": "NOT_CERTIFIED",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_CLOCK_MEAN_ELIMINATION_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_PLANAR_GAUGE_DOMAIN_V3_REPORT_2026-11-19.md",
        GATE + "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
    ))
