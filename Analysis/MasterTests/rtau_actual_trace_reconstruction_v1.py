"""Bound the first reference trial for the actual prepared R-tau operator."""

from contextlib import contextmanager
from fractions import Fraction
from pathlib import Path
import json

import mpmath as mp

from r4c1_canonical_density_factory_v1 import prepare
from rtau_actual_auxiliary_oracle_v1 import (
    cell_grid, coefficients, endpoint, mean_enclosure, rational, upper_abs,
)
from rtau_component_record_v1 import ROOT, run
from rtau_other_action_factory_v1 import build, coefficients as action_coefficients


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ACTUAL_TRACE_RECONSTRUCTION_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_actual_auxiliary_oracle_audit_v1_20261127/receipt.json"
SOLVE = "Analysis/MasterTests/outputs/rtau_projected_joint_solve_v1_20261125/receipt.json"
ACTION = "Analysis/MasterTests/rtau_other_action_factory_v1.py"
ACTION_OWNER = "Theory/Gates/RES-001/RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md"
iv = mp.iv


@contextmanager
def first_differential_only(dual):
    """Keep the spatial jets and first action differential; restore the class."""
    multiply, reverse, unary = dual.__mul__, dual.__rmul__, dual.unary

    def first_mul(self, other):
        other = self.cast(other)
        zero = self.scalar(0)
        gradient = {
            i: self.g.get(i, zero)*other.c + self.c*other.g.get(i, zero)
            for i in self.g.keys() | other.g.keys()
        }
        return type(self)(self.c*other.c, gradient)

    def first_unary(self, value, first, second):
        return type(self)(value, {i: first*v for i,v in self.g.items()})

    dual.__mul__, dual.__rmul__, dual.unary = first_mul, first_mul, first_unary
    try:
        yield
    finally:
        dual.__mul__, dual.__rmul__, dual.unary = multiply, reverse, unary


def force_coefficients(env, y, a, lapse, volume, gamma):
    """Force derivatives at fixed proper rate and spatial gradient."""
    v = [entry.c[0] for entry in y[6:9]]
    s = y[40].c[0]
    p = (y[26].c[0]-y[44].c[0]*s)/lapse
    kappa = 1/a**2
    rs = [v_i*v[2]/(gamma+1) for v_i in v]
    rs[2] += kappa
    rest = [vp*p+vs*s for vp,vs in zip(v,rs)]
    dot = lambda x,xp: a**2*sum((i*j for i,j in zip(x,xp)),iv.mpf(0))
    square = a**2*sum((u**2 for u in rest),iv.mpf(0))
    assert endpoint(square,0)>0, "Full force norm must stay on its positive branch"
    u = gamma*p+v[2]*s
    pars = env["env"]["env"]["exact"]
    kinetic = rational(int(pars["K_Q"].p),int(pars["K_Q"].q))
    nonlinear = rational(int(pars["A"].p),int(pars["A"].q))
    root = iv.sqrt(square)
    F = kinetic*u**2/2 - nonlinear*square*root
    Fp = kinetic*u*gamma - 3*nonlinear*root*dot(rest,v)
    Fs = kinetic*u*v[2] - 3*nonlinear*root*dot(rest,rs)
    Fps = kinetic*gamma*v[2] - 3*nonlinear*(
        root*dot(v,rs)+dot(rest,v)*dot(rest,rs)/root)
    # Transverse conformal metric variation, no change in h^zz or V^i.
    dg = a**2*(v[0]**2+v[1]**2)/(2*gamma)
    dr = [-vi*v[2]*s*dg/(gamma+1)**2 for vi in v]
    dY = a**2*(rest[0]**2+rest[1]**2)+2*dot(rest,dr)
    Fq_trace = kinetic*u*p*dg - rational(3,2)*nonlinear*root*dY
    return volume*Fp, -(p*Fps+Fs), p*Fps, p*Fp-F, p*Fp, Fq_trace, square


