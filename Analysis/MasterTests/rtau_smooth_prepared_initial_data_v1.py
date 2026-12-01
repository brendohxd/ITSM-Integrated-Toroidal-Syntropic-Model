"""Check the exact initial root margins and its local ODE reduction."""
import json
from fractions import Fraction
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_full_mixed_tangent_audit_v2_20261130/receipt.json"
ROOT_RECEIPT = "Analysis/MasterTests/outputs/r4c1_rtau_periodic_inverse_v1_attempt_01/summary.json"
SOURCES = (ROOT_RECEIPT,) + tuple(GATE + name for name in (
    "RES001_R4C1_RTAU_PERIODIC_INVERSE_V1_REPORT_2026-10-31.md",
    "RES001_R4C1_RTAU_INITIAL_ACCELERATION_V1_REPORT_2026-11-01.md",
    "RES001_R4C1_RTAU_CLOCK_IDENTITY_V2_REPORT_2026-11-01.md",
    "RES001_RTAU_PLANAR_GAUGE_DOMAIN_V3_REPORT_2026-11-19.md",
    "RES001_RTAU_FULL_MIXED_TANGENT_V1_REPORT_2026-11-30.md",
))


def binary_fraction(endpoint):
    sign, mantissa, exponent, _ = endpoint
    return (-1 if sign else 1) * mantissa * Fraction(2)**exponent


def calculate():
    certificate = json.loads((ROOT / ROOT_RECEIPT).read_bytes())
    cells = certificate["cell_enclosures"]
    shift_defect = max(binary_fraction(row[1]) for cell in cells for row in cell["shift_rows_binary"])
    shift_inverse = 15 / (1 - 15 * shift_defect)
    cusp_is_smooth = all(cell["force_domain_verified"] for cell in cells)
    normal_rate_lower = (
        Fraction(1, 5) - Fraction(1, 47000) - Fraction(1, 100) * Fraction(1, 10000)
    ) / Fraction(101, 100)
    boost_coefficient_lower = normal_rate_lower - Fraction(1, 2 * 10000**2)
    transverse_rest_lower = boost_coefficient_lower / 74000

    z = sp.Symbol("z")
    x, y = sp.symbols("x y")
    s = sp.Function("s")(z)
    density = (2 + z) * y**2 / 2 + z * x * y - x**3 / 6 + z * x
    held = {x: s, y: s.diff(z)}
    direct = density.diff(x).subs(held) - density.diff(y).subs(held).diff(z)
    K = density.diff(y, 2)
    H = density.diff(x) - density.diff(y, z) - density.diff(y, x) * y
    regular_ode = H / K

    return {
        "strict_initial_root_certificate_has_all_cells_and_original_domain": (
            len(cells) == 32 and cusp_is_smooth
            and certificate["computer_assisted_inequalities_pass"]
            and certificate["passed"] == certificate["total"]
            and binary_fraction(certificate["selfmap_margin_binary"][0]) > 0
        ),
        "full_shift_hessian_gap_from_outward_cell_endpoints": (
            shift_defect < Fraction(17, 8000) and shift_inverse < Fraction(31, 2)
        ),
        "whole_root_positive_rest_gradient_from_frozen_profiles": (
            normal_rate_lower > Fraction(19, 100)
            and transverse_rest_lower > Fraction(1, 400000)
        ),
        "original_euler_shift_equation_has_the_exact_regular_ode_form": (
            sp.expand(direct - (H - K * s.diff(z, 2)).subs(held)) == 0
        ),
        "holding_shift_value_fixed_in_spatial_divergence_is_rejected": (
            density.diff(y, x) * y != 0
            and sp.simplify(direct.subs(s.diff(z, 2), regular_ode.subs(held))) == 0
        ),
    }, {
        "strict_shift_hessian_inverse_sup_row_norm_bound": "15.5",
        "strict_force_Y_lower_bound": "1/160000000000",
        "scope": "SMOOTH_EXACT_PREPARED_INITIAL_DATA_AND_DECLARED_COMPATIBLE_TIME_JETS",
        "actual_evolution": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
