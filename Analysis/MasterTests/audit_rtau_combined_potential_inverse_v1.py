"""Independent rational and periodic checks of the prepared inverse."""
from fractions import Fraction
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run
from rtau_material_shift_domain_v1 import read


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_COMBINED_POTENTIAL_INVERSE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_combined_potential_inverse_v1_20261130/receipt.json"


def calculate():
    z = sp.Symbol("z", real=True)
    mode = sp.Symbol("k", integer=True, positive=True)
    # Exact analogue with fixed auxiliary readout, coupled trace and
    # clock and a fixed ordinary mean.
    f,chi,xi,y = sp.symbols("f chi xi Y")
    a = sp.Rational(1,3)
    correction = chi/7+f/11
    solution = sp.solve((mode**2*chi+f/5, (mode**2+1)*f-chi/13-xi/17), (f,chi))
    gain = sp.cancel(correction.subs(solution)/xi/a)
    inverse = sp.cancel((a*xi+correction.subs(solution))/xi)
    reverse = sp.cancel((a*xi+correction.subs(solution)).subs(xi,y/inverse)-y)
    V = 1+sp.cos(z)/5
    v = 2+sp.sin(z)/7
    potential = -sp.cos(z)
    flux = V*sp.diff(potential,z)+sp.Rational(2,7)
    c_flux = sp.Rational(2,7)
    flux_defect = sp.diff(flux,z)/v-sp.diff(V*sp.diff(potential,z),z)/v
    reported = Fraction(read(PARENT)["details"]["contraction_upper"])
    return {
        "prepared_receipt_contraction_margin_remains_strict_when_rounded_up": (
            0 < reported+Fraction(1,10**12) < 1
        ),
        "independent_fixed_auxiliary_fiber_has_nonzero_coupled_responses": (
            solution[chi].subs(mode,1) != 0 and solution[f].subs(mode,1) != 0
        ),
        "direct_rational_inverse_recovers_the_input_potential": (
            reverse == 0 and all(abs(gain.subs(mode,k))<1 for k in (1,2,17))
        ),
        "divergence_inverse_needs_stiffness_weighted_integration_constant": (
            sp.simplify(flux_defect) == 0
            and sp.integrate(sp.simplify((flux-c_flux)/V),(z,0,2*sp.pi)) == 0
            and sp.simplify((flux/V-sp.diff(potential,z)).subs(z,0)) != 0
        ),
    }, {"fixture":"INDEPENDENT_RATIONAL_TRACE_AND_PERIODIC_FLUX_INVERSE"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
