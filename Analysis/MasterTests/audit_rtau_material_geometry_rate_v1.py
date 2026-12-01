"""Independent moving-coordinate test of the material geometry rate."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_MATERIAL_GEOMETRY_RATE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_material_geometry_rate_v1_20261130/receipt.json"


def calculate():
    z, t, x = sp.symbols("z t x", real=True)
    coordinate = z+(t+t*t/5)*sp.sin(z)
    jacobian = sp.diff(coordinate, z)
    shift = sp.diff(coordinate, t)/jacobian

    def material(value, weight=0):
        return sp.diff(value, t)-shift*sp.diff(value, z)-weight*sp.diff(shift, z)*value

    static_volume = 2+sp.cos(x)
    static_stiffness = 3+sp.sin(x)
    profile = sp.cos(x)
    static_rate = -sp.diff(static_stiffness*sp.diff(profile, x), x)/static_volume
    a, c = 2+t, 1+t*t/3
    v = a*static_volume.subs(x, coordinate)*jacobian
    V = c*static_stiffness.subs(x, coordinate)/jacobian
    clock = profile.subs(x, coordinate)
    Z = -sp.diff(V*sp.diff(clock, z), z)/v
    points = [(point, time) for point in (0, sp.pi) for time in (0, sp.Rational(1,3))]
    points.append((sp.pi/2, 0))

    def same(actual, expected):
        return all(
            sp.simplify((actual-expected).subs({z: point, t: time})) == 0
            for point,time in points
        )

    omitting_shift_rate = (
        sp.diff(material(Z), t)-shift*sp.diff(material(Z), z)
        +sp.diff(shift, t)*sp.diff(Z, z)
    )
    # At t=0, the normalizing constant has derivative -1/2,
    # while the transported zero-mean inverse drifts by +1/2.
    mean_clock_rate = sp.integrate(sp.diff(clock,t).subs(t,0), (z,0,2*sp.pi))/(2*sp.pi)
    mean_shift_gradient = sp.integrate(
        (sp.diff(shift,z)*clock).subs(t,0), (z,0,2*sp.pi)
    )/(2*sp.pi)
    pulled_rate = static_rate.subs(x, coordinate)
    return {
        "positive_periodic_coordinate_fixture_has_nonzero_shift_acceleration": (
            sp.diff(shift,t).subs({t:0,z:sp.pi/2}) == sp.Rational(2,5)
        ),
        "first_rate_agrees_with_independent_pulled_back_operator": same(
            material(Z), sp.diff(c/a,t)*pulled_rate
        ),
        "second_rate_agrees_with_independent_pulled_back_operator": same(
            material(material(Z)), sp.diff(c/a,t,2)*pulled_rate
        ),
        "omitting_shift_acceleration_breaks_second_rate": not same(
            omitting_shift_rate, sp.diff(c/a,t,2)*pulled_rate
        ),
        "ordinary_mean_of_material_green_rate_is_nonzero": (
            mean_clock_rate == -sp.Rational(1,2)
            and mean_shift_gradient == sp.Rational(1,2)
        ),
    }, {"fixture": "PERIODIC_PULLBACK_WITH_NONZERO_SHIFT_ACCELERATION"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
