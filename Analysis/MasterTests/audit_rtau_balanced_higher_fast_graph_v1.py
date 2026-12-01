"""Independent full frozen matrix and moving-flux controls."""
from pathlib import Path

import numpy as np
from scipy.linalg import expm
import sympy as sp

from rtau_component_record_v1 import ROOT,run
from rtau_material_shift_domain_v1 import read
from rtau_reciprocal_mixed_core_v1 import mpf_exact


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_BALANCED_HIGHER_FAST_GRAPH_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_balanced_higher_fast_graph_v1_20261130/receipt.json"
SYMBOL = "Analysis/MasterTests/outputs/rtau_mixed_principal_assembly_v1_20261104/receipt.json"


def midpoint(interval):
    lo,hi = map(mpf_exact,interval)
    return float((lo+hi)/2)


def centre_matrix(entries):
    return np.array([
        [complex(midpoint(entry["real"]),midpoint(entry["imag"])) for entry in row]
        for row in entries
    ])


def calculate():
    state = read(SYMBOL)
    A2 = centre_matrix(state["highest_quartic_matrix_binary"])
    A1 = centre_matrix(state["first_mixed_matrix_binary"])
    omega = np.sqrt(-(A2[18,19]*A2[19,18]).real)
    k0 = read(PARENT)["details"]["all_modes_from"]
    transfers = []
    for k in (k0,2*k0,4*k0):
        step = expm((A2+A1/k)*np.pi/(2*omega))
        transfers.append(abs(step[18,19]) > 0.63)

    z,t,x = sp.symbols("z t x",real=True)
    phi = z+t*sp.sin(z)/7
    jacobian = sp.diff(phi,z)
    coefficient = 2+sp.cos(x)/5
    field = sp.sin(x)+sp.cos(2*x)/3
    original_flux = -sp.diff(coefficient*sp.diff(field,x),x)
    transformed_flux = -sp.diff(
        coefficient.subs(x,phi)*sp.diff(field.subs(x,phi),z)/jacobian,z
    )/jacobian
    points = ((0,0),(0,sp.Rational(1,3)),(sp.pi,sp.Rational(1,5)))
    defect = transformed_flux-original_flux.subs(x,phi)
    frozen_weight = sp.diag(5,7)
    fast = sp.Matrix([[0,sp.Rational(1,5)],[-sp.Rational(1,7),0]])
    k = sp.Symbol("n",integer=True,positive=True)
    frozen = k*k*fast
    h1_form = (1+k*k)*frozen_weight
    lifted_form = h1_form+frozen.T*h1_form*frozen
    return {
        "complete_material_frozen_matrix_retains_transfer_at_independent_midpoint": all(transfers),
        "direct_scalar_coordinate_pullback_keeps_both_flux_jacobians": all(
            sp.simplify(defect.subs({z:point,t:time})) == 0 for point,time in points
        ),
        "dropping_outer_flux_jacobian_changes_moving_operator": (
            sp.simplify((transformed_flux*(jacobian-1)).subs({z:0,t:sp.Rational(1,3)})) != 0
        ),
        "balanced_lifted_graph_is_skew_and_has_h3_growth_weight": (
            (lifted_form*frozen+frozen.T*lifted_form).applyfunc(sp.expand) == sp.zeros(2)
            and sp.degree(sp.expand(lifted_form[0,0]),k) == 6
        ),
    }, {"fixture":"FULL_INTERVAL_MIDPOINT_MATRIX_AND_INDEPENDENT_EXACT_GRAPH"}


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,(SYMBOL,))
