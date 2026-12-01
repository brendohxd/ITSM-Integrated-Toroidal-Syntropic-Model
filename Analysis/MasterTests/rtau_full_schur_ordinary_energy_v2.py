"""Check the full Schur coordinate change and ordinary Ward pullback."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_FULL_SCHUR_ORDINARY_ENERGY_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_buffered_fast_projection_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_BUFFERED_FAST_PROJECTION_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_ORDINARY_MIXED_TANGENT_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_FULL_MIXED_TANGENT_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
))


def calculate():
    trace = sp.Matrix([[2, 3, -1]])
    old_section = sp.Matrix([1, 0, 1])
    old_free = sp.Matrix([[0, 1], [1, 0], [0, 0]])
    projection = sp.Matrix([[0, 1, 3], [1, 0, 2]])
    frame_momentum = sp.Matrix([[1, 2]])
    free, momentum = (sp.Matrix(sp.symbols(pair)) for pair in ("x y", "p r"))
    lower = sp.Symbol("g")
    trace_gradient = (frame_momentum*momentum + sp.Matrix([lower]) - trace*old_free*free)[0]
    trace_gradient /= (trace*old_section)[0]
    raw = old_free*free+old_section*trace_gradient
    A = projection*(sp.eye(3)-old_section*trace/(trace*old_section)[0])*old_free
    B = projection*old_section*frame_momentum/(trace*old_section)[0]
    reconstructed = A*free+B*momentum+projection*old_section*lower/(trace*old_section)[0]

    H = sp.diag(2, 3, 1)
    symmetric_flux = sp.Matrix([[2, 1, 0], [1, 5, 0], [0, 0, 4]])
    old_velocity = H.inv()*symmetric_flux
    local_change = sp.Matrix([[2, 1, 0], [0, 1, 0], [0, 0, 1]])
    new_velocity = local_change.inv()*old_velocity*local_change
    symmetrizer = local_change.T*H*local_change

    metric = sp.Matrix([[8, 1, 2], [1, 6, -1], [2, -1, 4]])
    Eo, Ef = sp.eye(3)[:, :2], sp.eye(3)[:, 2:]
    fast_high = sp.Matrix([[1, 2, 1]])
    trial_trace = fast_high*Eo
    fast_inverse = (fast_high*Ef).inv()
    high_zero = Eo-Ef*fast_inverse*trial_trace
    C = Ef.T*metric*high_zero
    Mf = Ef.T*metric*Ef
    original = Eo.T*metric*Eo-Eo.T*metric*Ef*Mf.inv()*Ef.T*metric*Eo
    shifted = high_zero.T*metric*high_zero-C.T*Mf.inv()*C

    return {
        "nonconformal_trace_and_fixed_source_graph_have_same_local_map": (
            (projection*raw-reconstructed).applyfunc(sp.expand) == sp.zeros(2, 1) and A.det() != 0
            and sp.expand((trace*raw-frame_momentum*momentum)[0]-lower) == 0
        ),
        "physical_reference_change_symmetrizes_the_exact_ordinary_principal": (
            symmetrizer*new_velocity == local_change.T*symmetric_flux*local_change
            and symmetrizer*new_velocity == (symmetrizer*new_velocity).T
        ),
        "positive_density_weight_retains_its_scalar_transport": (
            new_velocity[2, 2] == old_velocity[2, 2] and new_velocity[2, :2] == sp.zeros(1, 2)
        ),
        "zero_high_fast_trial_keeps_cross_term_and_exact_full_schur": (
            fast_high*high_zero == sp.zeros(1, 2) and C != sp.zeros(1, 2)
            and shifted == original
        ),
    }, {
        "scope": "FULL_SCHUR_ORDINARY_WARD_PRINCIPAL_AND_CONDITIONAL_BUFFERED_H2_ENERGY",
        "nonlinear_lifespan_and_physical_interval": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
