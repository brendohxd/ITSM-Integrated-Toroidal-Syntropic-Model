"""Tighten the true longitudinal row for the two frozen odd trials."""

from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from pathlib import Path
import json

import mpmath as mp
import sympy as sp

from rtau_actual_auxiliary_oracle_v1 import cell_grid, endpoint, mean_enclosure, rational, upper_abs
from rtau_actual_trace_reconstruction_v1 import radius, report
from rtau_component_record_v1 import ROOT, run
from rtau_density_residual_matrix_v1 import raw_interval, supremum
from r4c1_canonical_density_factory_v1 import prepare
from rtau_actual_trace_reconstruction_v1 import first_differential_only, local_coefficients
from rtau_other_action_factory_v1 import build


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ODD_DENSITY_PIVOT_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_density_residual_matrix_audit_v1_20261127/receipt.json"
MATRIX = "Analysis/MasterTests/outputs/rtau_density_residual_matrix_v1_20261127/receipt.json"
SOLVE = "Analysis/MasterTests/outputs/rtau_projected_joint_solve_v1_20261125/receipt.json"
iv = mp.iv
COUNT = 64


def batch(indices):
    mp.mp.dps = 100
    iv.dps = 60
    env = prepare()
    other,_ = build(env)
    half = list(cell_grid(2*COUNT))[:COUNT]
    results = []
    with first_differential_only(env["D"]):
        for i in indices:
            row = local_coefficients(env,other,half[i])
            results.append((i,{k:tuple(t._mpi_ for t in x) if k=="rate" else x._mpi_
                               for k,x in row.items()}))
    return results


def table():
    parts = [list(range(j,COUNT,8)) for j in range(8)]
    with ProcessPoolExecutor(max_workers=8) as pool:
        data = sorted(item for part in pool.map(batch,parts) for item in part)
    assert [index for index,_ in data] == list(range(COUNT))
    return [{k:tuple(map(raw_interval,x)) if k=="rate" else raw_interval(x)
             for k,x in row.items()} for _,row in data]


def intersection(left,right):
    lo = max(endpoint(left,0),endpoint(right,0))
    hi = min(endpoint(left,1),endpoint(right,1))
    assert lo<=hi,"Disjoint rigorous enclosures"
    return iv.mpf([lo,hi])


def half_primitive(values):
    """Origin primitive over [0,pi], cell integration encloses all points."""
    step = iv.pi/COUNT
    partial = iv.mpf([0,endpoint(step,1)])
    accumulated = iv.mpf(0)
    result = []
    for x in values:
        result.append(accumulated+partial*x)
        accumulated += step*x
    return result


def l2(values):
    return iv.sqrt(mean_enclosure([upper_abs(x)**2 for x in values]))


