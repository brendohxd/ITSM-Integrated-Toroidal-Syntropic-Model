"""Check the original residual signs, weighted mean and fixed-column estimate."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FIXED_COMPLEMENT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_fixed_complement_v1_20261130/receipt.json"


def calculate():
    n, volume, z, lap, sigma, e, regulator = sp.symbols("N v Z L Sigma E b", real=True)
    aux = -volume*(z+lap)
    current = n*volume*(sigma-e+regulator*(z*z/2+z*lap))
    extended = n*volume*(sigma-e-regulator*z*z/2)-regulator*n*z*aux
    match = sp.expand(current-extended)==0
    direct_aux = sp.diff(current,z).subs(lap,-z)
    incomplete_aux = sp.diff(n*volume*(sigma-e-regulator*z*z/2),z)

    # Retain both the metric dependence of p and the field dependence of N.
    t, f, psi, alpha, source, zeta = sp.symbols("t f chi alpha w zeta")
    p, gradient = sp.symbols("p s")
    force_at = {p:p/(1+t*f),gradient:gradient+t*psi}
    # An explicit potential permits holding v F_p fixed with p changing.
    potential = p**2/2 + gradient**3/3
    energy = p*sp.diff(potential,p)-potential
    trial = n*(1-t*sp.Rational(2,5)*psi)*volume*(1+t*f)*(
        sigma+t*(source+alpha*psi)-energy.subs(force_at)-regulator*(z+t*zeta)**2/2
    )
    expected = n*volume*(source-regulator*z*zeta
                         +(alpha+gradient**2)*psi+p*p*f
                         +(f-sp.Rational(2,5)*psi)*(sigma-energy-regulator*z*z/2))

    # A nonconstant weight makes the constant column required even
    # for zero-mean compatible forcing in the primitive.
    x = sp.symbols("x", real=True)
    weight = 1+sp.cos(x)/5
    trial_eliminated = sp.cos(x)
    average = lambda term: sp.integrate(term,(x,0,2*sp.pi))/(2*sp.pi)
    weighted_mean = average(weight*trial_eliminated)
    recovered = trial_eliminated-weighted_mean

    data = json.loads((ROOT/PARENT).read_bytes())["details"]
    eps = Q(data["fixed_column_coefficient_distance"])
    defect = 4*56000*20*eps
    # One auxiliary difference is smaller, giving the registered 61.
    sharp_defect = 56000*(1+3*20)*eps
    slack = 1-450000*sharp_defect
    return {
        "off_range_clock_identity_and_negative_auxiliary_pivot": (
            match and direct_aux==0 and incomplete_aux != 0
            and sp.simplify(sp.diff(aux,z)/volume)==-1
        ),
        "fixed_canonical_clock_variation_has_measure_and_Fp_terms": (
            sp.simplify(trial.diff(t).subs(t,0)-expected)==0
            and sp.simplify(trial.diff(t).subs(t,0)-(expected-n*volume*p*p*f))!=0
        ),
        "nonconstant_original_weight_requires_mean_correction": (
            average(trial_eliminated)==0 and weighted_mean==sp.Rational(1,10)
            and average(weight*recovered)==0
        ),
        "finite_residual_defect_and_strong_source_bound": (
            sharp_defect==data["matrix_drift_coefficient"]*eps<defect
            and slack>0 and 450000/slack<data["fixed_amplitude_inverse_upper"]
            and data["fixed_strong_finite_residual_right_inverse_upper"]
            ==data["fixed_strong_source_columns_upper"]*data["fixed_amplitude_inverse_upper"]
        ),
    }, {
        "scope":"SEPARATE_FIXED_CHART_CLOCK_MEAN_AND_NEUMANN_CONTROLS",
        "finite_Neumann_slack":str(slack), "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
