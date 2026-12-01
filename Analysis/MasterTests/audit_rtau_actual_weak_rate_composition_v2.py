"""Exact periodic moving-normalizer and original auxiliary checks."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ACTUAL_WEAK_RATE_COMPOSITION_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_actual_weak_rate_composition_v1_20261130/receipt.json"


def calculate():
    z,t = sp.symbols("z t",real=True)
    sine,cosine = sp.sin(z),sp.cos(z)
    mean = lambda value: sp.integrate(sp.expand(value),(z,0,2*sp.pi))/(2*sp.pi)
    D = lambda value: sp.diff(value,z)
    rho,g = 1+t*cosine/4,2+cosine+t*sine
    B = (1-t/2)*sine-t*cosine
    Q = B+t*t/8
    dot_B_fixed_input = -sine/2
    dot_Q_fixed_input = dot_B_fixed_input-mean(sp.diff(rho,t)*B+rho*dot_B_fixed_input)
    Q_on_input_rate = -cosine+t/8

    v,V = 2+t*cosine/3,3+t*sine/5
    psi,chi = (1+t)*sine,(1-t)*cosine
    dv,dV = t+cosine/7,t*sine/9+cosine/11
    Z = -D(V*D(psi))/v
    zeta = -D(V*D(chi)+dV*D(psi))/v-dv*Z/v
    exact_rate = sp.diff(v,t)*zeta+v*sp.diff(zeta,t)+sp.diff(dv,t)*Z+dv*sp.diff(Z,t)
    naive_rate = v*sp.diff(zeta,t)+dv*sp.diff(Z,t)
    momentum_flux = (1+t)*sine
    momentum_local = (2+t)/3+cosine/5
    momentum_rate = D(momentum_flux)+momentum_local

    return {
        "transported_primitive_has_original_constant_and_weighted_mean": (
            sp.simplify(D(Q)-g+rho*mean(g)) == 0 and sp.simplify(mean(rho*Q)) == 0
        ),
        "time_rate_keeps_both_the_primitive_and_weighted_normalization": (
            sp.simplify(sp.diff(Q,t)-dot_Q_fixed_input-Q_on_input_rate) == 0
            and sp.simplify(mean(rho*sp.diff(Q,t)+sp.diff(rho,t)*Q)) == 0
            and mean(sp.diff(rho,t)*B).subs(t,sp.Rational(1,3)) != 0
        ),
        "original_auxiliary_variation_preserves_weighted_range_on_moving_fixture": (
            sp.cancel(exact_rate+D(sp.diff(V*D(chi)+dV*D(psi),t))) == 0
            and sp.simplify((exact_rate-naive_rate).subs({z:0,t:0})) != 0
        ),
        "momentum_flux_drops_out_of_the_mean_but_local_rate_stays": (
            sp.simplify(mean(momentum_rate)-(2+t)/3) == 0
        ),
    }, {"fixture":"MOVING_WEIGHTED_PRIMITIVE_AND_ORIGINAL_AUXILIARY_RANGE"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
