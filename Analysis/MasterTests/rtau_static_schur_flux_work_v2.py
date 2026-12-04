"""Check the full canonical variations against direct constrained elimination."""

from pathlib import Path

from sympy import Matrix, cos, expand, integrate, pi, simplify, sin, symbols

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_STATIC_SCHUR_FLUX_WORK_V1_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_static_schur_flux_work_v1_20261204/receipt.json"


def calculate():
    t, z = symbols("t z", real=True)
    a = Matrix([[3+t, 1], [1, 2]])
    b = Matrix([[1, t], [2, 1]])
    g = Matrix([[2, 1], [1, 3+t]])
    j = Matrix([t, 1])
    free_rate = Matrix([2+t, 0])
    gradient = Matrix([1+t, 2-t])
    offset_p, offset_flux = Matrix([t, 1]), Matrix([2*t, 3])
    current = Matrix([4+t])
    shift_gradient = (j.T*a*j).inv()*(current-j.T*(a*free_rate+b*gradient+offset_p))
    velocity = free_rate+j*shift_gradient
    momentum = a*velocity+b*gradient+offset_p
    flux = b.T*velocity+g*gradient+offset_flux

    def at_root(value):
        return value.subs(t, 0)

    rp = at_root(a.diff(t)*velocity+b.diff(t)*gradient+offset_p.diff(t))
    rf = at_root(b.T.diff(t)*velocity+g.diff(t)*gradient+offset_flux.diff(t))
    delta_u = at_root(a.inv())*(at_root(momentum.diff(t)-b*gradient.diff(t))-rp)
    delta_flux = at_root(b.T)*delta_u+at_root(g*gradient.diff(t))+rf

    ordinary = sin(z)+cos(2*z)
    lower_flux = cos(z)+2*sin(2*z)
    smoothing_output = sin(z)+cos(2*z)/2
    direct_work = integrate(expand(smoothing_output*lower_flux.diff(z)), (z, 0, 2*pi))
    parts_work = -integrate(expand(smoothing_output.diff(z)*lower_flux), (z, 0, 2*pi))
    return {
        "full_canonical_inverse_matches_differentiated_shift_elimination": (
            (delta_u-at_root(velocity.diff(t))).applyfunc(simplify) == Matrix.zeros(2, 1)
            and (delta_flux-at_root(flux.diff(t))).applyfunc(simplify) == Matrix.zeros(2, 1)
        ),
        "differentiated_finite_current_requires_shift_column_drift": (
            at_root((j.T*momentum).diff(t)) == at_root(current.diff(t))
            and at_root(j.diff(t).T*momentum) != Matrix.zeros(1, 1)
        ),
        "periodic_smoothing_work_transfers_the_flux_derivative": (
            ordinary != smoothing_output and direct_work == parts_work and direct_work != 0
        ),
    }, {
        "scope": "STATIC_ORDINARY_FLUX_TAILS_AND_SMOOTHING_WORK",
        "replaced_common_energy_cap": False,
        "actual_chart_transition": "NOT_CERTIFIED",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md",
        GATE + "RES001_RTAU_FULL_SCHUR_ORDINARY_ENERGY_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_TRANSITION_BUDGET_V2_REPORT_2026-12-04.md",
    ))
