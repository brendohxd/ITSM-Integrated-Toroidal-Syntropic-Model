from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run
from rtau_first_moving_center_v2 import OUT, SPEC

SELF = Path(__file__).relative_to(ROOT).as_posix()
PARENT = OUT+"rtau_first_moving_center_v2_20261201/receipt.json"


def calculate():
    x, c, a, beta, charge = s.symbols("x c a beta I", positive=True)
    q = lambda z: s.Matrix([z, a*z**2])
    physical = lambda z: s.Matrix([*q(z), s.log(1+z)/beta])
    u = s.Matrix([1, 2*a*x, 1/(beta*(1+x))])
    g = s.diag(1+x, 2+x, 3+x)
    pulled = (u.T*g*u)[0]
    u_new = physical(x+c).diff(x)
    new_metric = g.subs(x, x+c)
    lapse = s.exp(-beta*physical(x)[2])
    return {
        "translated_overlap_keeps_physical_point_tangent_and_energy": (
            s.simplify(physical(x+c).subs(x,x-c)-physical(x))==s.zeros(3,1)
            and s.simplify(u_new.subs(x,x-c)-u)==s.zeros(3,1)
            and s.simplify((u_new.T*new_metric*u_new)[0].subs(x,x-c)-pulled)==0
        ),
        "center_tangent_requires_derivative_of_complement_correction": (
            u_new[1].subs(x,0)==2*a*c and u[1].subs(x,0)==0
        ),
        "clock_charge_and_lapse_follow_shifted_shape": (
            s.simplify(lapse*charge*(1+x)-charge)==0
            and s.simplify(lapse.subs(x,x+c)*charge*(1+x+c)-charge)==0
            and s.simplify(lapse.diff(x))!=0
        ),
    }, {"scope":"EXACT_OVERLAP_TANGENT_AND_ENERGY_FIXTURE"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
