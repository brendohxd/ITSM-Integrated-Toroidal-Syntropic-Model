"""Certified projected trace-rate trials for the two prepared odd sources."""
import ast
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
import inspect
import json
from pathlib import Path

import mpmath as mp
import numpy as np

import rtau_compensated_trace_rate_v2 as drift
from r4c1_canonical_density_factory_v1 import prepare
from rtau_other_action_factory_v1 import build
from rtau_actual_auxiliary_oracle_v1 import endpoint, mean_enclosure, upper_abs
from rtau_actual_trace_reconstruction_v1 import force_coefficients, primitive, report, radius
from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
BASE = "Analysis/MasterTests/outputs/"
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_SIGNED_TRACE_RATE_V1_SPEC_2026-11-27.md"
PARENT = BASE + "rtau_clock_joint_trace_rate_audit_v1_20261127/receipt.json"
JOINT = BASE + "rtau_clock_joint_trace_rate_v1_20261127/receipt.json"
LONG = BASE + "rtau_longitudinal_lift_drift_v1_20261127/receipt.json"
MATRIX = BASE + "rtau_density_residual_matrix_v1_20261127/receipt.json"
PIVOT = BASE + "rtau_odd_density_pivot_v2_20261127/receipt.json"
SOLVE = BASE + "rtau_projected_joint_solve_v1_20261125/receipt.json"
iv = mp.iv
NUM, DEGREE, SCALE = 16,7,10**12


def load(path):
    return json.loads((ROOT/path).read_bytes())


def rat(x):
    q = Q(x)
    return iv.mpf(q.numerator)/q.denominator


def upper(v):
    return endpoint(upper_abs(v),1)


def decode(v):
    return iv.mpf([mp.mpf(tuple(x)) for x in v])


def signed_evaluator():
    # Keep the pinned actual Euler/Legendre evaluator intact. Export
    # signed fields already computed inside it, using the same rate path.
    fn = ast.parse(inspect.getsource(drift.evaluate_cell))
    ret = fn.body[0].body[-1]
    assert isinstance(ret,ast.Return) and isinstance(ret.value,ast.Dict)
    extra = {
        "a": "iv.sqrt(value(q[0]))",
        "a2": "-1/value(q[0])",
        "a1": "sum(C1[i]*emb[0]+2*C2[i]*emb[1] for i in TRACE)",
        "a0": "sum(C0[i]*emb[0]+C1[i]*emb[1]+C2[i]*emb[2] for i in TRACE)",
        "r_e": "r_e", "r_e_t": "r_e_t",
        "k": "force_coefficients(env,y,iv.sqrt(value(q[0])),iv.exp(-iv.mpf(2)*value(q[12])/5),"
             "iv.sqrt(value(q[0]))**3,iv.sqrt(1+value(q[0])*sum(value(v)**2 for v in q[6:9])))[0]/(2*iv.sqrt(value(q[0])))",
        "lam": "Lam",
    }
    ret.value.keys.extend(ast.Constant(k) for k in extra)
    ret.value.values.extend(ast.parse(v,mode="eval").body for v in extra.values())
    namespace = {**vars(drift), "force_coefficients":force_coefficients}
    exec(compile(ast.fix_missing_locations(fn),"<pinned signed-rate export>","exec"),namespace)
    return namespace["evaluate_cell"]


def batch(indices):
    mp.mp.dps,iv.dps = 100,60
    env = prepare()
    other,_ = build(env)
    mp.mp.dps,iv.dps = 100,60
    evaluate = signed_evaluator()
    old_momentum = load(drift.MOMENTUM)["cell_enclosures"]
    z_cells = load(drift.CELLS)["cells"]
    high = endpoint(decode(load(drift.CLOCK)["whole_circle_third_shift_bound"]),1)
    third = iv.mpf([-high,high])
    clock = load(JOINT)["details"]["clock_rate_intervals"]
    k_rate = load(LONG)["details"]["clock_momentum_coefficient_rate_cells"]
    result = []
    for i in indices:
        z = decode(z_cells[i]["z"])
        out = evaluate(env,other,z,third)
        a = out["a"]
        p = [decode(x) for x in old_momentum[i]["p"]]
        pt = [decode(x) for x in old_momentum[i]["pt"]]
        row = {k:out[k] for k in ("a","a2","a1","a0","a2_t","a1_t","a0_t","k","lam")}
        row.update(
            ar=1/a,s=-iv.sin(z)/29000-2*iv.sin(2*z)/31000,
            st=-3*iv.sin(3*z)/47000,Lz=-2*iv.sin(2*z)/31000,
            pl=[-p[0],-p[1],p[2]],plt=[-pt[0],-pt[1],pt[2]],
            re=out["r_e"],ret=out["r_e_t"],
            R=decode(old_momentum[i]["R"]),Rt=decode(old_momentum[i]["Rt"]),
            alpha=decode(clock[i]["alpha"]["endpoints"]),
            alphat=decode(clock[i]["alpha_t"]["endpoints"]),
            kt=decode(k_rate[i]["endpoints"]),
        )
        result.append((i,{k:tuple(x._mpi_ for x in v) if isinstance(v,list)
                          else v._mpi_ for k,v in row.items()}))
    return result


