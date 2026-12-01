"""Independent checks of the ordinary Euler, normal current and kernel rate."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_uniform_reference_background_rate_v1_20261201/receipt.json"


def calculate():
    q,d,dt,u,n,nx,s,sx = sp.symbols("q d dt u N Nx S Sx")
    lie = 2*q+q**2/7
    lapse_lift = 1+q+q**2/5
    curvature = (1+q)*d+d*d/3
    local = (1+q)*u**2/2+d*q*u+d*d/4
    uhat = (dt-s*d-lie*sx+lapse_lift*nx)/n
    lagrangian = n*local.subs(u,uhat)-nx*curvature
    momentum = local.diff(u).subs(u,uhat)
    fixed_velocity_q = (n*local.diff(q).subs(u,uhat)-nx*curvature.diff(q)
                        +momentum*(-lie.diff(q)*sx+lapse_lift.diff(q)*nx))
    fixed_velocity_d = n*local.diff(d).subs(u,uhat)-nx*curvature.diff(d)-s*momentum

    # Non-diagonal contraction of the original projected covariant clock flux.
    t = sp.Rational(1,3)
    h_inverse = sp.Matrix([[1,0,t],[0,1,0],[t,0,2]])
    extrinsic = sp.Matrix([[2,0,sp.Rational(1,2)],[0,3,0],[sp.Rational(1,2),0,4]])
    dz = sp.Matrix([0,0,1])
    raised = (h_inverse*dz)
    k_trace = sp.trace(h_inverse*extrinsic)
    contraction = (k_trace*h_inverse-2*h_inverse*extrinsic*h_inverse)[2,2]
    diag_only = h_inverse[2,2]*k_trace-2*h_inverse[2,2]**2*extrinsic[2,2]
    normal_reg_current = (k_trace*raised-2*h_inverse*extrinsic*raised)[2]

    time = sp.Symbol("t", real=True)
    vv,pp,qq,ss = [sp.Function(name)(time) for name in ("v","p","q","s")]
    f = (2+qq)*pp**2/2+pp*ss*qq+ss**3/5
    f_p = (2+qq)*pp+ss*qq
    pi = vv*f_p
    energy = pp*f_p-f
    energy_chain = (pp*sp.diff(pi,time)/vv-pp*f_p*sp.diff(vv,time)/vv
                    -(pp**2/2+pp*ss)*sp.diff(qq,time)-(pp*qq+3*ss**2/5)*sp.diff(ss,time))

    # Complement removal for an ambient rate with nonzero residual derivative.
    ell = sp.Matrix([[1,2,1],[2,-1,1]])
    columns = sp.Matrix([[1,0],[0,1],[1,-1]])
    projection = sp.eye(3)-columns*(ell*columns).inv()*ell
    rate = sp.Matrix([1,2,3])
    detail = json.loads((ROOT/PARENT).read_bytes())["details"]
    return {
        "ordinary_euler_variation_retains_both_lapse_and_shift_partial_terms": (
            sp.simplify(lagrangian.diff(q)-fixed_velocity_q)==0
            and sp.simplify(lagrangian.diff(d)-fixed_velocity_d)==0
            and sp.simplify(momentum*lapse_lift.diff(q)*nx)!=0
            and sp.simplify(momentum*lie.diff(q)*sx)!=0
        ),
        "clock_flux_raises_both_extrinsic_indices_on_a_mixed_metric": (
            contraction==normal_reg_current and contraction!=diag_only
        ),
        "exact_density_legendre_derivative_eliminates_the_proper_rate_acceleration": (
            sp.simplify(sp.diff(energy,time)-energy_chain)==0
            and sp.simplify(sp.diff(energy,time)-energy_chain
                            -pp*f_p*sp.diff(vv,time)/vv)!=0
        ),
        "fixed_reference_kernel_extraction_is_not_the_identity_on_ambient_rates": (
            projection*projection==projection and projection*columns==sp.zeros(3,2)
            and ell*projection*rate==sp.zeros(2,1) and ell*rate!=sp.zeros(2,1)
            and Q(detail["weak_reference_kernel_extraction_upper"])*10**68
            ==Q(detail["uniform_actual_reference_mixed_rate_upper"])
        ),
    }, {
        "scope":"INDEPENDENT_NONDIAGONAL_CLOCK_CURRENT_AND_CANONICAL_EULER_CONTROLS",
        "missing_mixed_extrinsic_flux_coefficient":str(contraction-diag_only),
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT)
