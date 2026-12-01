"""Check the geometry material commutators and normalized Green drift."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_MATERIAL_GEOMETRY_RATE_V1_SPEC_2026-11-30.md"
PARENT = (
    "Analysis/MasterTests/outputs/"
    "rtau_differentiated_geometry_remainder_audit_v1_20261130/receipt.json"
)
SOURCES = tuple(
    GATE + name for name in (
        "RES001_RTAU_DIFFERENTIATED_GEOMETRY_REMAINDER_V1_REPORT_2026-11-30.md",
        "RES001_RTAU_AUXILIARY_CLOCK_LIFT_V1_REPORT_2026-11-29.md",
        "RES001_RTAU_NONLOCAL_TRACE_DRIFT_V1_REPORT_2026-11-13.md",
        "RES001_RTAU_LOCAL_ENERGY_AND_BACKGROUND_V1_REPORT_2026-11-29.md",
        "RES001_R4C1_RTAU_INITIAL_ACCELERATION_V1_REPORT_2026-11-01.md",
    )
)


def calculate():
    z, t = sp.symbols("z t", real=True)
    v, V, S, e, chi = (sp.Function(name)(t, z) for name in ("v", "V", "S", "e", "chi"))

    def D(value):
        return sp.diff(value, z)

    def time(value):
        return sp.diff(value, t)

    def material(value, weight=0):
        return time(value)-S*D(value)-weight*D(S)*value

    def L(value):
        return -D(V*D(value))/v

    def zero(value):
        return sp.cancel(sp.expand(value.doit())) == 0

    theta = material(v, 1)/v
    stiffness_rate = material(V, -1)

    def first(value):
        return -theta*L(value)-D(stiffness_rate*D(value))/v

    second = (
        (theta**2-material(theta))*L(chi)
        +2*theta*D(stiffness_rate*D(chi))/v
        -D(material(stiffness_rate, -1)*D(chi))/v
    )
    explicit_first = material(L(chi))-L(material(chi))
    explicit_second = material(explicit_first)-first(material(chi))
    advection = S+e
    previous = time(L(chi))-L(time(chi))+L(advection*D(chi))-advection*D(L(chi))
    heat = sp.symbols("a0", real=True)
    h = sp.Function("h")(t, z)
    intrinsic = material(h, 2)
    intrinsic_rate = material(intrinsic, 2).subs(time(time(h)), heat+time(S)*D(h)+2*D(time(S))*h)

    # Weighted periodic integration by parts transports v, then the
    # projection term is the residual covariance with theta.
    projection_product = time(v*chi)-D(S*v*chi)
    return {
        "material_derivative_intertwines_scalar_and_density_gradient": zero(
            material(D(chi), 1)-D(material(chi))
        ),
        "first_nonconformal_material_commutator_is_exact": zero(explicit_first-first(chi)),
        "second_material_commutator_retains_both_drift_products": zero(explicit_second-second),
        "fixed_row_agrees_with_material_split_and_relative_advection": zero(
            previous-first(chi)-L(e*D(chi))+e*D(L(chi))
        ),
        "affine_euler_shift_rate_cancels_only_after_intrinsic_acceleration": (
            not sp.expand(intrinsic_rate).has(time(S), D(time(S)))
            and sp.expand(material(intrinsic, 2)).has(time(S), D(time(S)))
            and sp.expand(intrinsic_rate).coeff(heat) == 1
        ),
        "normalized_mean_rate_uses_material_flux_and_weight_rate": zero(
            projection_product-v*(material(chi)+theta*chi)
        ),
    }, {
        "scope": "BACKGROUND_GEOMETRY_COMMUTATOR_MATERIAL_RATE",
        "combined_geometry_and_ordinary_lift_inverse": "OPEN",
        "background_and_domain_persistence": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
