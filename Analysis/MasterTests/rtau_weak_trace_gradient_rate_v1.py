"""Check the planar curvature coordinate and compensated trace gradient."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_WEAK_TRACE_GRADIENT_RATE_V1_SPEC_2026-11-30.md"
PARENT = (
    "Analysis/MasterTests/outputs/"
    "rtau_weak_momentum_remainder_rate_audit_v1_20261130/receipt.json"
)
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_WEAK_MOMENTUM_REMAINDER_RATE_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md",
    "RES001_RTAU_STRONG_RECONSTRUCTION_BUNDLE_V1_REPORT_2026-11-04.md",
    "RES001_RTAU_COMPENSATED_TRACE_RATE_V2_REPORT_2026-11-27.md",
    "RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md",
))


def calculate():
    z, t = sp.symbols("z t", real=True)

    def D(value):
        return sp.diff(value,z)

    row = sp.Matrix([sp.Function(name)(t,z) for name in ("row1","row2")])
    section = sp.Matrix([sp.Function(name)(t,z) for name in ("section1","section2")])
    free = sp.Matrix([sp.Function(name)(t,z) for name in ("free1","free2")])
    a2 = row.dot(section)
    projection = sp.eye(2)-section*row.T/a2
    kernel = projection*free
    f, a1, a0 = (sp.Function(name)(t,z) for name in ("f","a1","a0"))
    b = sp.Matrix([sp.Function("b"+str(i))(t,z) for i in range(3)])
    p = sp.Matrix([sp.Function("p"+str(i))(t,z) for i in range(3)])
    leading = b.dot(p)/a2
    g = D(f)-leading
    source = a2*D(D(f))+a1*D(f)+a0*f-D(b.dot(p))
    reduced_row = source-a1*g-a0*f+(D(a2)-a1)*leading
    return {
        "curvature_kernel_preserves_the_original_configuration": all(
            sp.cancel(v) == 0 for v in section*row.dot(free)/a2+kernel-free
        ),
        "curvature_kernel_removes_second_free_derivative_by_exact_product_rule": (
            sp.cancel(row.dot(D(D(kernel)))+2*D(row).dot(D(kernel))+D(D(row)).dot(kernel)) == 0
        ),
        "time_differentiated_projection_retains_moving_curvature_row": (
            sp.cancel(row.dot(sp.diff(kernel,t))+sp.diff(row,t).dot(kernel)) == 0
            and sp.cancel(sp.diff(row,t).dot(kernel)) != 0
        ),
        "compensation_holds_for_all_three_momentum_derivative_columns": (
            sp.cancel(a2*D(g)-reduced_row) == 0
            and sp.cancel(sp.diff(a2*D(g)-reduced_row,t)) == 0
        ),
    }, {
        "scope": "CONDITIONAL_MOVING_CURVATURE_TRACE_GRADIENT_RATE",
        "original_range_and_charge_persistence": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
