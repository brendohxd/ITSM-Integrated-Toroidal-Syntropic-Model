"""Actual normalized other-action trace coefficient derivatives at the prepared event."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json

import mpmath as mp
import sympy as s

from r4c1_canonical_density_factory_v1 import prepare
from rtau_other_action_factory_v1 import build, coefficients
from rtau_actual_trace_reconstruction_v1 import first_differential_only, report
from rtau_actual_auxiliary_oracle_v1 import endpoint, upper_abs
from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_COMPENSATED_TRACE_RATE_V1_SPEC_2026-11-27.md"
PARENT = BASE + "rtau_longitudinal_lift_drift_audit_v1_20261127/receipt.json"
MOMENTUM = BASE + "rtau_trace_momentum_drift_v2_20261109/receipt.json"
CELLS = BASE + "rtau_strong_constraint_lift_v4_20261104/receipt.json"
CLOCK = BASE + "r4c1_rtau_clock_density_v3_attempt_01/summary.json"
OTHER = GATE + "RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md"
DRIFT = GATE + "RES001_RTAU_PLANAR_CURRENT_DRIFT_V2_REPORT_2026-11-19.md"
iv = mp.iv
TRACE = (0,3)
ELIM = (2,4,5)


def load(path):
    return json.loads((ROOT/path).read_bytes())


def decode(value):
    return iv.mpf([mp.mpf(tuple(x)) for x in value])


def norm(values):
    return iv.sqrt(sum((upper_abs(x)**2 for x in values),iv.mpf(0)))


def maximum(values):
    return iv.mpf(max(endpoint(upper_abs(x),1) for x in values))


def interval_inverse(M):
    mid = lambda x:(endpoint(x,0)+endpoint(x,1))/2
    size = len(M)
    midpoint = mp.matrix([[mid(x) for x in row] for row in M])
    point = mp.inverse(midpoint)
    pre = [[iv.mpf(mp.nstr(point[i,j],82)) for j in range(size)] for i in range(size)]
    zero = iv.mpf(0)
    defect = maximum([sum((upper_abs(int(i==j)-sum((pre[i][k]*M[k][j]
                         for k in range(size)),zero)) for j in range(size)),zero)
                      for i in range(size)])
    assert endpoint(defect,1)<1, ("ordinary material Legendre inverse", str(defect))
    inverse_cap = maximum([sum((upper_abs(x) for x in row),zero) for row in pre])/(1-defect)

    def solve(rhs):
        approximate = mp.lu_solve(midpoint,mp.matrix([mid(x) for x in rhs]))
        candidate = [iv.mpf(mp.nstr(x,82)) for x in approximate]
        residual = maximum([rhs[i]-sum((M[i][j]*candidate[j] for j in range(size)),zero)
                            for i in range(size)])
        error = endpoint(inverse_cap*residual,1)
        return [x+iv.mpf([-error,error]) for x in candidate]

    return solve,defect,inverse_cap


def evaluate_cell(env, other, z, third):
    J = env["J"]
    gradient, hj, lie = (env[k] for k in ("gradient","hj","lie"))
    y,_ = env["state"](J.variable(z),True,[third]*3)
    with first_differential_only(env["D"]):
        full = env["evaluate"](y)
    L = other(y)
    value = lambda jet:jet.c[0]
    D = lambda jet:J(coefficients=[jet.c[1],2*jet.c[2],iv.mpf(0)])
    q,vel,spatial,S,Sz = y[:14],y[14:28],y[28:42],y[42:45],y[45:48]
    v_z = list(map(D,vel))
    raw = coefficients(env,y,L)
    pi = raw["pi"]
    # The material normal-rate derivative uses the full action's original
    # Euler momenta in the twelve ordinary slots. The isolated action gives
    # the same ordinary momentum map and removes the force velocity slot.
    p_t = [gradient(full,i)-D(gradient(full,28+i)) for i in range(12)]
    lie_v = lie(vel,v_z,S,Sz)
    rhs = [p_t[i]-sum((hj(L,14+i,j)*vel[j]+hj(L,14+i,28+j)*v_z[j]
                       for j in range(14)),J(0))
           -sum((hj(L,14+i,14+j)*lie_v[j] for j in range(12)),J(0))
           for i in range(12)]
    kinetic = [[hj(L,14+i,14+j) for j in range(12)] for i in range(12)]
    solve,defect,inverse = interval_inverse([[value(t) for t in row] for row in kinetic])
    vn_t = solve(list(map(value,rhs)))
    velocity_t = [vn_t[i]+value(lie_v[i]) for i in range(12)]+[iv.mpf(0)]*2
    path = list(map(value,vel))+velocity_t+list(map(value,v_z))
    canonical_path = vel+v_z+p_t+[J(0)]*2

    F = raw["F"]
    ft = sum((F.g.get(j,J(0))*canonical_path[j] for j in range(42)),J(0))
    def part_t(i):
        return sum((F.h.get(tuple(sorted((i,j))),J(0))*canonical_path[j]
                    for j in range(42)),J(0))

    def action_derivative(index):
        return sum((value(hj(L,index,k))*rate for k,rate in enumerate(path)),iv.mpf(0))

    gq, gd, gqt, gdt = [], [], {}, {}
    for i in range(14):
        basis = [J(int(i==j)) for j in range(14)]
        T = lie(basis,[J(0)]*14,S,Sz)
        gq.append(gradient(L,i)+sum((T[j]*pi[j] for j in range(12)),J(0)))
        gd.append(gradient(L,28+i)+S[2]*pi[i])
        if i in TRACE:
            gqt[i] = action_derivative(i)+sum((value(T[j])*value(p_t[j]) for j in range(12)),iv.mpf(0))
            gdt[i] = action_derivative(28+i)+value(S[2])*value(p_t[i])

    M = value(raw["measure"])
    Lam = value(vel[0])/(2*value(q[0]))
    measure_log_rate = 3*Lam-(iv.mpf(2)/5)*value(vel[12])
    sigma = raw["Sigma"]
    ordinary = raw["normal_rates"]
    sigma_t = (sum((value(gq[i])*value(vel[i])+value(gd[i])*value(v_z[i])
                    for i in range(14)),iv.mpf(0))
               -sum((value(p_t[i])*value(ordinary[i]) for i in range(12)),iv.mpf(0))
               -ft.c[1])/M-sigma*measure_log_rate

    # Trace slots are diagonal at this event, so the log-measure gradient
    # has time derivative -2*Lam times its value for each trace slot.
    C0,C1,C2 = (raw[name] for name in ("C0","C1","C2"))
    t0,t1,t2 = {},{},{}
    for i in TRACE:
        logM_i = 1/(2*value(q[i]))
        t0[i] = ((gqt[i]-part_t(i).c[1])/M
                 -(C0[i]+sigma*logM_i)*measure_log_rate
                 -(sigma_t-2*Lam*sigma)*logM_i)
        t1[i] = (gdt[i]-value(part_t(i))-part_t(14+i).c[1])/M-C1[i]*measure_log_rate
        t2[i] = -value(part_t(14+i))/M-C2[i]*measure_log_rate

    emb = [value(q[0]),q[0].c[1],2*q[0].c[2]]
    emb_t = [value(vel[0]),vel[0].c[1],2*vel[0].c[2]]
    a2t = sum((t2[i]*emb[0]+C2[i]*emb_t[0] for i in TRACE),iv.mpf(0))
    a1t = sum((t1[i]*emb[0]+C1[i]*emb_t[0]+2*(t2[i]*emb[1]+C2[i]*emb_t[1])
               for i in TRACE),iv.mpf(0))
    a0t = sum((t0[i]*emb[0]+C0[i]*emb_t[0]+t1[i]*emb[1]+C1[i]*emb_t[1]
               +t2[i]*emb[2]+C2[i]*emb_t[2] for i in TRACE),iv.mpf(0))
    principal = 2*Lam/value(q[0])
    r_e = [value(ordinary[i])/M for i in ELIM]
    r_e_t = [vn_t[i]/M-r_e[j]*measure_log_rate for j,i in enumerate(ELIM)]
    return {
        "a2_t":a2t,"a1_t":a1t,"a0_t":a0t,"principal":principal,
        "r_e_norm":norm(r_e),"r_e_t_norm":norm(r_e_t),"sigma_t":sigma_t,
        "inverse_defect":defect,"inverse_cap":inverse,
    }


def batch(indices):
    mp.mp.dps,iv.dps = 100,60
    env = prepare()
    other,_ = build(env)
    mp.mp.dps,iv.dps = 100,60
    grid = load(CELLS)["cells"]
    third_hi = endpoint(decode(load(CLOCK)["whole_circle_third_shift_bound"]),1)
    third = iv.mpf([-third_hi,third_hi])
    return [(i,{k:v._mpi_ for k,v in evaluate_cell(env,other,decode(grid[i]["z"]),third).items()})
            for i in indices]


def exact():
    t = s.Symbol("t",real=True)
    N,V,m,P,F,X,Y,H = [s.Function(n)(t) for n in ("N","V","m","P","F","X","Y","H")]
    material = N*(X*m*m/2+Y*m+H)
    p = s.diff(material,m)
    identity = s.diff(material-p*m-F,t).expand()
    legendre = s.expand(s.diff(material,t)-p*s.diff(m,t)-s.diff(p,t)*m-s.diff(F,t))
    raw = X/(N*V)-Y*H
    expected = (s.diff(X,t)-(s.diff(N,t)/N+s.diff(V,t)/V)*X)/(N*V)-s.diff(Y,t)*H-Y*s.diff(H,t)
    return {
        "canonical_legendre_rate_cancels_material_acceleration":s.expand(identity-legendre)==0
            and s.expand(identity+s.diff(p,t)*m+s.diff(F,t)).coeff(s.diff(m,t))==0,
        "normalized_variation_includes_measure_and_gradient_drift":s.simplify(s.diff(raw,t)-expected)==0,
    }


def calculate():
    mp.mp.dps,iv.dps = 100,60
    parts = [list(range(i,16,4)) for i in range(4)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        data = sorted(item for chunk in pool.map(batch,parts) for item in chunk)
    assert [i for i,_ in data]==list(range(16))
    rows = [{k:decode(v) for k,v in cell.items()} for _,cell in data]
    bounds = {name:maximum([x[name] for x in rows]) for name in rows[0]}
    checks = exact()
    checks["geometric_principal_rate_overlaps_on_each_full_root_cell"] = all(
        max(endpoint(x["a2_t"],0),endpoint(x["principal"],0)) <=
        min(endpoint(x["a2_t"],1),endpoint(x["principal"],1)) for x in rows
    )
    checks["whole_ordinary_material_legendre_inverse_certified"] = all(
        endpoint(x["inverse_defect"],1)<1 for x in rows
    )
    rad = iv.mpf(1)/13000
    Lam = iv.mpf(".868")
    La_z = iv.mpf(2)/31000
    # The exact principal derivative is 2*Lambda/a^2.
    principal_deriv = 2*iv.exp(2*rad)*(La_z+2*Lam*rad)
    raw = load(MOMENTUM)
    old = raw["cell_enclosures"]
    Rcap = maximum([decode(c["R"]) for c in old])
    # p indices x,y,L refer to p_xz, p_yz and P_tr/2.
    T_bounds = []
    for component,power in enumerate((2,2,1)):
        weight = iv.exp(power*rad)
        pt = maximum([decode(c["p"][component]) for c in old])
        if component==2:
            pt += weight*Rcap
        T_bounds.append((1+weight**2)*pt)
    T = norm(T_bounds)
    T_t = norm([decode(raw["bounds_binary"][f"Tdot_{name}_L2_to_L2"])
                for name in ("x","y","longitudinal")])
    local = bounds["principal"]+principal_deriv+bounds["a1_t"]+bounds["a0_t"]
    nonlocal_cap = bounds["r_e_t_norm"]*T+bounds["r_e_norm"]*T_t
    total = local+nonlocal_cap
    checks["normalized_operator_rate_finite_positive"] = 0<endpoint(total,0)<endpoint(total,1)<mp.inf
    checks["moving_nonlocal_momentum_rate_retained"] = endpoint(nonlocal_cap,0)>0
    checks["principal_rate_excludes_frozen_metric_value"] = all(endpoint(x["principal"],0)>1 for x in rows)
    cap = lambda v:str(mp.ceil(endpoint(iv.mpf(v)*10**10,1))/10**10)
    return checks, {
        "initial_root_cells":[{k:report(v) for k,v in x.items()} for x in rows],
        "outward_upper":{**{k:cap(v) for k,v in bounds.items()},
                         "principal_spatial_derivative":cap(principal_deriv),
                         "projected_trace_momentum_norm":cap(T),
                         "projected_trace_momentum_rate_norm":cap(T_t),
                         "normalized_local_H1_Hminus1":cap(local),
                         "normalized_nonlocal_L2_L2":cap(nonlocal_cap),
                         "normalized_compensated_trace_operator_rate_H1_Hminus1":cap(total)},
        "coordinate":"original fixed periodic coordinate",
        "clock_and_free_source_rates":"OPEN",
        "full_trace_rate_solve":"OPEN",
        "full_cross_pairing":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(MOMENTUM,CELLS,CLOCK,OTHER,DRIFT,
      "Analysis/MasterTests/rtau_compensated_trace_rate_v1.py",
      "Theory/Gates/RES-001/RES001_RTAU_COMPENSATED_TRACE_RATE_V1_FAILURE_2026-11-27.md"))
