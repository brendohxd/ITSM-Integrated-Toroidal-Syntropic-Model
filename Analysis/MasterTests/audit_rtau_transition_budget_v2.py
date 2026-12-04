"""Independent exact paired-work and exponent controls."""

from fractions import Fraction
import json
from pathlib import Path

from sympy import Matrix, Rational, expand, symbols

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_TRANSITION_BUDGET_V2_SPEC_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_transition_budget_v2_20261204/receipt.json"


def calculation():
    x, y, m = symbols("x y m", real=True)
    z = Matrix([x, y, m])
    change = Matrix([[1, Rational(1, 4), 0], [0, 1, 0], [0, 0, 1]])
    metric = Matrix.diag(2, 3, 1)
    pullback = change.T * metric * change
    reciprocal = Matrix([[0, 3, 0], [-2, 0, 0], [0, 0, 0]])
    potential_and_finite = Matrix([[0, 0, 0], [1, 0, 2], [0, 0, 0]])
    ordinary = Matrix([[0, 4, 0], [0, 0, 0], [0, 0, 0]])
    source = reciprocal + potential_and_finite + ordinary
    direct = expand((2 * (change * z).T * metric * change * source * z)[0])
    symmetric = pullback * source + source.T * pullback
    cross = direct.coeff(x, 1).coeff(y, 1)
    omitted_ordinary = expand((z.T * (
        pullback * (source - ordinary) + (source - ordinary).T * pullback
    ) * z)[0])
    bare_metric_pair = metric * reciprocal + reciprocal.T * metric
    result = json.loads((ROOT / PARENT).read_bytes())["details"]
    rate = Fraction(result["recomposed_homogeneous_energy_rate_upper"])
    first = Fraction(1, 10**401)

    return {
        "direct_and_pulled_back_work_agree": (
            expand(direct - (z.T * symmetric * z)[0]) == 0
            and cross == 2 * symmetric[0, 1] and cross != 0
        ),
        "bare_skew_pair_does_not_remove_added_ordinary_or_potential_work": (
            bare_metric_pair.is_zero_matrix
            and omitted_ordinary.coeff(x, 1).coeff(y, 1) != cross
        ),
        "finite_input_survives_both_energy_calculations": (
            direct.coeff(m, 1) == 2 * (symmetric[0, 2] * x + symmetric[1, 2] * y)
            and direct.coeff(m, 1) != 0
        ),
        "first_segment_needs_a_rate_beyond_the_majorant": (
            rate * first == Fraction(result["rate_times_first_predictor_segment"])
            and rate * first > 1 and rate * Fraction(1, 20) > rate * first
        ),
    }, {
        "scope": "EXACT_FINITE_CONTROL_FOR_TRANSFORMED_PAIRING_AND_RATE_SCALE",
        "pure_reciprocal_skew_scope": "BARE_FIXTURE_METRIC_ONLY",
        "actual_R_tau_cross_work_sign_and_chart_transition": "OPEN",
    }


if __name__ == "__main__":
    run(calculation, SELF, SPEC, PARENT)
