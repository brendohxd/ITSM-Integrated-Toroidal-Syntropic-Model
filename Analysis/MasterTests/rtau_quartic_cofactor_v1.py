"""Actual raw quartic response, longitudinal cofactor and B-column sign test."""

from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
import json
from pathlib import Path

import mpmath as mp
import numpy as np

import rtau_odd_density_pivot_v1 as spatial
from rtau_actual_auxiliary_oracle_v1 import cell_grid, endpoint, mean_enclosure, rational, upper_abs
from rtau_actual_trace_reconstruction_v1 import radius, report
from rtau_compensated_trace_rate_v2 import decode
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
BASE = "Analysis/MasterTests/outputs/"
SPEC = "Theory/Gates/RES-001/RES001_RTAU_QUARTIC_COFACTOR_V1_SPEC_2026-11-28.md"
PARENT = BASE + "rtau_b_action_column_audit_v2_20261127/receipt.json"
BACTION = BASE + "rtau_b_action_column_v1_20261127/receipt.json"
MOMENTUM = BASE + "rtau_moving_momentum_probes_v1_20261127/receipt.json"
PIVOT = BASE + "rtau_odd_density_pivot_v2_20261127/receipt.json"
SOLVE = BASE + "rtau_projected_joint_solve_v1_20261125/receipt.json"
LONG = BASE + "rtau_longitudinal_lift_drift_v1_20261127/receipt.json"
MIXED = BASE + "r4c1_rtau_mixed_operator_v4_attempt_01/summary.json"
SPATIAL = "Analysis/MasterTests/rtau_odd_density_pivot_v1.py"
INPUTS = (BACTION, MOMENTUM, PIVOT, SOLVE, LONG, MIXED, SPATIAL)
COUNT = 128
DEGREE = 10
SCALE = 10**12
iv = mp.iv


def read(name):
    return json.loads((ROOT/name).read_bytes())


def frac(x):
    return rational(x.numerator,x.denominator)


def upper(x):
    return endpoint(x,1)


def outward(x):
    return str(mp.ceil(upper(x)*10**14)/10**14)


def cell_batch(indices):
    spatial.COUNT = COUNT
    return spatial.batch(indices)


def table():
    indices = [list(range(i,COUNT,12)) for i in range(12)]
    with ProcessPoolExecutor(max_workers=12) as pool:
        data = sorted(item for batch in pool.map(cell_batch,indices) for item in batch)
    assert [i for i,_ in data]==list(range(COUNT))
    return [{k:tuple(map(decode,x)) if k=="rate" else decode(x) for k,x in r.items()}
            for _,r in data]


def base_coefficients(rows):
    result = []
    for r in rows:
        rx,ry,rz = r["rate"]
        a = r["a"]
        result.append({
            "a":a, "D2":r["leading"], "D1":r["slope"],
            "mass":r["mass"]-rx*r["p_x"]-ry*r["p_y"]+rz*r["P"]/2,
            "px":r["p_x"], "py":r["p_y"], "R":r["R"], "P":r["P"],
            "clock_long":rz/a, "xmean":rx/a**2, "ymean":ry/a**2,
            "k":r["pi_psi"]/(2*a), "alpha":r["alpha"], "inv_a2":1/a**2,
        })
    return result


def choose_trials(rows, grid):
    """Fit only the polynomial candidates. The verifier uses no midpoint data."""
    def middle(x):
        return float((endpoint(x,0)+endpoint(x,1))/2)

    vals = {k:np.array([middle(r[k]) for r in rows]) for k in rows[0]}
    z = np.array([middle(x) for x in grid])
    mode = np.arange(1,DEGREE+1)
    nn = z[:,None]*mode[None,:]
    sine,cosine = np.sin(nn),np.cos(nn)
    local = (-vals["D2"][:,None]*sine*mode**2+
             vals["D1"][:,None]*cosine*mode+vals["mass"][:,None]*sine)

    def primitive(values):
        zero = values-np.mean(values,axis=0)
        return (np.cumsum(zero,axis=0)-zero/2)*(np.pi/COUNT)

    dual = vals["inv_a2"].mean()
    local += vals["xmean"][:,None]*np.mean(vals["px"][:,None]*sine,axis=0)/dual
    local += vals["ymean"][:,None]*np.mean(vals["py"][:,None]*sine,axis=0)/dual
    local += vals["clock_long"][:,None]*primitive(vals["R"][:,None]*sine)
    output = {}
    for m in (3,4):
        d,chi = np.cos(m*z),np.sin(m*z)/m
        source = vals["clock_long"]*(.3*chi+primitive((vals["k"]-.3)*d))-vals["alpha"]*d
        fitted = np.linalg.lstsq(local,-source,rcond=None)[0]
        output[m] = list(map(lambda x:int(round(x*SCALE)),fitted))
    ref = Q(round(float(np.mean(vals["clock_long"]))*10**9),10**9)
    return output,ref


