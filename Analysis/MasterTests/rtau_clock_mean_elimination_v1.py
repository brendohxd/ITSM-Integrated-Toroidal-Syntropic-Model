"""Exact compatibility identities for the R-tau clock mean."""

from pathlib import Path
import sympy as s

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_CLOCK_MEAN_ELIMINATION_V1_SPEC_2026-12-01.md"
PARENT = OUT + "rtau_fixed_ball_clock_exit_audit_v1_20261201/receipt.json"


def calculate():
    beta, mean, target, charge = s.symbols("beta mean target charge", positive=True)
    n, v, sigma, energy, b, z, auxiliary = s.symbols("n v sigma energy b z auxiliary")
    base_density = n * (v * (sigma - energy - b*z**2/2) - b*z*auxiliary)
    lapse = n * s.exp(-beta*mean)
    physical_density = lapse * (v * (sigma - energy - b*z**2/2) - b*z*auxiliary)
    log_mean = s.log(charge/target)/beta
    reduced = s.exp(-beta*log_mean)*charge
    shape_rate, shape_second = s.symbols("shape_rate shape_second")
    t = s.symbols("t")
    track = s.log((charge + t*shape_rate + t**2*shape_second/2)/target)/beta
    g = s.Matrix([[2, 1, -1], [0, 3, 1], [1, 0, 2]])
    left = s.Matrix([[1, 7, 3]])
    block = g.row_join(s.zeros(3, 1)).col_join(left.row_join(s.Matrix([[-beta*target]])))
    x = s.Matrix([3, 4, -1])
    tangent = x.col_join(left*x/(beta*target))
    return {
        "off_auxiliary_charge_scales_in_full_with_clock_mean": (
            s.expand(physical_density - s.exp(-beta*mean)*base_density) == 0
            and s.diff(physical_density, auxiliary) == -b*lapse*z
        ),
        "positive_signed_charge_unique_logarithmic_solution": (
            s.simplify(reduced - target) == 0
            and s.diff(s.exp(-beta*mean)*charge, mean).is_negative
        ),
        "reconstruction_retains_both_logarithmic_rate_terms": (
            s.simplify(track.diff(t).subs(t, 0) - shape_rate/(beta*charge)) == 0
            and s.simplify(track.diff(t, 2).subs(t, 0) -
                           (shape_second/charge - shape_rate**2/charge**2)/beta) == 0
        ),
        "three_row_shape_rank_and_original_four_row_rank_are_equivalent": (
            s.simplify(block.det() + beta*target*g.det()) == 0
            and block[:3, 3] == s.zeros(3, 1)
            and (block*tangent)[:3, :] == g*x
            and (block*tangent)[3] == 0
        ),
    }, {
        "scope": "EXACT_FIXED_CHARGE_CLOCK_MEAN_RECONSTRUCTION_ON_POSITIVE_PROJECTED_BRANCH",
        "shape_constraint_count": 3,
        "original_constraint_count": 4,
        "new_validated_domain_and_duration": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        GATE + "RES001_RTAU_FINITE_COMPATIBLE_RADIUS_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_FIXED_BALL_CLOCK_EXIT_V1_REPORT_2026-12-01.md",
        GATE + "RES001_R4C1_RTAU_CLOCK_FLUX_V1_REPORT_2026-11-01.md",
    ))
