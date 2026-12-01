"""Independent exact periodic fixtures for the clock lift and Green drift."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_AUXILIARY_CLOCK_LIFT_V1_SPEC_2026-11-29.md"
PARENT = "Analysis/MasterTests/outputs/rtau_auxiliary_clock_lift_v1_20261129/receipt.json"


def calculate():
    u = sp.Symbol("u", nonzero=True)
    time = sp.Symbol("t", real=True)
    cosine = (u + 1/u)/2
    sine = (u - 1/u)/(2*sp.I)

    def derivative(value):
        return sp.I*u*sp.diff(value, u)

    def mean(value):
        return sp.expand(sp.cancel(value)).coeff(u, 0)

    def weighted_mean(value, weight):
        return mean(weight*value)/mean(weight)

    def equal(left, right):
        return sp.cancel(left-right) == 0

    def green(value, weight, stiffness):
        projected = sp.expand(sp.cancel(weight*(value-weighted_mean(value, weight))))
        return sum(
            term/(stiffness*term.as_powers_dict()[u]**2)
            for term in sp.Add.make_args(projected) if term != 0
        )

    weight = 1+cosine/4
    advection = weight**2
    lapse = cosine/3
    clock = 2+sine

    def elliptic(value):
        return -derivative(derivative(value))/weight

    local = advection*derivative(clock)+lapse*clock
    advected = advection*derivative(elliptic(clock))
    source = elliptic(local)-advected
    residual = weighted_mean(source, weight)
    # Keep the first mean unweighted because the Green output has zero ordinary mean.
    lift = local-mean(local)-green(advected, weight, 1)
    changing_weight = 1+time*cosine
    stiffness = 1+time/2
    changing_green = green(cosine, changing_weight, stiffness)
    green_rate = sp.diff(changing_green, time).subs(time, 0)
    projection_rate = sp.diff(weighted_mean(cosine, changing_weight), time).subs(time, 0)
    differentiated_rhs = sp.diff(
        changing_weight*(cosine-weighted_mean(cosine, changing_weight)), time
    ).subs(time, 0)+derivative(derivative(changing_green.subs(time, 0)))/2
    return {
        "lift_recovers_the_weighted_mean_zero_source": equal(elliptic(lift), source-residual),
        "weighted_mean_is_nonzero_and_required": residual != 0 and not equal(elliptic(lift), source),
        "weighted_mean_agrees_with_integration_by_parts": equal(
            residual, mean(derivative(weight*advection)*elliptic(clock))/mean(weight)
        ),
        "green_elliptic_composition_removes_only_ordinary_mean": equal(
            green(elliptic(clock), weight, 1), sine
        ),
        "green_time_derivative_has_independent_exact_solution": equal(
            green_rate, -cosine/2+(u**2+u**-2)/16
        ),
        "green_time_derivative_retains_projection_and_operator_drift": (
            projection_rate == sp.Rational(1, 2)
            and equal(-derivative(derivative(green_rate)), differentiated_rhs)
            and mean(green_rate) == 0
        ),
    }, {"fixture": "EXACT_PERIODIC_LAURENT_MODES", "retained_weighted_mean": str(residual)}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