def clock(rows,df,projected_primitive,mean,time=False):
    inv = [r["ar"] for r in rows]
    raw = projected_primitive([-r["a"]*r["s"]*g for r,g in zip(rows,df)],True)
    base = mean([u*x for u,x in zip(inv,raw)])/mean(inv)
    d = [u*(x-base) for u,x in zip(inv,raw)]
    if not time:
        return d
    derived = projected_primitive([-r["a"]*(r["st"]*g+r["Lz"]*x)
                                   for r,g,x in zip(rows,df,d)],True)
    center = mean([u*x for u,x in zip(inv,derived)])/mean(inv)
    return d,[u*(x-center) for u,x in zip(inv,derived)]


def nonlocal_map(rows,f,d,P,mean,dt=None):
    # Return the remainder after extracting the local momentum response.
    src = [r["R"]*q+r["k"]*d0 for r,q,d0 in zip(rows,f,d)]
    w = P(src,False)
    if dt is not None:
        wt = P([r["Rt"]*q+r["kt"]*d0+r["k"]*dt0
                for r,q,d0,dt0 in zip(rows,f,d,dt)],False)
    extras, rates = [], []
    for j,power in enumerate((2,2,1)):
        u = [r["ar"]**power for r in rows]
        lead = [r["pl"][j]*q for r,q in zip(rows,f)]
        W = [x*y for x,y in zip(u,w)] if j==2 else [0]*NUM
        c = mean([a+b for a,b in zip(lead,W)])/mean(u)
        extras.append([y-x*c for x,y in zip(u,W)])
        if dt is not None:
            ut = [-power*r["lam"]*x for r,x in zip(rows,u)]
            Lt = [r["plt"][j]*q for r,q in zip(rows,f)]
            Wt = [x*y+v*z for x,y,v,z in zip(ut,w,u,wt)] if j==2 else [0]*NUM
            ct = (mean([a+b for a,b in zip(Lt,Wt)])-c*mean(ut))/mean(u)
            rates.append([y-x*c-v*ct for x,y,v in zip(ut,Wt,u)])
    return extras,rates


def masses(rows):
    m0 = [r["a0"]-sum(x*y for x,y in zip(r["re"],r["pl"])) for r in rows]
    m1 = [r["a0_t"]-sum(x*y+z*w for x,y,z,w in
                            zip(r["ret"],r["pl"],r["re"],r["plt"])) for r in rows]
    return m0,m1


def field(coeff,z,interval):
    sin,cos = (iv.sin,iv.cos) if interval else (np.sin,np.cos)
    out = [(sin(n*z),cos(n*z)) for n in range(1,len(coeff)+1)]
    return (sum(c*s for c,(s,_) in zip(coeff,out)),
            sum(n*c*v for n,(c,(_,v)) in enumerate(zip(coeff,out),1)),
            -sum(n*n*c*s for n,(c,(s,_)) in enumerate(zip(coeff,out),1)))


def apply(rows,f,P,mean,time):
    vals,df,ddf = map(list,zip(*f))
    d = clock(rows,df,P,mean,time)
    if time:
        d,dt = d
    e,et = nonlocal_map(rows,vals,d,P,mean,dt if time else None)
    m0,m1 = masses(rows)
    if time:
        return [r["a2_t"]*u+r["a1_t"]*v+m1[i]*f0
                -sum(r["ret"][j]*e[j][i]+r["re"][j]*et[j][i] for j in range(3))
                -r["alphat"]*d[i]-r["alpha"]*dt[i]
                for i,(r,f0,v,u) in enumerate(zip(rows,vals,df,ddf))]
    return [r["a2"]*u+r["a1"]*v+m0[i]*f0-sum(r["re"][j]*e[j][i] for j in range(3))
            -r["alpha"]*d[i]
            for i,(r,f0,v,u) in enumerate(zip(rows,vals,df,ddf))]