def certify_column(rows,grid,mode,scaled,ref,gain):
    candidates = [Q(c,SCALE) for c in scaled]
    k0 = rational(3,10)
    a0 = rational(17,16)
    pairs = []
    for z in grid:
        sine = [iv.sin(n*z) for n in range(1,DEGREE+1)]
        cosine = [iv.cos(n*z) for n in range(1,DEGREE+1)]
        f = sum(frac(c)*w for c,w in zip(candidates,sine))
        df = sum(n*frac(c)*cosine[n-1] for n,c in enumerate(candidates,1))
        ddf = -sum(n*n*frac(c)*sine[n-1] for n,c in enumerate(candidates,1))
        residual = sum(frac((n*n+Q(17,16))*c+
                            (ref*Q(3,10)/mode if n==mode else Q(0)))*sine[n-1]
                       for n,c in enumerate(candidates,1))
        pairs.append((f,df,ddf,residual,cosine[mode-1],sine[mode-1]/mode))

    other = [r["R"]*p[0]+(r["k"]-k0)*p[4] for r,p in zip(rows,pairs)]
    mean_other = mean_enclosure(other)
    # Independent integration by parts of the variable trace momentum.
    pref = -rational(11,5)*iv.sqrt(rational(3469,4620))
    by_parts = mean_enclosure([
        -r["a"]*iv.sin(z)/13000*r["P"]*p[0]+(r["a"]*r["P"]-pref)*p[1]/2
        +(r["k"]-k0)*p[4] for r,z,p in zip(rows,grid,pairs)
    ])
    mean_other = spatial.intersection(mean_other,by_parts)
    h = [value-mean_other for value in other]
    W = [spatial.intersection(x,-y) for x,y in zip(
        spatial.half_primitive(h), reversed(spatial.half_primitive(list(reversed(h)))))]
    avg = mean_enclosure([r["inv_a2"] for r in rows])
    tx = mean_enclosure([r["px"]*p[0] for r,p in zip(rows,pairs)])/avg
    ty = mean_enclosure([r["py"]*p[0] for r,p in zip(rows,pairs)])/avg
    residuals = [
        ref_res+(r["D2"]+1)*ddf+r["D1"]*df+(r["mass"]-a0)*f+
        r["xmean"]*tx+r["ymean"]*ty+r["clock_long"]*w+
        (r["clock_long"]-frac(ref))*k0*chi-r["alpha"]*d
        for r,w,(f,df,ddf,ref_res,d,chi) in zip(rows,W,pairs)
    ]
    defect = spatial.l2(residuals)
    factor = iv.exp(rational(4,13000))*(1+rational(1,13000))
    error = factor*gain*defect/iv.sqrt(2)
    radius_l2 = error/iv.sqrt(2)
    row = mean_other+radius(spatial.l2([r["R"] for r in rows])*radius_l2)
    norm_l2 = iv.sqrt(frac(sum(x*x for x in candidates)/2))+radius_l2
    norm_h1 = iv.sqrt(frac(sum((1+n*n)*x*x/2 for n,x in enumerate(candidates,1))))+error
    return row,norm_l2,norm_h1,{
        "trial_scaled_by_1e12":scaled, "projected_defect_L2_upper":outward(defect),
        "trace_H1_error_upper":outward(error), "longitudinal_mean":report(row),
        "trial_longitudinal_flux":report(mean_other),
    }


def cofactor_overlap(l3,l4,ratio_B,f_l2):
    """Use normalized correlated cofactors; their individual boxes are not fitted."""
    p3 = decode(ratio_B["sin3"]["longitudinal_pivot"]["endpoints"])
    p4 = decode(ratio_B["sin4"]["longitudinal_pivot"]["endpoints"])
    norm_sq = l3**2+l4**2
    if endpoint(norm_sq,0)<=0:
        return None,None,None
    if endpoint(l3,0)>0 and endpoint(p3,0)>0:
        b, f = p4/p3, l4/l3
        overlap = (rational(1,4)+b*f/3)/iv.sqrt((1+b**2)*(1+f**2))
    else:
        overlap = (p4*l4/3+p3*l3/4)/iv.sqrt((p3**2+p4**2)*norm_sq)
        f = l4/l3 if endpoint(l3,0)>0 or upper(l3)<0 else None
    a = rational(13000,12999)
    ratio = a*f_l2/rational(573,10000)
    d_A = frac(Q(read(SOLVE)["details"]["rational_constants"]["auxiliary_gradient"]))*iv.mpf(".11726")
    return overlap+radius(ratio*d_A), f, iv.sqrt(norm_sq)


