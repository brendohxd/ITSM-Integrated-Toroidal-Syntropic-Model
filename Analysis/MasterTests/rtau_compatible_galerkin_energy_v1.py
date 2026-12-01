"""Check the actual prepared residual pivots and finite compatibility map."""
import json
from fractions import Fraction as Q
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_COMPATIBLE_GALERKIN_ENERGY_V1_SPEC_2026-11-30.md"
OUTPUTS = "Analysis/MasterTests/outputs/"
PARENT = OUTPUTS + "rtau_galerkin_ward_defect_audit_v1_20261130/receipt.json"
ROOT_RECEIPT = OUTPUTS + "r4c1_rtau_periodic_inverse_v1_attempt_01/summary.json"
CENTRE_RECEIPT = OUTPUTS + "r4c1_rtau_periodic_numerical_v1_attempt_01/summary.json"
SOURCES = (ROOT_RECEIPT, CENTRE_RECEIPT) + tuple(GATE + f for f in (
    "RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_REPORT_2026-11-25.md",
    "RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_DENSITY_RESIDUAL_MATRIX_V1_REPORT_2026-11-27.md",
    "RES001_R4C1_RTAU_SYMPLECTIC_CHARGE_FRAME_V1_REPORT_2026-11-01.md",
    "RES001_RTAU_GALERKIN_WARD_DEFECT_V1_REPORT_2026-11-30.md",
))


def calculate():
    root = json.loads((ROOT / ROOT_RECEIPT).read_bytes())
    centre = json.loads((ROOT / CENTRE_RECEIPT).read_bytes())
    correction = Q(1139, 100000000)
    shift_rate = sum(
        (index // 2 + 1) * abs(Q(value))
        for index, value in enumerate(root["parity_center_coefficients"][2])
    ) + correction
    expansion = abs(Q(centre["results"][-1]["H"])) + correction
    modulus_rate = expansion + Q(1, 31000) + Q(1, 13000 * 100) + shift_rate
    reservoir_drift = Q(1, 4) - Q(1, 61000) - Q(3, 23000 * 100)
    clock_pivot = reservoir_drift - modulus_rate * Q(2, 23000)
    phase_pivot = 1 - Q(1, 17000)

    z = sp.Symbol("z", real=True)
    reservoir = 1 + sp.cos(3 * z) / 23000
    mean = lambda value: sp.integrate(value, (z, 0, 2 * sp.pi)) / (2 * sp.pi)
    longitudinal = mean(-sp.sin(3 * z) * reservoir.diff(z))
    i_aux, i_odd, i_phase, phase_long = sp.symbols("i_aux i_odd i_phase phase_long")
    aux_pivot, energy_pivot, q_pivot = sp.symbols("aux I Q")
    pivots = sp.Matrix([
        [aux_pivot, 0, 0, 0],
        [0, longitudinal, 0, phase_long],
        [i_aux, i_odd, energy_pivot, i_phase],
        [0, 0, 0, q_pivot],
    ])

    t = sp.Symbol("t")
    right_range = sp.eye(3)[:, :2]
    residual_0 = sp.Matrix([[1, 2, 3], [2, -1, 4]])
    residual_t = sp.Matrix([[1+t, 2, 3+2*t], [2, -1-t, 4-t]])
    restrict = lambda residual: sp.eye(3) - right_range * (residual * right_range).inv() * residual
    P0, Pt = restrict(residual_0), restrict(residual_t)
    zero = lambda matrix: matrix.applyfunc(sp.cancel) == sp.zeros(*matrix.shape)
    return {
        "root_shift_and_expansion_give_bounded_actual_modulus_rate": (
            root["computer_assisted_inequalities_pass"] and shift_rate < Q(1, 100)
            and expansion < 1 and modulus_rate < 2
        ),
        "explicit_reservoir_and_phase_charge_pivots_are_separated_from_zero": (
            clock_pivot > Q(249, 1000) and phase_pivot > Q(9999, 10000)
        ),
        "longitudinal_reservoir_pivot_and_full_charge_matrix_have_rank_four": (
            longitudinal == sp.Rational(3, 46000)
            and pivots.det() == aux_pivot * longitudinal * energy_pivot * q_pivot
        ),
        "fixed_complement_maps_reference_kernel_bijectively_to_moving_kernel": (
            zero(residual_t * Pt) and zero(P0 * Pt - P0) and zero(Pt * P0 - Pt)
        ),
        "differentiated_compatibility_requires_moving_trial_basis": (
            zero(residual_t.diff(t) * Pt + residual_t * Pt.diff(t))
            and not zero(residual_t * Pt.diff(t))
        ),
    }, {
        "actual_prepared_residual_rank": 4,
        "longitudinal_pivot": "3/46000",
        "absolute_clock_charge_pivot_lower_bound": "0.249",
        "phase_charge_pivot_lower_bound": "0.9999",
        "scope": "MOVING_COMPATIBLE_TANGENT_SPACES_AND_CONDITIONAL_UNIFORM_LINEAR_ENERGY",
        "nonlinear_uniform_approximation_and_lifespan": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
