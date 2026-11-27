"""Separate exact Fourier and quadratic-form checks of the prepared two-plane."""

from fractions import Fraction as Q
from pathlib import Path
import json

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_DENSITY_SYMPLECTIC_PAIR_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_density_symplectic_pair_v2_20261127/receipt.json"
MATRIX = "Analysis/MasterTests/outputs/rtau_density_residual_matrix_v1_20261127/receipt.json"
TRACE_BALL = "Analysis/MasterTests/outputs/rtau_odd_density_pivot_audit_v2_20261127/receipt.json"


def calculate():
    x,c3,c4 = s.symbols("x c3 c4",nonzero=True)
    r = s.Rational(1,13000)
    sin = lambda n:(x**n-x**(-n))/(2*s.I)
    w = c3*sin(3)+c4*sin(4)
    source = s.expand(-r*sin(1)*w)
    derivative = lambda p:s.expand(s.I*x*s.diff(p,x))
    # Read the primitive from the Laurent modes, independently of the
    # main script's trigonometric product-to-sum formula.
    harmonics = {
        int(term.as_powers_dict().get(x,0)):term/x**term.as_powers_dict().get(x,0)
        for term in s.Add.make_args(s.collect(source,x))
    }
    primitive = s.expand(sum(c*x**n/(s.I*n) for n,c in harmonics.items() if n))
    checks = {
        "odd_source_has_only_registered_nonzero_modes":set(harmonics)=={-5,-4,-3,-2,2,3,4,5},
        "primitive_matches_actual_longitudinal_source":s.expand(derivative(primitive)-source)==0,
        "primitive_is_odd_and_zero_mean":s.expand(primitive.subs(x,1/x)+primitive)==0
            and primitive.coeff(x,0)==0,
        "omitting_longitudinal_partner_is_detectable":source!=0,
    }
    a,a_z,dW,W = s.symbols("a az dW W",nonzero=True)
    # In the original equation e_z=W/a, not W. The extra mixed term
    # survives when the outer integrating factor is omitted.
    good = 2*a*a*(dW/a-W*a_z/a**2)+2*a*a_z*W/a
    bad = 2*a*a*dW+2*a*a_z*W
    checks["original_longitudinal_factor_detected"] = (
        s.simplify(good-2*a*dW)==0 and s.simplify(bad-2*a*dW)!=0)

    d = json.loads((ROOT/MATRIX).read_bytes())
    V = [
        {mode:Q(c,10**12) for mode,odd,c in col["trial_coefficients_scaled_by_1e12"] if odd}
        for col in d["details"]["columns"] if col["source"] in ("sin3","sin4")
    ]
    off = (V[0][4]+V[1][3])/2
    diag3,diag4 = V[0][3],V[1][4]
    error = Q(json.loads((ROOT/TRACE_BALL).read_bytes())["details"]["joint_compatible_trace_H1_error_less_than"])
    norm_upper = Q(116,1000)+error
    # Cauchy's inequality uses the Hilbert-Schmidt norm of the two trials.
    space_norm_squared = sum(v*v for col in V for v in col.values())
    checks["frozen_trial_Hilbert_Schmidt_cap"] = space_norm_squared<Q(116,1000)**2
    error += norm_upper/12999
    low,high = Q(573,10000)+error,Q(1007,10000)-error
    checks["lower_pairing_verified_by_principal_minors"] = (
        diag3>low and diag4>low and (diag3-low)*(diag4-low)>off**2)
    checks["upper_pairing_verified_by_principal_minors"] = (
        high>diag3 and high>diag4 and (high-diag3)*(high-diag4)>off**2)

    wAB = s.Symbol("omega_AB",nonzero=True)
    u,v = s.symbols("u v")
    omega = s.Matrix([[0,wAB],[-wAB,0]])
    scale = s.diag(1,1/wAB)
    checks["unit_normalization_is_canonical_in_declared_orientation"] = (
        scale.T*omega*scale==s.Matrix([[0,1],[-1,0]]))
    seed = s.Matrix([u,v])
    A,B = s.eye(2).col(0),s.eye(2).col(1)
    projection = ((seed.T*omega*B)[0]*A-(seed.T*omega*A)[0]*B)/wAB
    checks["two_plane_symplectic_projection_recovers_both_slots"] = projection==seed
    ext = s.diag(omega,s.zeros(2))
    a_i,a_q,b_i,b_q = s.symbols("a_i a_q b_i b_q")
    checks["fixed_charge_characteristic_shifts_leave_pair_invariant"] = (
        (s.Matrix([1,0,a_i,a_q]).T*ext*s.Matrix([0,1,b_i,b_q]))[0]==wAB)
    evidence = json.loads((ROOT/PARENT).read_bytes())
    checks["primary_v2_checks_and_all_six_original_rows"] = (
        all(c["passed"] for c in evidence["checks"])
        and set(evidence["details"]["B_original_residuals"])=={"auxiliary","momentum_x","momentum_y","momentum_z","I","U1"}
        and all(v==0 for v in evidence["details"]["B_original_residuals"].values()))
    return checks,{
        "scope":"INDEPENDENT_FOURIER_IDENTITIES_AND_RATIONAL_PAIRING_BOUND",
        "pairing_interval":["0.0573","0.1007"],
        "projection":"[Omega(X,B) A - Omega(X,A) B]/Omega(A,B)",
        "physical_kinetic_sign_or_time_domain":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(MATRIX,TRACE_BALL))
