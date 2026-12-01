"""Check the actual prepared nodal cross coefficient and finite energy Schur row."""
from fractions import Fraction as Q
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_ORDINARY_EDGE_SCHUR_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_discrete_fast_recovery_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_NORMAL_FORM_TIME_DRIFT_V1_REPORT_2026-11-14.md",
    "RES001_RTAU_RECIPROCAL_MIXED_CORE_V1_REPORT_2026-11-29.md",
    "RES001_RTAU_MIXED_PRINCIPAL_ASSEMBLY_V1_REPORT_2026-11-04.md",
))


def calculate():
    p, vx, vy, h, K, A = sp.symbols("p vx vy h K A", positive=True)
    norm = h * sp.sqrt(vx**2+vy**2)
    force = K*(1+norm**2)*p**2/2 - A*(p*norm)**3
    target = h**2*vx*(2*K*p-9*A*p**2*norm)
    q_derivative = force.diff(p, vx)
    denominator = force.diff(p, 2)
    p_lo, p_hi, r_hi = Q(19, 100), Q(21, 100), Q(1, 10000)
    low_metric, high_metric = Q(99, 100), Q(101, 100)
    low_mass = 3-6*Q(2, 7)*p_hi*r_hi**3
    high_mass = 3*(1+r_hi**2)
    low_scale = low_metric**2*(6*p_lo-9*Q(2, 7)*p_hi**2*r_hi)/high_mass
    high_scale = high_metric**2*6*p_hi/low_mass

    usual = sp.diag(5, 7)
    fast = sp.Matrix([[4, 1], [1, 3]])
    mix = sp.Matrix([[1, 2], [-1, 0]])
    G = usual.row_join(mix).col_join(mix.T.row_join(fast))
    ordinary = sp.eye(4)[:, :2]
    fast_basis = sp.eye(4)[:, 2:]
    fast_projection = fast_basis*fast.inv()*fast_basis.T*G
    lift = (sp.eye(4)-fast_projection)*ordinary
    schur = usual-mix*fast.inv()*mix.T
    rhs = sp.Matrix([1, 2, 4, -3])

    return {
        "exact_nodal_force_temporal_and_frame_derivatives": (
            sp.simplify(q_derivative-target) == 0
            and sp.simplify(denominator-(K*(1+norm**2)-6*A*p*norm**3)) == 0
        ),
        "actual_prepared_cross_coefficient_separated_at_two_nodes": (
            Q(37, 100) < low_scale < high_scale < Q(43, 100)
            and 3*Q(37, 100)*Q(9, 10) > Q(43, 100)*Q(11, 10)
        ),
        "nodal_bounds_include_full_temporal_mass_and_graph_weight": (
            (Q(9, 10)/Q(98, 100)/low_metric)**2 < 3/high_mass
            and (Q(11, 10)/Q(102, 100)/high_metric)**2 > 3/low_mass
            and (Q(1, 5)-Q(1, 47000))/high_metric > p_lo
            and (Q(1, 5)+Q(1, 47000))/low_metric < p_hi
        ),
        "finite_schur_mass_and_lift_equal_full_energy_elimination": (
            lift.T*G*lift == schur
            and lift.T*G*fast_basis == sp.zeros(2)
            and schur.inv()*lift.T*G*rhs == rhs[:2, :]
        ),
    }, {
        "scope": "ACTUAL_ORDINARY_FAST_METRIC_COEFFICIENT_AND_FINITE_SCHUR_TRANSFER",
        "higher_ordinary_projected_energy": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
