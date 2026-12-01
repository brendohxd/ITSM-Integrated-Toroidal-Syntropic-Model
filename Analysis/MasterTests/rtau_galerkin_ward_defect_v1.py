"""Verify the action Euler residual and forced spatial/clock Ward signs."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_GALERKIN_WARD_DEFECT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_smooth_prepared_initial_data_audit_v1_20261130/receipt.json"
SOURCES = tuple(GATE + name for name in (
    "RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_REPORT_2026-11-30.md",
    "RES001_R4C1_RTAU_CLOCK_IDENTITY_V2_REPORT_2026-11-01.md",
    "RES001_RTAU_WEAK_WARD_CHARGE_TRANSPORT_V1_REPORT_2026-11-30.md",
    "RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md",
))


def calculate():
    z, t = sp.symbols("z t")
    fields = lambda names: tuple(sp.Function(name)(z, t) for name in names.split())
    q, u, k, S = fields("q u k S")
    v, f, shift = sp.symbols("v f shift")
    material = v - shift * f
    density = (2 + q) * material**2 / 2 + q * material * f - 3 * f**2 / 2

    def evaluated(expression, velocity):
        return expression.subs({v: velocity, f: q.diff(z), shift: S}, simultaneous=True)

    nominal, actual = u, u + k
    fields_for_row = (q, f, v, shift)
    differences = [
        evaluated(density.diff(field), actual) - evaluated(density.diff(field), nominal)
        for field in fields_for_row
    ]
    delta_q, delta_gradient, delta_pi, delta_shift = differences
    nominal_pi = evaluated(density.diff(v), nominal)
    nominal_rhs = evaluated(density.diff(q), nominal) - evaluated(density.diff(f), nominal).diff(z)
    e = nominal_pi.diff(t) - nominal_rhs
    direct = (
        evaluated(density.diff(q), actual) - evaluated(density.diff(f), actual).diff(z)
        - evaluated(density.diff(v), actual).diff(t)
    )
    separated = -e - delta_pi.diff(t) + delta_q - delta_gradient.diff(z)

    ES, Eq, Eframe, D1, Pq, g, vq = fields("ES Eq Eframe D1 Pq g vq")
    velocity = vq - D1 * S.diff(z) - q.diff(z) * S
    adjoint_Eq = q.diff(z) * Eq - (D1 * Eq).diff(z)
    shift_rate = adjoint_Eq + (S * ES).diff(z) + S.diff(z) * ES
    pre_clock = Eq * vq - S * shift_rate - (Eq * Pq).diff(z) + ((g + S**2) * ES).diff(z)
    post_clock = (g * ES).diff(z) + Eq * velocity + (Eq * (D1 * S - Pq)).diff(z)

    return {
        "full_euler_defect_keeps_kinematic_legendre_rate_and_flux": sp.expand(direct - separated) == 0,
        "missing_kinematic_momentum_defect_changes_spatial_momentum": (
            sp.expand(delta_shift + delta_pi * q.diff(z)) == 0 and sp.expand(delta_shift) != 0
        ),
        "lagrangian_velocity_defect_contributes_material_time_derivative": (
            sp.expand(delta_pi.diff(t)).has(k.diff(t))
        ),
        "full_clock_defect_keeps_spatial_adjoint_and_original_constraint_divergence": (
            sp.expand(pre_clock - post_clock) == 0
            and sp.expand((g * ES).diff(z)) != 0
        ),
        "frame_derivative_partner_survives_off_euler": (
            sp.expand((Eq * (D1 * S - Pq)).diff(z).subs({
                Eq: Eframe, Pq: D1 * S - g,
            }).doit() - (Eframe * g).diff(z)) == 0
        ),
    }, {
        "scope": "CONDITIONAL_STRONG_TUBE_GALERKIN_CONSISTENCY_AND_ORIGINAL_WARD_DEFECTS",
        "uniform_high_order_energy_and_lifespan": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