def local_coefficients(env, other, z):
    J = env["J"]
    y,_ = env["state"](J.variable(z),True,[0,0,0])
    row = action_coefficients(env,y,other(y))
    a, v, lap, b_aux, lapse, nz_integrand = coefficients(z)
    gamma = iv.sqrt(1+a**2*sum((q.c[0]**2 for q in y[6:9]),iv.mpf(0)))
    force = force_coefficients(env,y,a,lapse,v,gamma)
    tau = y[0].c
    pi = row["pi"]
    a0 = sum((row["C0"][i]*tau[0]+row["C1"][i]*tau[1]+2*row["C2"][i]*tau[2]
              for i in (0,3)),iv.mpf(0))
    a1 = sum((row["C1"][i]*tau[0]+2*row["C2"][i]*tau[1] for i in (0,3)),iv.mpf(0))
    a2 = sum((row["C2"][i]*tau[0] for i in (0,3)),iv.mpf(0))
    P = [x+y for x,y in zip(pi[0].c,pi[3].c)]
    lam_z = -iv.sin(z)/13000
    R = a*(lam_z*P[0]-P[1])/2
    rho = row["Sigma"]-force[3]-rational(5,22)*lap**2
    return {
        "leading_direct":a2, "leading":-1/a**2, "slope":a1, "mass":a0,
        "p_x":pi[2].c[0], "p_y":pi[4].c[0], "P":P[0], "R":R,
        "rate":tuple(row["D0"][i] for i in (2,4,5)),
        "potential":rho+force[4]+force[5], "rho":rho, "M":lapse*v,
        "a":a, "v":v, "lap":lap, "b_aux":b_aux, "pi_psi":force[0],
        "alpha":force[1], "pFps":force[2], "Y":force[6],
        "nz_integrand":nz_integrand,
    }


def primitive(values, total_mean):
    step = 2*iv.pi/len(values)
    partial_step = iv.mpf([0,endpoint(step,1)])
    accumulated = iv.mpf(0)
    enclosure = []
    for value in values:
        projected = value-total_mean
        enclosure.append(accumulated+partial_step*projected)
        accumulated += step*projected
    return enclosure


def radius(error):
    high = endpoint(error,1)
    return iv.mpf([-high,high])


def report(interval):
    return {"display":str(interval), "endpoints":[list(x) for x in interval._mpi_]}


