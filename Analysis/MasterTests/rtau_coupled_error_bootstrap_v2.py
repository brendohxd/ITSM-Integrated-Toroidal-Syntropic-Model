"""Exact controls of spatial absorption and the coupled comparison system."""

from pathlib import Path

from sympy import Matrix, expand, simplify, symbols

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_COUPLED_ERROR_BOOTSTRAP_V1_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_coupled_error_bootstrap_v1_20261204/receipt.json"


def calculate():
    a, b, cf, e, w, o, defect, yf = symbols("A B Cf E W O delta Yf", positive=True)
    epsilon = 1/(2*b*(1+a))
    intermediate = epsilon*yf+cf*e/(4*epsilon)
    ordinary = a*(o+e+intermediate)
    fast = b*(w+defect+e+ordinary+intermediate)
    absorbed = 2*b*(w+defect+a*o+(1+a)*(1+cf/(4*epsilon))*e)

    h, j, l, m, cv, k = symbols("a b c d Cv K", nonnegative=True)
    fv, fo = symbols("Fv Fo", nonnegative=True)
    strong = k*(e+w+o+defect)
    work = Matrix([cv*w, h*w+j*(strong+e)+fv, l*o+m*(strong+e)+fo])
    matrix = Matrix([[0, cv, 0], [j*(1+k), h+j*(1+k), j*(1+k)],
                     [m*(1+k), m*(1+k), l+m*(1+k)]])
    external = Matrix([0, fv+j*k*defect, fo+m*k*defect])
    defect_in_velocity = Matrix([0, 1, 0])
    return {
        "ordinary_and_fast_absorption_requires_no_small_off_diagonal_constant": simplify(2*fast-yf-absorbed) == 0,
        "matrix_majorizes_both_work_rows_with_explicit_nonnegative_slack": (
            (matrix*Matrix([e, w, o])+external-work).applyfunc(expand) == Matrix([0, j*(w+o), m*(w+o)]).applyfunc(expand)
        ),
        "velocity_forcing_reaches_weak_state_only_through_time_integration": (
            defect_in_velocity[0] == 0 and (matrix*defect_in_velocity)[0] == cv
        ),
        "strong_recovery_can_receive_velocity_forcing_directly": absorbed.diff(w) == 2*b,
    }, {
        "scope": "CONDITIONAL_COUPLED_FORCED_SPATIAL_RECOVERY_AND_ENERGY_CRITERION",
        "actual_chart_transition": "NOT_CERTIFIED",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_PLANAR_LOCAL_EXISTENCE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_FULL_SCHUR_ORDINARY_ENERGY_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_COUPLED_FAST_SOURCE_DIFFERENCE_V1_REPORT_2026-12-04.md",
        GATE + "RES001_RTAU_RECONSTRUCTED_SOURCE_DIFFERENCE_V1_REPORT_2026-12-04.md",
    ))
