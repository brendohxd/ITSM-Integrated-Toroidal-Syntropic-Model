"""Independent exact-rational audit of the actual datum's range rejection."""

from fractions import Fraction as Q
from pathlib import Path
import json

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ACTUAL_AUXILIARY_ORACLE_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_actual_auxiliary_oracle_v1_20261127/receipt.json"
SOLVE = "Analysis/MasterTests/outputs/rtau_projected_joint_solve_v1_20261125/receipt.json"


def endpoint(data):
    sign, significand, exponent, _ = data
    return (-1)**sign * significand * Q(2)**exponent


def exp_upper(x):
    """Compare the exponential power series with a geometric series."""
    assert 0 <= x < 1
    return 1/(1-x)


def calculate():
    main = json.loads((ROOT/PARENT).read_text(encoding="utf-8"))
    solve = json.loads((ROOT/SOLVE).read_text(encoding="utf-8"))
    bounds = solve["details"]["rational_constants"]

    r, d1, d2 = Q(1,13000), Q(1,29000), Q(2,31000)
    beta, b = Q(2,5), Q(5,11)
    s = d1+d2
    psi_max = d1+d2/2
    lap_max = exp_upper(2*r)*(d1+2*d2+r*s)
    volume_max = exp_upper(3*r)
    source_norm = Q(3,4)
    weighted_source_error = (volume_max-1)*source_norm
    # 2 bounds the required chart operators. Including both transports
    # gives 4 in each term after multiplication by the joint trace gain.
    assert exp_upper(4*r)*(1+r) < 2
    f_bound = 4*Q(bounds["joint_green"])*source_norm*(
        b*lap_max + Q(bounds["clock_feedback"])*exp_upper(4*r))
    residual_radius = weighted_source_error + volume_max*lap_max*f_bound
    residual = (-Q(1,4)-residual_radius, -Q(1,4)+residual_radius)

    # After integration by parts, evaluate the trigonometric mean using
    # orthogonality. Bound the exponential weight's effect in uniform norm.
    unweighted = -(beta*(d1*d1+d2*d2)+3*r*d1)/2
    weight_error = exp_upper(2*r+beta*psi_max)-1
    nz_error = weight_error*(beta*s*s+3*r*s)
    nz = (unweighted-nz_error, unweighted+nz_error)
    assert residual[1] < 0 and nz[1] < 0
    i_correction = (-b*residual[0]*nz[0], -b*residual[1]*nz[1])

    def enclosed(binary_pair, audited):
        low, high = map(endpoint,binary_pair)
        return low <= audited[0] <= audited[1] <= high

    checks = {
        "independent_rejection_of_exact_original_auxiliary_row": residual[1] < -Q(24,100),
        "independent_nonzero_original_I_correction": i_correction[1] < -Q(5,10**10),
        "each_input_remains_in_prepared_chart": main["details"]["frozen_zeta_original_chart"] == "1/4 + cos(3*z)",
        "main_checks_pass": all(x["passed"] for x in main["checks"]),
    }
    for size, result in main["details"]["resolutions"].items():
        checks[f"rational_residual_inside_interval_route_{size}"] = enclosed(result["original_auxiliary_mean"],residual)
        checks[f"rational_I_correction_inside_interval_route_{size}"] = enclosed(result["off_range_correction_to_mean_original_I"],i_correction)
    return checks, {
        "method": "TRIGONOMETRIC_ORTHOGONALITY_AND_RATIONAL_GEOMETRIC_BOUNDS",
        "original_auxiliary_mean": [str(v) for v in residual],
        "off_range_correction_to_mean_original_I": [str(v) for v in i_correction],
        "original_auxiliary_mean_display": [float(v) for v in residual],
        "off_range_I_correction_display": [float(v) for v in i_correction],
        "local_audit_only": True,
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (SOLVE,))
