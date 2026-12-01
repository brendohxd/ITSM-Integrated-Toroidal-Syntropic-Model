"""Independent finite half-weight conjugation and higher-norm rejection."""
from fractions import Fraction
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_HIGHER_GEOMETRY_HALF_WEIGHT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_higher_geometry_half_weight_v1_20261130/receipt.json"


def calculate():
    z=sp.Symbol("z",real=True)
    V=2+sp.cos(z)/5
    n=sp.sin(z)/3
    u=sp.sin(2*z)+sp.cos(3*z)/7
    weight=sp.exp(n/2)
    D=lambda value:sp.diff(value,z)
    direct=-D(V*weight**2*D(u/weight))/weight
    flat=-D(V*D(u))
    potential=D(V*D(n))/2+V*D(n)**2/4
    defect=sp.expand(direct-flat-potential*u)
    # Coefficients K=sin(kz)/k^2 and o=cos(z) retain a fixed
    # H2 bound. The low-order split retains neither k coefficient
    # at an input in the first nonzero band.
    tail=[]
    for k in (16,128,1024):
        coefficient_h2=Fraction((1+k*k)**2,2*k**4)
        discarded_h3=sum(
            Fraction((1+(k+j)**2)**3,8*k**4) for j in (-1,1)
        )
        tail.append(coefficient_h2<1 and discarded_h3>Fraction(k*k,8))
    return {
        "finite_weight_conjugation_leaves_only_an_exact_local_term": defect == 0,
        "omitting_potential_after_half_weight_is_rejected": (
            sp.simplify((direct-flat).subs(z,0)) != 0
        ),
        "low_order_frequency_split_has_unbounded_high_coefficient_tail_in_h3": all(tail),
    }, {"fixture":"FINITE_PERIODIC_HALF_WEIGHT_AND_HIGH_COEFFICIENT_TEST"}


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT)
