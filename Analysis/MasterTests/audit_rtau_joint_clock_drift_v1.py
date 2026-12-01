from fractions import Fraction as Q
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run
from rtau_joint_clock_drift_v1 import OUT, SPEC

SELF = Path(__file__).relative_to(ROOT).as_posix()
PARENT = OUT + "rtau_joint_clock_drift_v1_20261201/receipt.json"


def calculate():
    t, beta, initial = s.symbols("t beta I_0", positive=True)
    m = s.Function("m")(t)
    normalized = initial * s.exp(beta*m)
    x = s.symbols("x", real=True)
    weight = 1 + s.cos(x)/2
    # Standalone periodic fixture isolates the retained shift contribution.
    mean = lambda u: s.integrate(u*weight, (x, 0, 2*s.pi))/(2*s.pi)
    bare = s.Rational(1, 8)
    shift_product = -s.cos(x)/40
    rate = mean(bare + shift_product)
    max_increment = Q("4e-249")
    min_rate = Q(1, 180)
    return {
        "clock_normalized_charge_rate_sign_from_exact_fixed_charge": (
            s.diff(normalized, t) == beta*normalized*s.diff(m, t)
            and s.simplify(s.exp(-beta*m)*normalized-initial) == 0
        ),
        "weighted_shift_not_discarded_in_kinematic_rate": (
            rate == s.Rational(19, 160) and rate != mean(bare)
            and s.integrate(weight, (x, 0, 2*s.pi)) == 2*s.pi
        ),
        "actual_width_passes_anchor_and_excludes_registered_time": (
            max_increment/Q(1, 6) < Q(1, 2)
            and max_increment/min_rate == Q("7.2e-247")
            and min_rate*Q(1, 20) > max_increment
        ),
    }, {"scope": "EXACT_CLOCK_CHARGE_DERIVATIVE_AND_WEIGHTED_SHIFT_CONTROL"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
