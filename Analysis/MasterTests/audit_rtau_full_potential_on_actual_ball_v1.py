"""Exact chart, kinematic and resolvent controls for the first-force lift."""

import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_full_potential_on_actual_ball_v1_20261201/receipt.json"


def calculate():
    z, t = s.symbols("z t", real=True)
    jacobian = 1 + s.cos(z) / 7
    xi_z, a_z = 3 + s.sin(z), 2 + s.cos(z) / 4
    y = a_z * xi_z

    def mean_z(function):
        return s.integrate(s.expand_trig(function), (z, 0, 2 * s.pi)) / (2 * s.pi)

    # Compare the two chart means of a scalar and the conjugated
    # density residual in a nonconstant degree-one coordinate map.
    phi = s.cos(z)
    v = 1 + s.sin(z) / 6
    original_source_mean = mean_z(v * y) / mean_z(v)
    adapted_source_mean = mean_z(jacobian * v / jacobian * y) / mean_z(jacobian * v / jacobian)
    residual_density = v * (y - original_source_mean)
    transported_residual = residual_density / jacobian

    # Independent direct differentiation of the auxiliary readout.
    volume = 1 + t * s.cos(z) / 3
    stiffness = 1 - t * s.sin(z) / 5
    shift, relative = s.sin(z) / 4, s.cos(z) / 7
    clock = s.cos(2 * z) + t * s.sin(z)

    def elliptic(function):
        return -s.diff(stiffness * s.diff(function, z), z) / volume

    theta = (s.diff(volume, t) - s.diff(shift * volume, z)) / volume
    stiffness_material = s.diff(stiffness, t) - shift * s.diff(stiffness, z) + s.diff(shift, z) * stiffness
    material_clock = s.diff(clock, t) - shift * s.diff(clock, z)
    readout = elliptic(clock)
    material_drift = -theta * readout - s.diff(stiffness_material * s.diff(clock, z), z) / volume
    actual = (s.diff(readout, t) - (shift + relative) * s.diff(readout, z)).subs(t, 0)
    reconstructed = (elliptic(material_clock) + material_drift - relative * s.diff(readout, z)).subs(t, 0)

    # Build all four differentials independently in a noncommuting
    # finite response. A separate direct inverse is the control.
    a0 = s.Matrix([[2, 1], [0, 1]])
    a1 = a0 + s.Matrix([[0, 0], [1, 0]]) / 3
    r0, r1 = s.Matrix([[1, 4]]), s.Matrix([[2, 5]])
    s0, s1 = s.Matrix([[2], [1]]), s.Matrix([[3], [1]])
    d0, d1 = s.Matrix([[2]]), s.Matrix([[7]])
    base, moved = a0.inv(), a1.inv()
    parts = [
        d1 - d0,
        (r1 - r0) * moved * s1,
        -r0 * moved * (a1 - a0) * base * s1,
        r0 * base * (s1 - s0),
    ]
    directly = d1 + r1 * moved * s1 - d0 - r0 * base * s0
    details = json.loads((ROOT / PARENT).read_bytes())["details"]
    return {
        "canonical_mass_and_density_make_the_momentum_potential_scalar": (
            s.expand(jacobian * a_z * (xi_z / jacobian) - y) == 0
        ),
        "both_original_means_are_transported_and_uniform_adapted_mean_differs": (
            mean_z(phi) == 0 and mean_z(jacobian * phi) == s.Rational(1, 14)
            and original_source_mean == adapted_source_mean
            and mean_z(jacobian * transported_residual) == 0
        ),
        "actual_clock_rate_uses_metric_drift_and_relative_advection": (
            s.trigsimp(actual - reconstructed) == 0
            and s.trigsimp(material_drift.subs(t, 0)) != 0
            and (relative * s.diff(readout, z)).subs({t: 0, z: s.pi / 6}) != 0
        ),
        "separate_direct_source_output_and_resolvent_drifts_reproduce_full_change": (
            sum(parts, s.zeros(1, 1)) == directly
            and all(part != s.zeros(1, 1) for part in parts)
        ),
        "spatial_inverse_scope_and_residence_hold": (
            details["original_potential_inverse_upper"] == "1.05"
            and details["second_change_energy_and_numerical_duration"] == "OPEN"
        ),
    }, {"scope": "FIXED_CHART_MEANS_AUXILIARY_KINEMATICS_AND_FULL_RESOLVENT_CONTROL"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