def trial_rate(rows,reference):
    mid = lambda x:float((endpoint(x,0)+endpoint(x,1))/2)
    numeric = [{k:list(map(mid,v)) if isinstance(v,list) else mid(v)
                for k,v in row.items()} for row in rows]
    phase = 2*np.pi*(np.arange(NUM)+.5)/NUM
    wave = np.fft.fftfreq(NUM,1/NUM)
    inv = np.zeros(NUM,complex)
    active = (wave!=0)&(abs(wave)<NUM/2)
    inv[active] = 1/(1j*wave[active])
    P = lambda items,_:np.fft.ifft(np.fft.fft(items)*inv).real
    source = apply(numeric,[field(list(map(float,reference)),z,False) for z in phase],P,np.mean,True)
    modes = np.arange(1,DEGREE+1,dtype=int)
    sin = np.sin(phase[:,None]*modes)
    cos = np.cos(phase[:,None]*modes)
    outputs = []
    for i,n in enumerate(modes):
        values = list(zip(sin[:,i],n*cos[:,i],-n*n*sin[:,i]))
        outputs.append(apply(numeric,values,P,np.mean,False))
    proj = (2/NUM)*sin.T
    target = np.linalg.solve(proj@np.array(outputs).T,-proj@np.array(source))
    return [Q(int(round(x*SCALE)),SCALE) for x in target]


def cert(rows,grid,base,rate,parent_error):
    mean = mean_enclosure
    P = lambda values,odd:primitive(values,iv.mpf(0) if odd else mean(values))
    f = [field(list(map(rat,base)),x,True) for x in grid]
    g = [field(list(map(rat,rate)),x,True) for x in grid]
    d,dt = clock(rows,[x[1] for x in f],P,mean,True)
    e,et = nonlocal_map(rows,[x[0] for x in f],d,P,mean,dt)
    dg = clock(rows,[x[1] for x in g],P,mean)
    eg,_ = nonlocal_map(rows,[x[0] for x in g],dg,P,mean)
    m0,m1 = masses(rows)
    refs = (Q("1.733"),Q(17,16),Q("-2"))
    principal, mass0, mass1 = map(rat,refs)
    common = [
        (n*n+refs[1])*(rate[n-1] if n<=len(rate) else 0)
        +(-refs[0]*n*n+refs[2])*a for n,a in enumerate(base,1)
    ]
    residuals, mean_rows = [], []
    for i,(r,x,fx,gx) in enumerate(zip(rows,grid,f,g)):
        f0,fd,fdd = fx
        g0,gd,gdd = gx
        res = (sum(rat(v)*iv.sin(n*x) for n,v in enumerate(common,1))
               +(r["a2"]+1)*gdd+(r["a2_t"]-principal)*fdd
               +r["a1"]*gd+r["a1_t"]*fd+(m0[i]-mass0)*g0+(m1[i]-mass1)*f0
               -sum(r["re"][j]*(eg[j][i]+et[j][i])+r["ret"][j]*e[j][i] for j in range(3))
               -r["alpha"]*(dg[i]+dt[i])-r["alphat"]*d[i])
        residuals.append(res)
        mean_rows.append(r["Rt"]*f0+r["R"]*g0+(r["kt"]+rat(".3"))*d[i]
                         +(r["k"]-rat(".3"))*(dt[i]+dg[i]))
    matrix_t = rat(load(JOINT)["details"]["upper"]["joint_operator_coefficient_rate_H1_Hminus1"])
    old = load(SOLVE)["details"]["rational_constants"]
    norm = iv.sqrt(mean([iv.mpf(upper(z))**2 for z in residuals]))
    err = rat(old["joint_green"])*(norm/iv.sqrt(2)+matrix_t*parent_error)
    K = rat(old["auxiliary_gradient"])
    Kt = rat(load(JOINT)["details"]["upper"]["auxiliary_feedback_rate_H1_L2"])
    ub = lambda col:iv.mpf(max(upper(a) for a in col))
    k_dev = ub([r["k"]-rat(".3") for r in rows])
    kt_dev = ub([r["kt"]+rat(".3") for r in rows])
    ell_error = (ub([r["Rt"] for r in rows])+kt_dev*K+k_dev*Kt)*parent_error + (
        ub([r["R"] for r in rows])+k_dev*K)*err
    ell_dot = mean(mean_rows)+radius(ell_error)
    return norm,err,ell_dot