def calculate():
    mp.mp.dps = 100
    iv.dps = 60
    env = prepare()
    other,_ = build(env)
    checks = {}
    interval_rows = []
    count = 64
    angles = list(cell_grid(count))
    with first_differential_only(env["D"]):
        for numerator in (2,5,8,13):
            angle = rational(numerator,7)
            local = local_coefficients(env,other,angle)
            y,_ = env["state"](env["J"].variable(angle),True,[0,0,0])
            unsplit = env["gradient"](env["evaluate"](y),26).c[0]
            force_difference = local["pi_psi"]-unsplit
            checks[f"force_momentum_matches_unsplit_action_{numerator}"] = (
                endpoint(force_difference,0)<=0<=endpoint(force_difference,1)
                and endpoint(upper_abs(force_difference),1)<mp.mpf("1e-3"))
            leading = local["leading_direct"]-local["leading"]
            checks[f"principal_matches_geometry_{numerator}"] = (
                endpoint(leading,0)<=0<=endpoint(leading,1)
                and endpoint(upper_abs(leading),1)<mp.mpf("1e-44"))
        interval_rows = [local_coefficients(env,other,z) for z in angles]

    source = [iv.cos(3*z) for z in angles]
    trial = [rational(16,161)*w for w in source]
    slope = [-rational(48,161)*iv.sin(3*z) for z in angles]
    source_aux = [r["v"]*r["lap"]*f for r,f in zip(interval_rows,trial)]
    aux_mean = mean_enclosure(source_aux)
    clock_p = primitive(source_aux,aux_mean)
    ra = [p-r["b_aux"]*f for r,p,f in zip(interval_rows,clock_p,trial)]
    a_inv = [1/r["a"] for r in interval_rows]
    c_flux = -mean_enclosure([a*p for a,p in zip(a_inv,ra)])/mean_enclosure(a_inv)
    chi_z = [a*(p+c_flux) for a,p in zip(a_inv,ra)]
    clock_origin = primitive(chi_z,iv.mpf(0))
    clock_mean = mean_enclosure(clock_origin)
    chi = [p-clock_mean for p in clock_origin]

    mom_source = [(r["R"]*f + r["pi_psi"]*c/(2*r["a"]))
                  for r,f,c in zip(interval_rows,trial,chi_z)]
    lon_mean = mean_enclosure(mom_source)
    W = primitive(mom_source,lon_mean)
    raw_pz = [r["P"]*f/2+p/r["a"] for r,f,p in zip(interval_rows,trial,W)]
    cpz = -mean_enclosure(raw_pz)/mean_enclosure(a_inv)
    pz = [p+cpz*a for p,a in zip(raw_pz,a_inv)]
    weights = [a**2 for a in a_inv]
    mom = []
    for key in ("p_x","p_y"):
        linear = [-r[key]*f for r,f in zip(interval_rows,trial)]
        constant = -mean_enclosure(linear)/mean_enclosure(weights)
        mom.append([p+b*constant for p,b in zip(linear,weights)])
    mom.append(pz)
    defects = []
    current = []
    for r,w,f,df,cp,c,px,py,pz_i in zip(interval_rows,source,trial,slope,chi_z,chi,*mom):
        # Algebraically combine -9 a2 f-w = (-9 a2 -161/16) f
        # to avoid subtracting independently enclosed copies of cos(3z).
        local = (-9*r["leading"]-rational(161,16)+r["mass"])*f+r["slope"]*df
        defects.append(local-r["alpha"]*cp+
                       sum((u*p for u,p in zip(r["rate"],(px,py,pz_i))),iv.mpf(0)))
        current.append(r["M"]*(w-r["pFps"]*cp+r["potential"]*f-rational(2,5)*r["rho"]*c))

    bounds = json.loads((ROOT/SOLVE).read_text())["details"]["rational_constants"]
    gain = Fraction(bounds["joint_green"])
    r = rational(1,13000)
    transform = iv.exp(4*r)*(1+r)
    defect_l2 = iv.sqrt(mean_enclosure([upper_abs(d)**2 for d in defects]))
    field_error = transform*rational(gain.numerator,gain.denominator)*defect_l2
    trial_norm = rational(16,161)*iv.sqrt(5)
    def sup(values):
        return iv.mpf(max(endpoint(upper_abs(a),1) for a in values))

    clock_error = (sup([a["b_aux"] for a in interval_rows])+
                   sup([a["v"]*a["lap"] for a in interval_rows]))*iv.exp(r)*field_error
    aux = aux_mean+radius(sup([a["v"]*a["lap"] for a in interval_rows])*field_error)
    lon = lon_mean+radius(sup([a["R"] for a in interval_rows])*field_error+
                         sup([a["pi_psi"]/(2*a["a"]) for a in interval_rows])*clock_error)
    nz = mean_enclosure([a["nz_integrand"] for a in interval_rows])
    I_error = (sup([a["M"]*a["potential"] for a in interval_rows])*field_error+
               (sup([a["M"]*a["pFps"] for a in interval_rows])+
                sup([rational(2,5)*a["M"]*a["rho"] for a in interval_rows]))*clock_error)
    total_I = mean_enclosure(current)+radius(I_error)-rational(5,11)*nz*aux
    checks["actual_force_norm_positive_over_all_cells"] = all(endpoint(a["Y"],0)>0 for a in interval_rows)
    checks["retained_momentum_means_enclosed"] = all(
        endpoint(mean_enclosure(p),0)<=0<=endpoint(mean_enclosure(p),1) for p in mom)
    checks["periodic_clock_gradient_mean_enclosed"] = endpoint(mean_enclosure(chi_z),0)<=0<=endpoint(mean_enclosure(chi_z),1)
    checks["finite_a_posteriori_error"] = 0 < endpoint(field_error,1) < mp.inf
    zero = iv.mpf(0)
    return checks, {
        "count":count,
        "frozen_source":"w_o=cos(3*z), xi=zeta=0, all other free data zero",
        "trace_trial":"16*cos(3*z)/161",
        "joint_operator_L2_residual_upper":str(endpoint(defect_l2,1)),
        "trace_H1_error_upper":str(endpoint(field_error,1)),
        "trace_trial_H1_norm":str(trial_norm),
        "clock_gradient_L2_error_upper":str(endpoint(clock_error,1)),
        "nonzero_trace_certified":endpoint(field_error,1)<endpoint(trial_norm,0),
        "rows_original_chart": {
            "auxiliary_mean":report(aux), "momentum_x_mean":report(zero),
            "momentum_y_mean":report(zero), "momentum_z_weighted_mean":report(lon),
            "I_mean":report(total_I), "U1_mean":report(zero),
        },
        "compatibility":"REJECTED" if any(
            endpoint(a,1)<0 or endpoint(a,0)>0 for a in (aux,lon,total_I)
        ) else "INCONCLUSIVE",
        "evolving_domain":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (ACTION, ACTION_OWNER, SOLVE))
