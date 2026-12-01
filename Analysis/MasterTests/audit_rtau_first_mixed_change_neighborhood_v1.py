"""Independent checks of first-change signs, spatial weights and time work."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FIRST_MIXED_CHANGE_NEIGHBORHOOD_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_first_mixed_change_neighborhood_v1_20261201/receipt.json"


def calculate():
    af = sp.Matrix([[0,sp.Rational(3,7)],[-sp.Rational(2,5),0]])
    forward = sp.Matrix([[2,0],[-1,0]])
    reverse = sp.Matrix([[1,-3],[0,0]])
    diagonal = sp.diag(sp.zeros(2),af)
    cross = sp.zeros(2).row_join(forward).col_join(reverse.row_join(sp.zeros(2)))
    top = forward*af.inv()
    bottom = -af.inv()*reverse
    change = sp.zeros(2).row_join(top).col_join(bottom.row_join(sp.zeros(2)))
    wrong = sp.zeros(2).row_join(top).col_join((-bottom).row_join(sp.zeros(2)))

    ja = sp.Symbol("J", positive=True)
    physical = sp.diag(ja,ja**2,1,1)
    transformed_cross = ja*physical.inv()*cross*physical
    a_ad = ja**2*af
    top_ad = transformed_cross[:2,2:]*a_ad.inv()
    bottom_ad = -a_ad.inv()*transformed_cross[2:,:2]
    full_ad = sp.zeros(2).row_join(top_ad).col_join(bottom_ad.row_join(sp.zeros(2)))

    x = sp.Symbol("x", real=True)
    product = (1+sp.cos(x)/2)*sp.cos(x)
    mean = sp.integrate(sp.expand(product),(x,0,2*sp.pi))/(2*sp.pi)
    primitive = sp.sin(x)+sp.sin(2*x)/8
    summary = json.loads((ROOT/PARENT).read_bytes())["details"]
    nt = Q(summary["first_change_time_derivative_mixed_norm_upper"])
    inverse = Q(summary["first_change_mixed_inverse_upper"])
    work = Q(summary["relative_energy_rate_due_to_first_change_time_upper"])
    return {
        "both_cross_signs_cancel_in_the_same_primitive_conjugation": (
            cross+diagonal*change-change*diagonal==sp.zeros(4)
            and cross+diagonal*wrong-wrong*diagonal!=sp.zeros(4)
        ),
        "fixed_adapted_coordinate_weights_give_inverse_J_cross_scaling": (
            (full_ad-physical.inv()*change*physical/ja).applyfunc(sp.cancel)==sp.zeros(4)
            and full_ad!=physical.inv()*change*physical
        ),
        "periodic_primitive_retains_the_original_mean_defect": (
            sp.trigsimp(primitive.diff(x)-product+mean)==0 and mean==sp.Rational(1,4)
            and sp.trigsimp(primitive.diff(x)-product)!=0
        ),
        "mixed_norm_inverse_and_time_work_caps_remain_in_the_declared_scope": (
            Q(summary["adapted_cross_matrix_operator_upper"])==Q(1,4)
            and inverse==2 and 2*10**8*nt*inverse<work
            and summary["combined_potential_inverse_and_complete_mixed_rate"]=="OPEN"
        ),
    }, {
        "scope":"EXACT_FIRST_CROSS_SIGNS_SLOT_TRANSPORT_AND_PERIODIC_MEAN_CONTROLS",
        "periodic_product_fixture_mean":str(mean),
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT)
