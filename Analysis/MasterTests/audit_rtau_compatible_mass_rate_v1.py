"""Separate exact Fourier checks of parity, range and reconstruction order."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_COMPATIBLE_MASS_RATE_V1_SPEC_2026-11-29.md"
PARENT = "Analysis/MasterTests/outputs/rtau_compatible_mass_rate_v1_20261129/receipt.json"


def calculate():
    z = sp.Symbol("z", real=True)
    mode = sp.Symbol("n", integer=True, positive=True)
    clock = sp.sin(mode * z) / mode**3
    gradient = sp.diff(clock, z)
    # A constant-coefficient trace model checks the claimed relative orders.
    trace = gradient / (1 + mode**2)
    p_longitudinal = clock
    aux = -sp.diff(clock, z, 2) - sp.diff(trace, z)
    quotient = sp.expand(sp.diff(aux, z, 2)).coeff(sp.sin(mode * z))
    e1, e2 = sp.symbols("e1 e2", real=True)
    a, b = e2 / sp.sqrt(e1**2 + e2**2), -e1 / sp.sqrt(e1**2 + e2**2)
    return {
        "odd_clock_even_clock_gradient": (
            clock.subs(z, -z) == -clock and gradient.subs(z, -z) == gradient
        ),
        "exact_periodic_means": all(
            sp.integrate(field, (z, -sp.pi, sp.pi)) == 0
            for field in (clock, gradient, p_longitudinal, aux)
        ),
        "test_trace_satisfies_elliptic_equation": sp.simplify(
            trace - sp.diff(trace, z, 2) - gradient
        ) == 0,
        "longitudinal_toy_primitive_satisfies_divergence": sp.diff(p_longitudinal, z) == gradient,
        "normalized_two_pivot_projection": sp.simplify(
            a * e1 + b * e2
        ) == 0 and sp.simplify(a**2 + b**2) == 1,
        "trace_response_third_derivative_cannot_cancel_order_n": (
            sp.limit(quotient / mode, mode, sp.oo) == -1
            and sp.limit(quotient + mode, mode, sp.oo) == 0
        ),
        "paired_phase_Gram_has_no_high_frequency_near_kernel": all(
            sp.simplify(sp.integrate(field, (z, -sp.pi, sp.pi))) == want
            for field, want in (
                (sp.cos(mode * z)**2, sp.pi),
                (sp.sin(mode * z)**2, sp.pi),
                (sp.cos(mode * z) * sp.sin(mode * z), 0),
            )
        ),
    }, {
        "scope": "EXACT_PERIODIC_CONTROL_OF_ORDERS_AND_PROJECTION",
        "no_claim_of_nonlinear_admission": True,
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
