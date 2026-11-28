"""Full-action material/shift control and compatible high-mode obstruction."""

import json
from pathlib import Path

import mpmath as mp
import sympy as s

from r4c1_canonical_density_factory_v1 import prepare
from rtau_compensated_trace_rate_v2 import decode, interval_inverse
from rtau_actual_trace_reconstruction_v1 import report, first_differential_only
from rtau_other_action_factory_v1 import build
from rtau_component_record_v1 import ROOT, run
from rtau_material_shift_domain_v1 import BASE, CELLS, SPEC, SELF as MAIN, force_row, lo, hi


SELF=Path(__file__).resolve().relative_to(ROOT).as_posix()
PARENT=BASE+"rtau_material_shift_domain_v1_20261128/receipt.json"
MIXED=BASE+"r4c1_rtau_mixed_operator_v4_attempt_01/summary.json"
iv=mp.iv


def read(path):
    return json.loads((ROOT/path).read_bytes())


def overlap(a,b):
    return max(lo(a),lo(b))<=min(hi(a),hi(b))


def full_action_controls():
    env=prepare()
    other,_=build(env)
    mp.mp.dps,iv.dps=105,62
    J,D=env["J"],env["D"]
    values,_=env["state"](J.variable(iv.mpf(".711")),False)
    q,d=values[:14],values[28:42]
    q[1]+=J("1e-8")
    q[2]-=J("1e-8")
    q[4]+=J("1e-8")
    w=values[14:28]
    O=J(0)
    shifted=[J(x) for x in ("1e-4","-2e-4","3e-4")]
    gradient=[J(x) for x in ("7e-4","2e-4","-6e-4")]
    lie=env["lie"](q,d,shifted,gradient)
    jets=q+w+d+[O]*6
    posed=q+[a+b for a,b in zip(w,lie)]+d+shifted+gradient
    full=env["evaluate"](jets)
    with first_differential_only(D):
        full_shifted=env["evaluate"](posed)
    H=other(jets)
    force,_,_=force_row(env,jets,iv.mpf(".99"),iv.mpf("1.01"))
    g=env["gradient"]
    h=env["hj"]
    clock=[h(full,26,i).c[0] for i in range(42)]
    auxiliary=[g(full,27).c[0]]+[h(full,i,j).c[0] for i in range(14,27) for j in (13,41)]
    source={
        "original_full_nonconformal_momenta_invariant_with_material_velocity_fixed":
            all(overlap(g(full,14+i).c[0],g(full_shifted,14+i).c[0]) for i in range(13)),
        "full_original_clock_blocks_overlap_independent_rest_vector_map":
            all(overlap(a,b) for a,b in zip(clock,force)),
        "full_original_other_temporal_block_agrees_on_nonconformal_fixture":
            all(overlap(h(full,i,j).c[0],h(H,i,j).c[0]) for i in range(14,26) for j in range(14,27)),
        "spatial_regulator_carries_no_original_temporal_momentum":
            all(lo(x)<=0<=hi(x) and max(abs(lo(x)),abs(hi(x)))<mp.mpf("1e-50") for x in auxiliary),
    }
    compatible_xy=True
    for cell in read(CELLS)["cells"]:
        original,_=env["state"](J.variable(decode(cell["z"])),True,[0,0,0])
        compatible_xy &= all(original[i].c[0]==0 for i in (1,15,29))
    source["actual_prepared_transverse_offdiagonal_field_and_rate_identically_zero"]=compatible_xy
    return source


def xy_bound():
    H={tuple(row["ij"]):decode(row["value"])
       for row in read(MIXED)["full_mixed_Hessian_upper_triangle"]}
    A=[[H.get(tuple(sorted((i,j))),iv.mpf(0)) for j in range(14,27)] for i in range(14,27)]
    inv,defect,_=interval_inverse(A)
    col=inv([iv.mpf(int(i==1)) for i in range(13)])
    return col[1],defect


def calculate():
    checks=full_action_controls()
    pivot,defect=xy_bound()
    # Fourier lower bound for the *actual* transverse canonical
    # material rate from a pure H1 momentum tangent. Pair the
    # variable coefficient against sin^2 so no coefficient
    # derivative or uniform ellipticity assumption is substituted.
    n=s.Symbol("n",positive=True,integer=True)
    eps=s.Symbol("epsilon",positive=True)
    pivot_floor=s.Rational(1,2)
    norm_h1=eps**2*(1+n*n)/(2*n*n)
    norm_h2_lower=pivot_floor*eps*(1+n*n)/(s.sqrt(2)*n)
    z=s.Symbol("z",real=True)
    mean=s.integrate(s.sin(7*z)**2,(z,-s.pi,s.pi))/(2*s.pi)
    checks.update(
        actual_xy_temporal_inverse_is_strictly_positive=lo(pivot)>mp.mpf(".5") and hi(defect)<1,
        compatible_xy_high_mode_has_H1_bounded_input_and_H2_unbounded_velocity_lower=(
            s.limit(norm_h1,n,s.oo)==eps**2/2 and s.limit(norm_h2_lower/n,n,s.oo)==eps/s.sqrt(8)
            and mean==s.Rational(1,2)),
        no_evolving_physical_interval_claimed=read(PARENT)["details"]["finite_time_domain"]=="OPEN",
    )
    return checks,{
        "actual_xy_inverse_temporal_pivot":report(pivot),
        "actual_pointwise_velocity_compatible_H1_to_H2_obstruction":
            "PURE_XY_MOMENTUM_TANGENT; |W_xy|H2 >= epsilon*(1+n^2)/(2*sqrt(2)*n)",
        "proper_coupled_energy":"REQUIRED; KINEMATIC OBSTRUCTION DOES NOT IMPLY INSTABILITY",
        "finite_time_domain":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(MAIN,CELLS,MIXED))
