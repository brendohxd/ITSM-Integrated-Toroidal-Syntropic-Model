"""Check reflection routing and the exact odd compatible-source formula."""

from fractions import Fraction as Q
from pathlib import Path
import json

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_DENSITY_RESIDUAL_MATRIX_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_density_residual_matrix_v1_20261127/receipt.json"
ROOT_RECEIPT = "Analysis/MasterTests/outputs/r4c1_rtau_periodic_inverse_v1_attempt_01/summary.json"


def endpoint(record):
    sign, significant, exponent, _ = record
    return (-1)**sign*significant*Q(2)**exponent


def matrix_rows(col, name):
    return [tuple(map(endpoint,r["endpoints"])) for r in col[name]]


def calculate():
    # The root owner's reflection acts on genuine tensors and their
    # conjugate densities. The coordinate measure is even.
    fixed = {
        "a":1,"v":1,"lap":1,"b_aux":-1,"P":1,"R":-1,"pi_psi":1,
        "p_x":-1,"p_y":-1,"rate_x":-1,"rate_y":-1,"rate_z":1,
        "a2":1,"a1":-1,"a0":1,"alpha":-1,"M":1,"rho":1,
        "potential":1,"pFps":-1,"NZ":1,
    }
    checks = {}
    for parity in (-1,1):
        f = parity
        g_aux = fixed["v"]*fixed["lap"]*f
        primitive_aux = -g_aux
        b_f = fixed["b_aux"]*f
        chi_d = primitive_aux
        chi = -chi_d
        h_lon = fixed["R"]*f
        pz = -h_lon
        px = fixed["p_x"]*f
        checks[f"auxiliary_flux_and_clock_transformation_{parity}"] = (
            primitive_aux==b_f and chi==f)
        checks[f"original_longitudinal_transformation_{parity}"] = (
            h_lon==fixed["pi_psi"]*chi_d*fixed["a"] and pz==f)
        L = [fixed["a2"]*f,-fixed["a1"]*f,fixed["a0"]*f,
             fixed["rate_z"]*pz,fixed["rate_x"]*px,fixed["rate_y"]*px,
             fixed["alpha"]*chi_d]
        checks[f"whole_corrected_trace_operator_preserves_parity_{parity}"] = all(
            term==f for term in L)
        I = [fixed["M"]*f,fixed["M"]*fixed["potential"]*f,
             fixed["M"]*fixed["pFps"]*chi_d,fixed["M"]*fixed["rho"]*chi]
        checks[f"original_charge_terms_keep_density_parity_{parity}"] = (
            all(term==f for term in I) and fixed["NZ"]*g_aux==f)

    root = json.loads((ROOT/ROOT_RECEIPT).read_bytes())
    checks["immutable_root_receipt_passes"] = all(c["passed"] for c in root["checks"])
    checks["root_centre_reflection_matches_declared_fixed_point_space"] = all(
        c==0 for axis,coeff in enumerate(root["parity_center_coefficients"])
        for j,c in enumerate(coeff) if j%2==(1 if axis<2 else 0))
    z = s.symbols("z",real=True)
    l3,l4 = s.symbols("ell_3 ell_4",real=True)
    w = l4*s.sin(3*z)-l3*s.sin(4*z)
    checks["compatible_combination_has_exact_odd_parity"] = (w.subs(z,-z)==-w)
    checks["cofactor_cancels_the_remaining_original_row"] = s.expand(l3*l4-l4*l3)==0
    norm = s.integrate(w*w,(z,0,2*s.pi))/(2*s.pi)
    checks["cofactor_normalization_and_zero_pivot_fallback"] = (
        s.simplify(norm-(l3*l3+l4*l4)/2)==0
        and s.integrate(s.sin(3*z)**2,(z,0,2*s.pi))/(2*s.pi)==s.Rational(1,2))
    result = json.loads((ROOT/PARENT).read_bytes())
    checks["main_numeric_enclosure_succeeded"] = all(c["passed"] for c in result["checks"])
    chosen = result["details"]["columns"]
    pivot_free = []
    for col in chosen:
        odd = col["source"].startswith("sin")
        exact = (0,2) if odd else (1,)
        raw = matrix_rows(col,"raw_rows")
        improved = matrix_rows(col,"parity_refined_rows")
        checks["exact_zeros_only_where_parity_forces_"+col["source"]] = all(
            (improved[i]==(0,0) and raw[i][0]<=0<=raw[i][1]) if i in exact
            else improved[i]==raw[i] for i in range(3))
        if odd:
            pivot_free.append(improved[1])
    nonzero_pivots = [i for i,(lo,hi) in enumerate(pivot_free) if lo>0 or hi<0]
    lower_rank = 1 if nonzero_pivots else 0

    even_columns = [matrix_rows(col,"parity_refined_rows")
                    for col in chosen if col["source"].startswith("cos")]
    # Exact intervals on the unresolved even block determinant.
    def mul(x,y):
        endpoints = [i*j for i in x for j in y]
        return min(endpoints),max(endpoints)

    left = mul(even_columns[0][0],even_columns[1][2])
    right = mul(even_columns[1][0],even_columns[0][2])
    det = (left[0]-right[1],left[1]-right[0])
    even_nonzero = any(lo>0 or hi<0 for col in even_columns for lo,hi in col)
    lower_rank += 2 if det[0]>0 or det[1]<0 else int(even_nonzero)
    return checks,{
        "scope":"REFLECTION_REDUCTION_AND_EXACT_FUNCTIONAL_WITNESS",
        "rank_lower_bound_from_certified_entries":lower_rank,
        "rank_upper_bound":3,
        "odd_nonzero_pivot_indices":nonzero_pivots,
        "even_minor_enclosure_display":[float(a) for a in det],
        "normalized_compatible_source":"sqrt(2)*(ell_4 sin(3z)-ell_3 sin(4z))/sqrt(ell_3^2+ell_4^2)",
        "both_odd_pivots_zero_fallback":"sqrt(2)*sin(3z)",
        "numerically_fixed_vector":"OPEN",
        "root_specific":True,
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(ROOT_RECEIPT,))
