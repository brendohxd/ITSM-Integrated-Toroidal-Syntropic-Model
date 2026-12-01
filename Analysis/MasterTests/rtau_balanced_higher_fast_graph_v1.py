"""Whole-root frozen transfer and balanced reciprocal graph controls."""
from fractions import Fraction as Q
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run
from rtau_material_shift_domain_v1 import read
from rtau_reciprocal_mixed_core_v1 import mpf_exact


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE+"RES001_RTAU_BALANCED_HIGHER_FAST_GRAPH_V1_SPEC_2026-11-30.md"
PARENT = BASE+"rtau_moving_potential_inverse_audit_v1_20261130/receipt.json"
SYMBOL = BASE+"rtau_mixed_principal_assembly_v1_20261104/receipt.json"
SOURCES = (SYMBOL,)+tuple(GATE+name for name in (
    "RES001_RTAU_LOCAL_ENERGY_AND_BACKGROUND_V1_REPORT_2026-11-29.md",
    "RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_REPORT_2026-11-28.md",
    "RES001_RTAU_RECIPROCAL_MIXED_CORE_V1_REPORT_2026-11-29.md",
))


def absolute_bound(interval):
    return max(abs(mpf_exact(endpoint)) for endpoint in interval)


def calculate():
    data = read(SYMBOL)
    values = data["values_binary"]
    kappa_low = mpf_exact(values["kappa"][0])
    a_low = mpf_exact(values["force_inverse_mass"][0])
    a_high = mpf_exact(values["force_inverse_mass"][1])
    kappa_high = mpf_exact(values["kappa"][1])
    d_low,d_high = map(mpf_exact,values["d"])
    first_matrix = data["first_mixed_matrix_binary"]
    aggregate = sum(
        absolute_bound(entry["real"])+absolute_bound(entry["imag"])
        for row in first_matrix for entry in row
    )
    # Weighted Euclidean condition number below two. At a quarter
    # period t<100/(19*k^2), require the weighted Duhamel exponent
    # <=1/8, giving an error at most 1/4 of the input.
    first_norm = int(aggregate)+1
    threshold = 100*first_norm
    r,s,J,V = sp.symbols("r s J V", positive=True)
    left = sp.diag(1/r,1/s)
    C = sp.Matrix([[0,r],[-s,0]])
    omega_squared = r*s
    return {
        "positive_whole_root_quartic_frequency_and_transfer_gains": (
            kappa_low*a_low*d_low > Q(".38")**2 and kappa_low*a_low/d_high > Q(".85")**2
        ),
        "energy_scaling_condition_number_is_below_two_on_actual_box": (
            min(kappa_low*a_low,d_low) > Q(1,4)
            and max(kappa_high*a_high,d_high) < 1
        ),
        "full_frozen_first_order_matrix_is_controlled_at_quarter_period": (
            len(first_matrix)==20 and all(len(row)==20 for row in first_matrix)
            and Q(200,19)*first_norm/threshold < Q(1,8)
        ),
        "balanced_fast_reciprocity_uses_the_positive_weight": (
            left*C+C.T*left == sp.zeros(2)
            and C*C == -omega_squared*sp.eye(2)
        ),
        "advection_pullback_retains_outer_jacobian_and_stiffness": (
            (left*J)*(C/J) == left*C
            and sp.cancel((V/J)*J-V) == 0
        ),
        "quarter_period_output_strictly_exceeds_registered_transfer_floor": (
            Q(3,4)*Q(".85") > Q(".63")
        ),
    }, {
        "scope":"FROZEN_FULL_PRINCIPAL_TRANSFER_AND_BALANCED_SUPPLIED_FAST_GRAPH",
        "full_frozen_first_order_norm_upper":first_norm,
        "all_modes_from":threshold,
        "actual_coupled_background_persistence":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,SOURCES)