def verify_source(rows, grid, record, gain):
    mode = int(record["source"][-1])
    trial = [(n,rational(c,10**12)) for n,odd,c in record["trial_coefficients_scaled_by_1e12"] if odd]
    assert len(trial)==len(record["trial_coefficients_scaled_by_1e12"])
    F = []
    for z in grid:
        f = df = ddf = residual_ref = iv.mpf(0)
        for n,c in trial:
            sin = iv.sin(n*z)
            f += c*sin
            df += n*c*iv.cos(n*z)
            ddf -= n*n*c*sin
            residual_ref += ((n*n+rational(17,16))*c-int(n==mode))*sin
        F.append((f,df,ddf,residual_ref))
    aux_primitive = half_primitive([p["v"]*p["lap"]*f[0] for p,f in zip(rows,F)])
    unweighted_clock = [u-r["b_aux"]*f[0] for r,f,u in zip(rows,F,aux_primitive)]
    inv_a = [1/r["a"] for r in rows]
    c_clock = -mean_enclosure([a*u for a,u in zip(inv_a,unweighted_clock)])/mean_enclosure(inv_a)
    chi = [a*(u+c_clock) for a,u in zip(inv_a,unweighted_clock)]

    # pi/(2a) may be shifted by any constant in the global mean only.
    # Its inhomogeneous spatial term is retained in the primitive.
    force_weights = [r["pi_psi"]*a/2 for r,a in zip(rows,inv_a)]
    constant_momentum = (
        min(endpoint(x,0) for x in force_weights)+max(endpoint(x,1) for x in force_weights))/2
    force_mean = mean_enclosure([(u-constant_momentum)*cp for u,cp in zip(force_weights,chi)])
    direct = mean_enclosure([r["R"]*f[0] for r,f in zip(rows,F)])+force_mean
    P0 = -rational(11,5)*iv.sqrt(rational(3469,4620))
    by_parts = mean_enclosure([
        r["a"]*(-iv.sin(z)/13000)*r["P"]*f[0]+(r["a"]*r["P"]-P0)*f[1]/2
        for r,f,z in zip(rows,F,grid)])+force_mean
    trial_mean = intersection(direct,by_parts)
    h = [r["R"]*f[0]+u*cp-trial_mean for r,f,u,cp in zip(rows,F,force_weights,chi)]
    forward = half_primitive(h)
    backward = [-x for x in reversed(half_primitive(list(reversed(h))))]
    W = [intersection(x,y) for x,y in zip(forward,backward)]
    weights = [a**2 for a in inv_a]
    mean_weight = mean_enclosure(weights)
    transverse = [mean_enclosure([r[k]*f[0] for r,f in zip(rows,F)])/mean_weight
                  for k in ("p_x","p_y")]
    defects = []
    for r,(f,df,ddf,ref),a,wt,Wcell,cp in zip(rows,F,inv_a,weights,W,chi):
        rx,ry,rz = r["rate"]
        mass = r["mass"]-rx*r["p_x"]-ry*r["p_y"]+rz*r["P"]/2
        defects.append(ref+(r["leading"]+1)*ddf+r["slope"]*df+
                       (mass-rational(17,16))*f+(rx*transverse[0]+ry*transverse[1])*wt+
                       rz*a*Wcell-r["alpha"]*cp)
    r = rational(1,13000)
    err = iv.exp(4*r)*(1+r)*gain*l2(defects)
    # Both exact and trial traces are odd. Their H1 error thus controls
    # their L2 error with the sharp first-harmonic factor 1/sqrt(2).
    vL = supremum([p["v"]*p["lap"] for p in rows])
    cp_gain = iv.exp(r)*(supremum([p["b_aux"] for p in rows])+vL)
    functional = l2([p["R"] for p in rows])+cp_gain*l2([u-constant_momentum for u in force_weights])
    total = trial_mean+radius(functional*err/iv.sqrt(2))
    return err,total,direct,by_parts


def calculate():
    mp.mp.dps = 100
    iv.dps = 60
    rows = table()
    grid = list(cell_grid(2*COUNT))[:COUNT]
    matrix = json.loads((ROOT/MATRIX).read_bytes())["details"]["columns"]
    gain = Fraction(json.loads((ROOT/SOLVE).read_bytes())["details"]["rational_constants"]["joint_green"])
    gain = rational(gain.numerator,gain.denominator)
    z = sp.symbols("z")
    a,p,f = [sp.Function(name)(z) for name in ("a","P","f")]
    R = (sp.diff(a,z)*p-a*sp.diff(p,z))/2
    actual = R*f+sp.diff(a*p*f,z)/2
    checked = sp.diff(a,z)*p*f+a*p*sp.diff(f,z)/2
    checks = {
        "exact_independent_longitudinal_integration_by_parts":sp.simplify(actual-checked)==0,
        "continuous_positive_force_branch_on_half_circle":all(endpoint(p["Y"],0)>0 for p in rows),
    }
    odd = {}
    pivots = []
    for record in matrix:
        if not record["source"].startswith("sin"):
            continue
        label = record["source"]
        err,total,direct,by_parts = verify_source(rows,grid,record,gain)
        old = raw_interval(record["parity_refined_rows"][1]["endpoints"])
        joint = intersection(old,total)
        checks[label+"_trace_error_improved"] = endpoint(err,1)<mp.mpf(record["trace_H1_error_upper"])
        checks[label+"_longitudinal_interval_improved"] = (
            endpoint(joint,1)-endpoint(joint,0)<endpoint(old,1)-endpoint(old,0))
        pivots.append(joint)
        odd[label] = {
            "trace_H1_error_upper":str(endpoint(err,1)),
            "longitudinal_pivot":report(joint),
            "trial_direct_functional":report(direct),
            "trial_by_parts_functional":report(by_parts),
        }
    ratio = None
    for i,p in enumerate(pivots):
        if endpoint(p,0)>0 or endpoint(p,1)<0:
            ratio = {"denominator":f"sin{3+i}", "other_over_pivot":report(pivots[1-i]/p)}
            break
    return checks,{"odd_columns":odd,"certified_nonzero_pivot_ratio":ratio,
                   "whole_root_uncertainty":True,"compatible_formula_owner":PARENT}


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(MATRIX,SOLVE))
