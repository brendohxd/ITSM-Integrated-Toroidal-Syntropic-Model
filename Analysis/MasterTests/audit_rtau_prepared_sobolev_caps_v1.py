"""Independent exact checks of the high-jet solve and canonical pullback."""
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_PREPARED_SOBOLEV_CAPS_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_prepared_sobolev_caps_v1_20261130/receipt.json"


def calculate():
    z = sp.Symbol("z", real=True)
    q, w, lapse, lapse_z = sp.symbols("q w N Nz")
    jets = sp.symbols("s0:6")
    shift = sum(value*z**k/sp.factorial(k) for k, value in enumerate(jets))
    density = (2+z+q)*w*w/2+z*q*w+q**3/3
    replacement = {q: shift, w: shift.diff(z)}
    local = density.diff(q).subs(replacement, simultaneous=True)
    flux = density.diff(w).subs(replacement, simultaneous=True)
    euler = local-flux.diff(z)
    highest = []
    for derivative in (1, 2, 3):
        jet = jets[derivative+2]
        result = sp.expand(euler.diff(z, derivative).subs(z, 0))
        extracting_with_factorials = (sp.factorial(derivative)*local.expand().coeff(z, derivative)
                                      -sp.factorial(derivative+1)*flux.expand().coeff(z, derivative+1))
        highest.append(result.diff(jet) == -jets[0]-2
                       and sp.expand(result-extracting_with_factorials) == 0
                       and result.subs(jet, 0) != 0)

    jacobian = 2+z
    field = (1+z)**4
    d1 = field.diff(z)/jacobian
    d2 = d1.diff(z)/jacobian
    written = field.diff(z, 2)/jacobian**2-field.diff(z)*jacobian.diff(z)/jacobian**3
    canonical_p, delta_q = sp.symbols("pi delta_q")
    covariant_tensor_power = -2
    new_p = canonical_p*jacobian**(-1-covariant_tensor_power)
    new_delta = delta_q*jacobian**covariant_tensor_power
    lapse_density = lapse*(1+q)+lapse_z*z*w
    direct = lapse_density.diff(lapse).subs(replacement, simultaneous=True)
    raw_flux = lapse_density.diff(lapse_z).subs(replacement, simultaneous=True)
    actual = direct-raw_flux.diff(z)
    info = json.loads((ROOT/PARENT).read_bytes())
    caps = info["details"]["whole_circle_norm_caps_dyadic"]
    ceiling = info["details"]["cap_denominator"]
    clock_h4_square_z = (sp.Rational(1, 29000)**2*2**4+sp.Rational(1, 31000)**2*5**4)/2
    # Compare the adapted cap with the original-profile H4 scale to
    # reject lost high derivatives without using it as an upper bound.
    clock = sp.Rational(caps["clock_q_H4"], ceiling)

    return {
        "third_fourth_and_fifth_shift_equations_are_affine_in_their_highest_jets": all(highest),
        "adapted_derivative_uses_the_variable_jacobian": (
            sp.cancel(d2-written) == 0 and sp.cancel(d2-field.diff(z, 2)/jacobian**2) != 0
        ),
        "canonical_tensor_density_pullback_preserves_the_pairing": (
            sp.cancel(jacobian*new_p*new_delta-canonical_p*delta_q) == 0
        ),
        "raw_lapse_flux_cannot_be_replaced_by_the_local_term": (
            sp.expand(actual-direct) != 0 and sp.expand(actual-direct+raw_flux.diff(z)) == 0
        ),
        "resolved_profiles_have_matching_high_derivative_scale": (
            sp.Rational(9, 10)*clock_h4_square_z < clock**2 < 16*clock_h4_square_z
            and len(info["details"]["cell_caps"]) == 32
        ),
    }, {"scope": "INDEPENDENT_HIGH_JET_AND_ADAPTED_NORM_CONTROLS", "numerical_duration": "OPEN"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
