"""Exact controls for clock mean reconstruction and moving shape rates."""

from pathlib import Path
import json
import sympy as s

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_CLOCK_MEAN_ELIMINATION_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_clock_mean_elimination_v1_20261201/receipt.json"


def calculate():
    x, t = s.symbols("x t", real=True)
    beta = s.Rational(2, 5)
    weight = 1 + s.cos(x) / 4

    def average(value):
        return s.integrate(s.expand(value), (x, 0, 2*s.pi))/(2*s.pi)

    clock_rhs = 1 + s.cos(x) / 3 + t * s.sin(x)
    mean_rate = average(weight * clock_rhs)
    shape_rate = clock_rhs - mean_rate
    charge0 = 3 * s.exp(beta * mean_rate * t)
    reconstructed_mean = s.log(charge0 / 3) / beta
    lapse_removed = [s.Rational(3, 2), s.Rational(5, 6)]
    normalized_terms = [4 - t, t + 8]
    charge_fixture = sum(l * z for l, z in zip(lapse_removed, normalized_terms))
    fixed_charge = charge_fixture.subs(t, 0)
    factor = fixed_charge / charge_fixture
    details = json.loads((ROOT / PARENT).read_bytes())["details"]
    return {
        "moving_shape_uses_inherited_weight_and_retains_original_clock_rate": (
            average(weight) == 1 and average(weight * shape_rate) == 0
            and s.diff(reconstructed_mean, t) == mean_rate
            and mean_rate != average(clock_rhs)
        ),
        "exact_fixed_charge_restoration_requires_the_changed_shape": (
            s.cancel(factor * charge_fixture - fixed_charge) == 0
            and s.cancel(factor * fixed_charge - fixed_charge) != 0
            and s.simplify(s.diff(factor, t)/factor + s.diff(charge_fixture, t)/charge_fixture) == 0
        ),
        "certificate_retains_original_rows_and_open_validated_time": (
            details["original_constraint_count"] == 4
            and details["shape_constraint_count"] == 3
            and details["new_validated_domain_and_duration"] == "OPEN"
        ),
    }, {"scope": "EXACT_WEIGHTED_SHAPE_KINEMATICS_AND_NONTRIVIAL_FIXED_CHARGE_CONTROLS"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
