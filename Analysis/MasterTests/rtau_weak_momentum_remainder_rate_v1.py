"""Check the unspecialized momentum lift and the prepared feedback bound."""
from fractions import Fraction
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_WEAK_MOMENTUM_REMAINDER_RATE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_material_geometry_rate_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_MOMENTUM_RATE_LIFT_V1_REPORT_2026-11-04.md",
    "RES001_RTAU_LONGITUDINAL_LIFT_DRIFT_V1_REPORT_2026-11-27.md",
    "RES001_RTAU_MATERIAL_GEOMETRY_RATE_V1_REPORT_2026-11-30.md",
))


def calculate():
    entries = sp.symbols("hxx hxy hxz hyy hyz hzz")
    hxx, hxy, hxz, hyy, hyz, hzz = entries
    h = sp.Matrix([[hxx, hxy, hxz], [hxy, hyy, hyz], [hxz, hyz, hzz]])
    shift_gradient = sp.Matrix(sp.symbols("Tx Ty Tz"))
    jacobian = sp.zeros(3)
    jacobian[:, 2] = shift_gradient
    lie_gradient = jacobian.T*h+h*jacobian
    eliminated_contraction = sp.Matrix(
        [lie_gradient[0, 2], lie_gradient[1, 2], lie_gradient[2, 2]]
    )
    E = eliminated_contraction.jacobian(shift_gradient).T
    t = sp.Symbol("t", real=True)
    J, rho, datum, elliptic, remainder = (
        sp.Function(name)(t) for name in ("projection", "source", "known", "feedback", "remainder")
    )
    residual = remainder-elliptic*remainder-J*rho-datum
    rate = (
        (1-elliptic)*sp.diff(remainder,t)-sp.diff(elliptic,t)*remainder
        -sp.diff(J,t)*rho-J*sp.diff(rho,t)-sp.diff(datum,t)
    )
    lam = Fraction(1, 13000)
    positive_inverse_cap = 1/(1-2*lam)
    spatial_rate_cap = 2*lam*positive_inverse_cap
    projection_cap = positive_inverse_cap*(1+2*positive_inverse_cap**2)
    return {
        "eliminated_gradient_contractions_retain_full_nonconformal_metric": E == h*sp.diag(1,1,2),
        "omitting_off_diagonal_metric_would_change_the_symbol": E[0,2] == 2*hxz and E[1,2] == 2*hyz,
        "prepared_geometry_rate_has_strict_cap": spatial_rate_cap < Fraction(1,6400),
        "prepared_mean_normalized_feedback_has_strict_neumann_bound": (
            projection_cap*spatial_rate_cap < Fraction(1,2000)
        ),
        "rate_of_feedback_and_rate_of_weighted_projection_are_both_retained": (
            sp.expand(sp.diff(residual,t)-rate) == 0
            and sp.expand(sp.diff(residual,t)-rate-sp.diff(elliptic,t)*remainder) != 0
        ),
    }, {
        "scope": "ORIGINAL_MOMENTUM_REMAINDER_WEAK_RATE_ON_COMPATIBLE_DATA",
        "prepared_feedback_norm_strict_upper": "0.0005",
        "trace_rate_and_background_persistence": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
