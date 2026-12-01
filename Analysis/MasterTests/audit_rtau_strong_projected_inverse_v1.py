"""Independent trace variation, adapted derivative and auxiliary flux tests."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_STRONG_PROJECTED_INVERSE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_strong_projected_inverse_v1_20261130/receipt.json"


def calculate():
    z = sp.Symbol("z", real=True)
    q, f, tau, pi, shift = (sp.Function(label)(z) for label in ("q", "f", "tau", "pi", "S"))
    value, gradient, offset = sp.symbols("q0 d0 e")
    local = value*gradient+gradient**2/2+value**3/3
    improvement = (1+value)*gradient+pi*value**2
    state = {value:q, gradient:q.diff(z)}
    perturbed_q = q+offset*tau*f
    perturbed = {value:perturbed_q, gradient:perturbed_q.diff(z)}
    weak_density = (local.subs(perturbed)-improvement.subs(perturbed).diff(z)
                    +pi*shift*perturbed_q.diff(z))/(1+offset*f)
    actual = weak_density.diff(offset).subs(offset,0)
    before = weak_density.subs(offset,0)
    bf = improvement.diff(value).subs(state)*tau+improvement.diff(gradient).subs(state)*tau.diff(z)
    bd = improvement.diff(gradient).subs(state)*tau
    a0 = (local.diff(value).subs(state)*tau+local.diff(gradient).subs(state)*tau.diff(z)
          +pi*shift*tau.diff(z)-bf.diff(z)-before)
    a1 = (local.diff(gradient).subs(state)+pi*shift)*tau-bf-bd.diff(z)
    expected = a0*f+a1*f.diff(z)-bd*f.diff(z,2)

    x = sp.Function("x")(z)
    trial = sp.Function("u")(x)
    transported_second = trial.diff(z,2)
    jacobian = x.diff(z)
    adapted_second = jacobian**2*trial.diff(x,2)+jacobian.diff(z)*trial.diff(x)

    stiffness_inverse = 1+sp.cos(z)/9
    zero_mean_flux = sp.cos(z)+sp.sin(2*z)
    weighted_constant = -sp.integrate(stiffness_inverse*zero_mean_flux,(z,0,2*sp.pi))/(2*sp.pi)
    slope = stiffness_inverse*(zero_mean_flux+weighted_constant)
    missing_constant = stiffness_inverse*zero_mean_flux

    data = json.loads((ROOT/PARENT).read_bytes())["details"]
    trace = Q(data["trace_H3_inverse_cap"])
    broad_aux = Q(data["auxiliary_H4_inverse_cap"])
    near_identity_factor = 2*(1+32*Q(1,100))*(1+Q(1,99))
    near_identity_aux = near_identity_factor*(2+Q(16,5)*trace)
    sharpened = trace+near_identity_aux
    return {
        "full_trace_variation_matches_coefficients_and_retains_measure_rate": (
            sp.expand(actual-expected) == 0
            and sp.expand(actual-(expected+before*f)) != 0
        ),
        "adapted_second_derivative_requires_the_first_order_J_term": (
            sp.expand(transported_second-adapted_second) == 0
            and sp.expand(transported_second-jacobian**2*trial.diff(x,2)) != 0
        ),
        "periodic_stiffness_flux_keeps_its_nonzero_weighted_constant": (
            weighted_constant == -sp.Rational(1,18)
            and sp.integrate(slope,(z,0,2*sp.pi)) == 0
            and sp.integrate(missing_constant,(z,0,2*sp.pi)) != 0
            and sp.simplify((-slope/stiffness_inverse).diff(z)+zero_mean_flux.diff(z)) == 0
        ),
        "near_identity_stiffness_bound_tightens_the_full_projected_inverse": (
            near_identity_factor==Q(8,3) and near_identity_aux<broad_aux
            and sharpened<Q(145000000) and trace==15142920
        ),
    }, {
        "scope":"INDEPENDENT_TRACE_AND_WEIGHTED_PERIODIC_FLUX_CONTROLS",
        "near_identity_inverse_stiffness_H3_distance": "1/100",
        "strong_inverse_cap_with_near_identity_stiffness": str(sharpened),
        "numerical_duration": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
