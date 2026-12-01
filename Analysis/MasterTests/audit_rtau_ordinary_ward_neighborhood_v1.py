"""Independent mixed metric trace, stationary shear and Ward flux controls."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_SPEC_2026-12-01.md"
PARENT = "Analysis/MasterTests/outputs/rtau_ordinary_ward_neighborhood_v1_20261201/receipt.json"


def calculate():
    shear = sp.Matrix([[1,sp.Rational(1,7),sp.Rational(1,3)],[0,1,-sp.Rational(1,4)],[0,0,1]])
    h = shear.T*shear
    inverse = h.inv()
    normal = inverse[:,2]
    kappa = inverse[2,2]
    ell = normal/kappa
    transverse = inverse-normal*normal.T/kappa
    trow = -kappa*sp.Matrix([[transverse[0,0],2*transverse[0,1],transverse[1,1]]+[0]*6])/2
    tau = sp.Matrix([1,0,1]+[0]*6)
    q = sp.Matrix(sp.symbols("q0:8"))
    p = sp.Matrix(sp.symbols("p0:9"))
    eq = sp.Matrix([q[0],q[1],-q[0],*q[2:]])
    b_row = sp.Matrix([[0,0,0,*normal,0,0,0]])
    lift = eq+tau*((b_row*p-trow*eq)[0]/(trow*tau)[0])
    frame = sp.Matrix([0,0,0,*ell,0,0,0])
    # Construct the exact non-diagonal Ward column from the transverse tensor.
    vz = sp.eye(9)[:,5]
    ward_mixed_column = -trow.T/kappa
    mixed = ward_mixed_column*vz.T
    grad_projection = sp.eye(9)-frame*vz.T
    grad = -grad_projection.T*grad_projection
    stationary_momentum = mixed*frame

    t = sp.Symbol("t")
    c0 = sp.Matrix([[0,-2],[2,0]])
    c1 = c0+sp.diag(t,2*t)
    b0 = sp.Matrix([[1,-2]])
    b1 = b0+sp.Matrix([[t,t*t]])
    k0,k1 = b0*c0.inv(),b1*c1.inv()
    difference = (b1-b0-k0*(c1-c0))*c1.inv()

    m = sp.Matrix([[3,1],[1,2]])
    bg = sp.Matrix([[1,sp.Rational(1,4)],[-sp.Rational(1,2),2]])
    gg = -sp.Matrix([[2,sp.Rational(1,3)],[sp.Rational(1,3),3]])
    factor = (-bg).row_join(sp.eye(2))
    hh = factor.T*m.inv()*factor-sp.diag(gg,sp.zeros(2))
    swap = sp.zeros(2).row_join(sp.eye(2)).col_join(sp.eye(2).row_join(sp.zeros(2)))
    flux = swap*hh
    result = json.loads((ROOT/PARENT).read_bytes())["details"]
    return {
        "mixed_metric_curvature_graph_and_stationary_frame_direction": (
            trow[0,1]!=0 and ell[0]!=0 and ell[2]==1
            and (trow*lift-b_row*p).applyfunc(sp.expand)==sp.zeros(1,1)
            and grad*frame==sp.zeros(9,1) and b_row*stationary_momentum==sp.zeros(1,1)
        ),
        "stationary_complement_shear_retains_both_generator_drifts": (
            (k1-k0-difference).applyfunc(sp.cancel)==sp.zeros(1,2)
            and (b1-k1*c1).applyfunc(sp.cancel)==sp.zeros(1,2)
            and (b1-(k0+(b1-b0)*c1.inv())*c1).applyfunc(sp.cancel)!=sp.zeros(1,2)
        ),
        "ordinary_canonical_flux_is_symmetrized_before_any_coefficient_bound": (
            hh*flux==(hh*flux).T and hh*swap==flux.T
        ),
        "numeric_bounds_refer_to_actual_principal_scope": (
            Q(result["ordinary_adapted_energy_norm_lower"])==Q(1,10**8)
            and Q(result["ordinary_adapted_energy_norm_upper"])==10**8
            and Q(result["uniform_ordinary_principal_relative_energy_rate_upper"])==10**220
            and result["mixed_coupling_work_and_time_interval"]=="OPEN"
        ),
    }, {
        "scope":"INDEPENDENT_NONCONFORMAL_TRACE_STATIONARY_SHEAR_AND_SYMMETRIC_FLUX",
        "mixed_metric_curvature_trace_off_diagonal":str(trow[0,1]),
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT)
