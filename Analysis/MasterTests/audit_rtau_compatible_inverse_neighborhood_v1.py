"""Independent mean transport, normalization and finite-column controls."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_compatible_inverse_neighborhood_v1_20261130/receipt.json"


def calculate():
    z = sp.Symbol("z", real=True)
    jacobian = 1+sp.cos(z)/9
    raw = 3+sp.cos(2*z)
    mean_z = sp.integrate(raw, (z, 0, 2*sp.pi))/(2*sp.pi)
    mean_x = sp.integrate(jacobian*(raw/jacobian), (z, 0, 2*sp.pi))/(2*sp.pi)
    mean_comm = raw/jacobian-mean_x-(raw-mean_z)/jacobian

    omega = sp.Matrix([[2, 3]])/5
    initial = sp.diag(sp.Rational(9, 8), sp.Rational(7, 8))
    later = sp.diag(sp.Rational(6, 5), sp.Rational(4, 5))
    avg = sp.Matrix([1, 1])
    normal = lambda a: (omega*a*avg)[0]
    normalized = lambda a: a-a*avg*omega*a/normal(a)
    difference = later-initial
    exact = (difference-difference*avg*omega*later/normal(later)
             -initial*avg*omega*later*(1/normal(later)-1/normal(initial))
             -initial*avg*omega*difference/normal(initial))
    frozen = later-later*avg*omega*later/normal(initial)

    zz, lap, measure, sigma, energy, b = sp.symbols("Z lap M Sigma E b")
    full_clock = measure*(sigma-energy-b*zz**2/2)+b*measure*zz*(zz+lap)
    pp, ll, cc = sp.symbols("I_long I_phase I_clock", real=True)
    finite = sp.Matrix([[-1, 0, 0, 0], [0, sp.Rational(1, 20000), 0, 0],
                        [0, 0, sp.Rational(99, 100), 0], [0, pp, ll, cc]])
    worst = finite.subs({pp: 5, ll: 5, cc: -sp.Rational(23, 100)}).inv()
    worst_inf = max(sum(abs(value) for value in worst.row(k)) for k in range(4))
    receipt = json.loads((ROOT/PARENT).read_bytes())["details"]
    inverse = Q(201)/(1-201*Q(receipt["projected_block_difference_upper"]))

    return {
        "adaptive_auxiliary_mean_transport_has_nonzero_finite_rank_difference": (
            mean_x == mean_z and sp.cancel(mean_comm-mean_z*(1/jacobian-1)) == 0
            and sp.cancel(mean_comm) != 0
        ),
        "moving_normalized_momentum_inverse_difference_is_exact": (
            normalized(later)-normalized(initial) == exact
            and omega*normalized(later) == sp.zeros(1, 2)
            and omega*frozen != sp.zeros(1, 2)
        ),
        "original_off_auxiliary_clock_contribution_cancels_only_on_the_base_range": (
            sp.expand(full_clock.diff(zz)-b*measure*(zz+lap)) == 0
            and full_clock.diff(zz).subs(lap, -zz) == 0
            and (measure*(sigma-energy-b*zz**2/2)).diff(zz) != 0
        ),
        "triangular_residual_inverse_and_projected_uniform_caps": (
            sp.factor(finite.det()) != 0
            and worst_inf < receipt["original_residual_amplitude_inverse_upper"]
            and 32*receipt["original_residual_amplitude_inverse_upper"] == receipt["original_residual_weak_source_right_inverse_upper"]
            and inverse < receipt["moving_projected_weak_inverse_upper"]
        ),
    }, {"scope": "INDEPENDENT_AUXILIARY_MEAN_AND_ORIGINAL_RESIDUAL_CONTROLS", "numerical_duration": "OPEN"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
