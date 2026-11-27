"""Independent Fourier, constraint and four-dimensional symplectic controls."""

from fractions import Fraction as Q
from pathlib import Path
import json

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_CONSTRAINED_FAST_TEST_LIFT_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_constrained_fast_test_lift_v2_20261127/receipt.json"
SOLVE = "Analysis/MasterTests/outputs/rtau_projected_joint_solve_v1_20261125/receipt.json"
ORDINARY = "Analysis/MasterTests/outputs/rtau_density_symplectic_pair_v2_20261127/receipt.json"


def data(path):
    return json.loads((ROOT/path).read_bytes())


def calculate():
    x = s.Symbol("x",nonzero=True)
    u,v = s.symbols("u v")
    sin = lambda n:(x**n-x**(-n))/(2*s.I)
    D = lambda p:s.I*x*s.diff(p,x)
    chi = u*sin(3)/3+v*sin(4)/4
    derivative = -sin(1)/29000-2*sin(2)/31000
    forcing = s.expand(derivative*chi/2)
    terms = {}
    for term in s.Add.make_args(forcing):
        n = int(term.as_powers_dict().get(x,0))
        terms[n] = terms.get(n,0)+term/x**n
    P = s.expand(sum(c*x**n/(s.I*n) for n,c in terms.items() if n))
    checks = {
        "fast_basis_gives_no_constant_momentum_source":0 not in terms,
        "exact_periodic_primitive_from_Laurent_coefficients":s.expand(D(P)-forcing)==0,
        "fast_momentum_source_not_silently_deleted":forcing!=0 and P!=0,
        "partner_primitive_is_odd":s.expand(P.subs(x,1/x)+P)==0,
        "clock_force_input_ignores_neither_spatial_harmonic":
            {abs(n) for n in terms}=={1,2,3,4,5,6},
    }

    # Compare the complete quotient pairing with the direct canonical
    # four-slot form. The mixed entries must survive the reduction.
    w,m,l,k = s.symbols("omega m l k",nonzero=True)
    a,b,f,g = (s.eye(4).col(i) for i in range(4))
    full = s.Matrix([[0,w,0,l],[-w,0,-m,0],[0,m,0,k],[-l,0,-k,0]])
    f_perp = f-(m/w)*a
    g_perp = g-(l/w)*b
    T = a.row_join(b).row_join(f_perp).row_join(g_perp)
    block = s.Matrix([[0,w,0,0],[-w,0,0,0],[0,0,0,k-m*l/w],[0,0,-k+m*l/w,0]])
    checks["direct_and_reduced_presymplectic_four_slot_form_match"] = (
        s.simplify(T.T*full*T-block)==s.zeros(4))
    checks["omitting_ordinary_fast_cross_terms_changes_reduced_pair"] = (
        s.simplify((f_perp.T*full*g_perp)[0]-k)==-m*l/w)
    checks["full_form_determinant_checks_both_planes"] = s.factor(full.det())==(w*k-l*m)**2
    fast_slots = s.Matrix([[0,0,1,0],[0,0,0,1]])
    checks["orthogonalization_keeps_both_fast_input_slots"] = fast_slots*T==fast_slots

    inherited = data(ORDINARY)
    result = data(PARENT)
    wk = Q(inherited["details"]["symplectic_pairing_interval"][0])
    k_perp = Q(result["details"]["ordinary_orthogonalized_pairing_interval"][0])
    checks["four_plane_determinant_has_positive_uniform_lower_bound"] = (
        (wk*k_perp)**2>Q(123,10**7))
    checks["primary_checks_and_corrected_source_disposition_verified"] = (
        all(c["passed"] for c in result["checks"])
        and result["details"]["earlier_control_upper_auxiliary_mean"]<-.24)
    return checks,{
        "scope":"INITIAL_FOUR_DIMENSIONAL_PAIRING_CONTROL",
        "four_slot_form_determinant_lower":"0.0000123",
        "reduced_force_pair":"k - m*l/omega",
        "symplectic_cross_term_is_retained":True,
        "asymptotic_kinetic_sign_or_coupled_evolution":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(SOLVE,ORDINARY))
