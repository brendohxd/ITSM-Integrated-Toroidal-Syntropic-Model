"""Independent temporal-Hessian, log-weight and reciprocal Fourier controls."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_reciprocal_graph_numerical_rate_v1_20261201/receipt.json"


def calculate():
    p,a,b,c,gamma,d = sp.symbols("p a b c gamma d", real=True)
    y = a*p*p+2*b*p+c
    force = sp.Rational(3,2)*(gamma*p+d)**2-sp.Rational(2,7)*y**sp.Rational(3,2)
    full_temporal = 3*gamma**2-sp.Rational(6,7)*(sp.sqrt(y)*a+(a*p+b)**2/sp.sqrt(y))
    third = -sp.Rational(6,7)*(3*(a*p+b)*a/sp.sqrt(y)-(a*p+b)**3/y**sp.Rational(3,2))
    nonzero_temporal_split = (full_temporal-3*gamma**2).subs({a:1,b:0,c:2,p:1})

    t = sp.Symbol("t",real=True)
    clock,volume,curvature = (sp.Function(name)(t) for name in ("psi","v","Fpp"))
    lapse = sp.exp(-sp.Rational(2,5)*clock)
    a_phi = lapse/(volume*curvature)
    r_squared = sp.Rational(5,11)*lapse/volume
    log_a = -sp.Rational(2,5)*clock.diff(t)-volume.diff(t)/volume-curvature.diff(t)/curvature
    log_r = (-sp.Rational(2,5)*clock.diff(t)-volume.diff(t)/volume)/2

    wave_sq = sp.Symbol("k2", nonnegative=True)
    j = sp.Rational(5,11)
    a0 = sp.Rational(1,3)
    spectral_sq = 1+j*a0*wave_sq**2
    ratio_low = j*a0/2
    positive_gap = sp.Poly(spectral_sq-ratio_low*(1+wave_sq)**2,wave_sq)
    square_remainder = j*a0*(wave_sq-1)**2/2
    constant_weight = spectral_sq.subs(wave_sq,0)

    result = json.loads((ROOT/PARENT).read_bytes())["details"]
    return {
        "clock_temporal_and_cubic_rate_keep_full_positive_force": (
            sp.simplify(force.diff(p,2)-full_temporal)==0
            and sp.simplify(full_temporal.diff(p)-third)==0
            and nonzero_temporal_split!=0 and third.subs({a:1,b:0,c:2,p:1})!=0
        ),
        "both_potential_log_rates_include_lapse_volume_and_temporal_curvature": (
            sp.simplify(a_phi.diff(t)/a_phi-log_a)==0
            and sp.simplify(r_squared.diff(t)/(2*r_squared)-log_r)==0
            and curvature.diff(t)/curvature!=0
        ),
        "constant_fourier_graph_norm_retains_zero_and_all_high_weights": (
            sp.expand(positive_gap.as_expr()-square_remainder)==1-j*a0
            and constant_weight==1
            and min(j,a0)**2*ratio_low>sp.Rational(1,100)**2
        ),
        "reported_graph_norm_and_derivative_caps_cover_live_scope": (
            Q(result["doubled_energy_over_physical_H1_squared_lower"])==Q(1,100)
            and result["doubled_energy_over_physical_H1_squared_upper"]==6
            and result["actual_reciprocal_relative_energy_rate_upper"]==5*10**8
            and result["relative_graph_derivative_per_weak_physical_input_upper"]==10000
            and result["full_coupled_energy_and_numerical_duration"]=="OPEN"
        ),
    }, {
        "scope":"EXACT_CUBIC_TEMPORAL_AND_BOTH_RECIPROCAL_WEIGHT_CONTROLS",
        "constant_fourier_mode_weight":str(constant_weight),
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT)