def refine_column(overlap, f_l2, f_h1, k_dev):
    cert = read(PARENT)["details"]
    schur = read(BACTION)["details"]["ward_schur"]
    old_fast = iv.mpf(read(MOMENTUM)["details"]["fast_trace_H1_upper"])
    # The stored trace and mean terms depend linearly on the fast trace
    # norms. Bound their common improvement factor before applying it.
    shrink = iv.mpf(max(upper(f_h1/old_fast),upper(f_l2/(old_fast*iv.mpf(".707107")))))
    corr = schur["configuration_contribution_caps"]
    trace = shrink*sum((iv.mpf(corr[k]) for k in ("trace","trace_gradient","transverse_mean")),iv.mpf(0))
    factors = [decode(r["endpoints"]) for r in schur["B_trace_velocity_factor"]]
    factors_z = [decode(r["endpoints"]) for r in schur["B_longitudinal_velocity_factor"]]
    H = {tuple(r["ij"]):decode(r["value"]) for r in read(MIXED)["full_mixed_Hessian_upper_triangle"]}
    amax = rational(13000,12999)
    a = iv.mpf([endpoint(1/amax,0),endpoint(amax,1)])
    C = [H.get((12,14+i),iv.mpf(0)) for i in range(13)]
    C[5] -= rational(3,10)/a
    coeff = lambda v:sum((x*y for x,y in zip(C,v)),iv.mpf(0))/a
    leading = iv.mpf(cert["clock_overlap_coefficient"])
    ratio = amax*f_l2/iv.mpf(".0573")
    d_A = frac(Q(read(SOLVE)["details"]["rational_constants"]["auxiliary_gradient"]))*iv.mpf(".11726")
    chi = rational(1,3)+ratio*d_A
    wB = rational(1,26000)
    clock = chi*(upper_abs(coeff(factors)-leading)+wB*upper_abs(coeff(factors_z)))
    lcap = iv.mpf(read(LONG)["details"]["R_abs"])
    primitive = amax**2*(upper_abs(factors[5])+wB*upper_abs(factors_z[5]))*(
        lcap*(f_l2+ratio*iv.mpf(".11726")) + k_dev*(1+ratio*d_A))
    rest = trace+primitive+clock+iv.mpf(corr["clock_gradient"])+iv.mpf(corr["moving_frame"])
    assert upper(rest)<mp.mpf(cert["affine_configuration_remainder_upper"])
    coarse = radius(iv.mpf(cert["configuration_half_width_upper"]))
    result = coarse if overlap is None else spatial.intersection(leading*overlap+radius(rest),coarse)
    return result,rest


def calculate():
    mp.mp.dps,iv.dps = 100,60
    raw = table()
    grid = list(cell_grid(2*COUNT))[:COUNT]
    spatial.COUNT = COUNT
    rows = base_coefficients(raw)
    trials,ref = choose_trials(rows,grid)
    gain = frac(Q(read(SOLVE)["details"]["rational_constants"]["normalized_projected_green"]))
    units = [certify_column(rows,grid,m,trials[m],ref,gain) for m in (3,4)]
    l3,l4 = [v[0] for v in units]
    f_l2 = iv.sqrt(2*(units[0][1]**2+units[1][1]**2))
    f_h1 = iv.sqrt(2*(units[0][2]**2+units[1][2]**2))
    k_dev = iv.mpf(max(upper(upper_abs(r["k"]-rational(3,10))) for r in rows))
    cofactor,ratio,pivot = cofactor_overlap(l3,l4,read(PIVOT)["details"]["odd_columns"],f_l2)
    refined,rest = refine_column(cofactor,f_l2,f_h1,k_dev)
    checks = {
        "positive_force_on_entire_inherited_half_grid":all(endpoint(r["Y"],0)>0 for r in raw),
        "same_two_stipulated_quartic_probes":set(trials)=={3,4},
        "actual_quartic_trace_uniform_bounds_tighten_prior":upper(f_h1)<mp.mpf(".976376"),
        "actual_clock_coefficient_split_consistent":upper(k_dev)<mp.mpf(".0001"),
        "B_interval_and_main_remainder_tighten":upper(rest)<mp.mpf(".206057491"),
    }
    return checks,{
        "half_circle_cells":COUNT, "clock_longitudinal_reference_factor":str(ref),
        "quartic_probe_columns":{f"cos{m}":u[3] for m,u in zip((3,4),units)},
        "actual_quartic_trace_L2_upper":outward(f_l2),
        "actual_quartic_trace_H1_upper":outward(f_h1),
        "quartic_cofactor_norm":None if pivot is None else report(pivot),
        "quartic_ratio_ell4_over_ell3":None if ratio is None else report(ratio),
        "phase_fixed_clock_overlap":None if cofactor is None else report(cofactor),
        "B_configuration_remainder_upper":outward(rest),
        "B_configuration_pairing":report(refined),
        "B_configuration_sign":"POSITIVE_ON_ROOT_BOX" if endpoint(refined,0)>0 else (
            "NEGATIVE_ON_ROOT_BOX" if upper(refined)<0 else "UNRESOLVED"),
        "full_cross_block":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,INPUTS)
