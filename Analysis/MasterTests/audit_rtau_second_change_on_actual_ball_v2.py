"""Separate exact signed operator and periodic band controls."""

import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_SECOND_CHANGE_ON_ACTUAL_BALL_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_second_change_on_actual_ball_v2_20261201/receipt.json"


def calculate():
    # A single nonzero Fourier mode with the real derivative convention.
    # The reciprocal second-order term is -A D^2.
    n = s.Integer(5)
    d, p2 = s.I * n, -1 / n**2
    fast = s.Matrix([[0, 2], [-3, 0]])
    regular = s.Matrix([2, -1])
    diagonal = s.diag(7 * d, -fast * d**2)
    reverse = s.zeros(3)
    reverse[1:, :1] = regular
    lift = s.zeros(3)
    lift[1:, :1] = -p2 * fast.inv() * regular
    lift_time = s.zeros(3)
    lift_time[1:, :1] = s.Matrix([1, 3])
    identity = s.eye(3)
    conjugated = (identity + lift) * (diagonal + reverse) * (identity - lift)
    fast_leading_removal = diagonal[1:, 1:] * lift[1:, :1]

    # Direct differentiation of the variable-coefficient first-change
    # commutator before splitting off the regular and rough multipliers.
    x = s.symbols("x")
    a, k, bo, bf, shift, field = (s.Function(name)(x) for name in ("A", "K", "Bo", "Bf", "S", "o"))
    direct_local = a * s.diff(k * field, x) + k * (bo + shift) * field - (bf + shift) * k * field
    expected = a * k * s.diff(field, x) + (a * s.diff(k, x) + k * bo - bf * k) * field

    # Signed Fourier convolution has a high-high contribution at n=1.
    # The split omits it from the lift and retains it in the spatial tail.
    coefficients = {-529: 7, -8: 3, 2: 5, 70: 11, 529: 7}
    ordinary = {-530: 4, 0: 9, 530: 4}
    full, retained = {}, {}
    for m, coefficient in coefficients.items():
        for freq, amplitude in ordinary.items():
            output = m + freq
            full[output] = full.get(output, 0) + coefficient * amplitude
            if freq == 0:
                continue
            j = abs(freq).bit_length() - 1
            cutoff = s.Rational(2)**(2 * j // 3 - 3)
            if abs(m) <= cutoff:
                assert 7 * 2**j <= 8 * abs(output) < 17 * 2**j
                retained[output] = retained.get(output, 0) + coefficient * amplitude
    tail = {freq: value - retained.get(freq, 0) for freq, value in full.items()}
    details = json.loads((ROOT / PARENT).read_bytes())["details"]
    return {
        "signed_fast_principal_cancels_reverse_multiplier_and_keeps_ordinary_work": (
            fast_leading_removal == regular
            and conjugated - diagonal == lift * diagonal
            and conjugated != diagonal
        ),
        "shared_advection_drops_out_of_the_reverse_local_coefficient": (
            s.expand(direct_local - expected) == 0 and not expected.has(shift)
        ),
        "triangular_change_does_not_multiply_time_or_isolated_reverse_rows": (
            (identity + lift) * (identity - lift) == identity
            and lift_time * (identity - lift) == lift_time
            and lift * reverse == reverse * lift == s.zeros(3)
        ),
        "integer_split_preserves_signed_retained_bands_and_full_low_frequency_tail": (
            0 not in retained and retained[522] == 12 and retained[-528] == 20
            and tail[1] == 28 and tail[-1] == 28 and tail[-8] == 27
        ),
        "spatial_and_time_work_caps_keep_full_generator_and_duration_open": (
            details["time_term_relative_energy_rate_upper"] == "1e185"
            and details["other_mixed_generator_remainder_and_numerical_duration"] == "OPEN"
        ),
    }, {"scope": "SIGNED_REAL_DERIVATIVE_TRIANGULAR_CONJUGATION_AND_EXACT_FOURIER_TAIL"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
