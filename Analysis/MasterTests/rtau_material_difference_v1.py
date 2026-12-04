"""Check the exact material-source split and weighted slope normalization."""

from pathlib import Path

from sympy import Function, cos, expand, pi, sin, symbols, integrate, trigsimp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_MATERIAL_DIFFERENCE_V1_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_displaced_fast_error_v1_20261204/receipt.json"


def calculate():
    z = symbols("z", real=True)
    ax, ap, bx, bp, sx, sp, tx, tp, zx, zp = [
        Function(name)(z) for name in "ax ap bx bp sx sp tx tp zx zp".split()
    ]
    direct = -tx*zx + tp*zp - ax*(bx*sx).diff(z) + ap*(bp*sp).diff(z)
    split = (-tx*(zx-zp) - (tx-tp)*zp - ax*(bx*(sx-sp)+(bx-bp)*sp).diff(z)
             - (ax-ap)*(bp*sp).diff(z))

    # Two smooth positive geometries with distinct normalized slopes.
    inverse_x = 2 + cos(z)
    volume_x = 1/inverse_x
    volume_p = 1
    slope_x = sin(z) + cos(z)
    slope_p = 2*sin(z)
    delta_flux = volume_x*slope_x - volume_p*slope_p
    mean_flux = integrate(delta_flux, (z, 0, 2*pi))/(2*pi)
    primitive = delta_flux - mean_flux
    unnormalized = primitive - (volume_x-volume_p)*slope_p
    weighted_mean = integrate(expand(inverse_x*unnormalized).simplify(), (z, 0, 2*pi))/(4*pi)
    recovered = inverse_x*(unnormalized-weighted_mean)
    return {
        "exact_material_difference_keeps_both_rate_and_coefficient_fluxes": expand(direct-split) == 0,
        "weighted_primitive_recovers_slope_in_two_distinct_geometries": trigsimp(recovered-slope_x+slope_p) == 0,
        "dropping_integration_constant_fails_same_periodic_control": weighted_mean != 0,
    }, {
        "scope": "MATERIAL_COMMUTATOR_AND_WEIGHTED_SLOPE_DIFFERENCE",
        "coupled_material_metric_rate_difference": "OPEN_IN_PROPAGATED_NORM",
        "actual_chart_transition": "NOT_CERTIFIED",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_MATERIAL_GEOMETRY_RATE_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_TIME_TANGENT_FAST_RECOVERY_V1_REPORT_2026-11-30.md",
    ))