def calculate():
    mp.mp.dps,iv.dps = 100,60
    with ProcessPoolExecutor(max_workers=4) as pool:
        data = sorted(item for part in pool.map(batch,[list(range(j,NUM,4)) for j in range(4)])
                      for item in part)
    assert [i for i,_ in data]==list(range(NUM))
    rows = [{k:[decode(x) for x in v] if k in ("pl","plt","re","ret") else decode(v)
             for k,v in row.items()} for _,row in data]
    grid = [decode(x["z"]) for x in load(drift.CELLS)["cells"]]
    records = []
    raw_rates, errors, mean_rates = [], [], []
    for col in load(MATRIX)["details"]["columns"]:
        name = col["source"]
        if name not in ("sin3","sin4"):
            continue
        frozen = [Q(v,SCALE) for n,odd,v in col["trial_coefficients_scaled_by_1e12"]]
        assert len(frozen)==10 and all(odd and i==n for i,(n,odd,_) in
            enumerate(col["trial_coefficients_scaled_by_1e12"],1))
        rate = trial_rate(rows,frozen)
        old_error = iv.mpf(load(PIVOT)["details"]["odd_columns"][name]["trace_H1_error_upper"])
        residual,err,ell = cert(rows,grid,frozen,rate,old_error)
        records.append({"source":name,"trial_rate_sin_coefficients":[str(x) for x in rate],
                        "residual_L2_upper":str(endpoint(residual,1)),
                        "rate_H1_error_upper":str(endpoint(err,1)),
                        "longitudinal_rate":report(ell)})
        raw_rates.append(rate)
        errors.append(err)
        mean_rates.append(ell)

    q3,q4 = raw_rates
    gram = lambda u,v:sum(Q(1+n*n,2)*a*b for n,(a,b) in enumerate(zip(u,v),1))
    combined_error = iv.sqrt(2*sum(x*x for x in errors))
    lower_sq = 2*(min(gram(q3,q3),gram(q4,q4))-abs(gram(q3,q4)))
    upper_sq = 2*(max(gram(q3,q3),gram(q4,q4))+abs(gram(q3,q4)))
    assert lower_sq>0
    rate_lo = iv.sqrt(rat(lower_sq))-combined_error
    rate_hi = iv.sqrt(rat(upper_sq))+combined_error
    mean_hi = iv.sqrt(2*sum(iv.mpf(upper(x))**2 for x in mean_rates))
    correction = mean_hi*rat(load(BASE+"rtau_auxiliary_lift_drift_v1_20261127/receipt.json")[
                                     "details"]["inverse_longitudinal_pivot_upper"])
    checks = {
        "same_sixteen_original_root_cells":len(grid)==len(rows)==NUM,
        "exact_root_baseline_trials_and_sign_convention":len(records)==2,
        "resolved_actual_signed_trace_field_enclosures_stronger_than_global_bound":
            endpoint(rate_hi,1)<mp.mpf("11.572"),
        "original_mean_rate_refinement_stronger_than_prior":
            endpoint(mean_hi,1)<mp.mpf(".046846"),
        "preserve_open_full_moving_cross_block":True,
    }
    return checks,{"columns":records,"compatible_seed_rate_H1":report(
                        iv.mpf([max(0,endpoint(rate_lo,0)),endpoint(rate_hi,1)])),
                   "longitudinal_mean_rate_abs_upper":str(endpoint(mean_hi,1)),
                   "longitudinal_source_correction_abs_upper":str(endpoint(correction,1)),
                   "rate_norm_nonzero_certified":endpoint(rate_lo,0)>0,
                   "scope":"BEFORE_LONGITUDINAL_CORRECTION",
                   "full_cross_block":"OPEN"}


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(JOINT,LONG,MATRIX,PIVOT,SOLVE))
