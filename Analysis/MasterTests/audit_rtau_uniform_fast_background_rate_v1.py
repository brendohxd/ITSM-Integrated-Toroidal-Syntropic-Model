"""Separate exact controls for the actual adapted clock and auxiliary rates."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_UNIFORM_FAST_BACKGROUND_RATE_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_uniform_fast_background_rate_v1_20261201/receipt.json"


def calculate():
    x,t = sp.symbols("x t", real=True)
    v = 1+sp.cos(x)/10+t*sp.sin(x)/40
    stiff = 1+sp.sin(x)/12+t*sp.cos(2*x)/70
    clock = sp.sin(x)+t*sp.cos(3*x)
    auxiliary = -sp.diff(stiff*sp.diff(clock,x),x)/v
    same_rate = -(sp.diff(v,t)/v)*auxiliary-sp.diff(
        sp.diff(stiff,t)*sp.diff(clock,x)+stiff*sp.diff(clock,t,x),x
    )/v
    frozen = -sp.diff(stiff*sp.diff(clock,t,x),x)/v
    fixture_auxiliary_dot = sp.factor(auxiliary.diff(t).subs(t,0))
    geometry_only = sp.factor((same_rate-frozen).subs(t,0))

    field,slope,velocity = sp.symbols("psi s U")
    beta,b = sp.Rational(2,5),sp.Rational(5,11)
    geometry = 1+sp.cos(x)/20
    shift = sp.cos(2*x)/40
    z = sp.sin(2*x)/7
    n = sp.exp(-beta*field)
    mass = n*geometry
    d = b*mass/geometry**2
    proper = (velocity-shift*slope)/n
    f = 3*proper**2/2+slope**3/4
    fs = 3*slope**2/4
    fp = 3*proper
    reg = b*mass*z*z/2-d*z.diff(x)*slope+beta*d*z*slope*slope
    lagrangian = mass*f+reg
    concrete = {field:sp.sin(x)/100, slope:sp.cos(x)/100, velocity:sp.cos(x)/5}
    direct = lagrangian.diff(field).subs(concrete)-sp.diff(lagrangian.diff(slope).subs(concrete),x)
    expected = (beta*mass*(proper*fp-f)-beta*reg).subs(concrete)+sp.diff(
        (shift*geometry*fp-mass*fs+d*z.diff(x)-2*beta*d*z*slope).subs(concrete),x
    )
    omit_rate = (beta*reg).subs(concrete)

    a = 1+sp.cos(x)/8
    material = sp.cos(x)+sp.sin(x)/5
    mean = lambda value: sp.integrate(sp.expand(value),(x,0,2*sp.pi))/(2*sp.pi)
    weighted_partner = mean(a*material)/mean(a)
    gradient = a*(weighted_partner-material)
    result = json.loads((ROOT/PARENT).read_bytes())["details"]
    return {
        "general_metric_auxiliary_derivative_keeps_both_geometry_rates": (
            sp.cancel(fixture_auxiliary_dot-same_rate.subs(t,0))==0
            and geometry_only.subs(x,sp.pi/2)!=0
        ),
        "full_clock_regulator_current_has_both_flux_and_local_lapse_term": (
            sp.simplify(direct-expected)==0 and omit_rate.subs(x,0)!=0
        ),
        "weighted_shift_partner_enforces_periodicity": (
            weighted_partner!=mean(material) and mean(gradient)==0 and mean(-a*material)!=0
        ),
        "actual_rate_scope_and_small_reconstructed_radius_are_consistent": (
            Q(result["uniform_chart_to_full_strong_field_distance_upper"])==Q(1,10**340)
            and result["auxiliary_time_rate_H1_upper"]==6000
            and result["clock_momentum_time_rate_H1_upper"]==9000
            and result["uniform_full_reference_rate_and_numerical_duration"]=="OPEN"
        ),
    }, {
        "scope":"EXACT_GAUGE_AUXILIARY_AND_REGULATOR_OMISSION_CONTROLS",
        "weighted_shift_fixture_partner":str(weighted_partner),
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT)
