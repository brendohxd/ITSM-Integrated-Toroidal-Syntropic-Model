import argparse
import json
import hashlib
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm

parser=argparse.ArgumentParser()
parser.add_argument("--out",type=Path,required=True)
args=parser.parse_args()
root = Path(__file__).resolve().parents[4]
base = root / "Analysis/UVIR/UVIR-003"
sys.path.insert(0, str(base))
import uvir003_source_observable_retarded_response as original
from uvir003_propagator_adiabaticity_transfer import canonical_generator
import uvir003_mode_resolved_transfer_robustness as archive_builder

pins=json.loads(Path(__file__).with_name("inputs.json").read_bytes())
for name,digest in pins.items():
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
localization=root/"Theory/Gates/UVIR-003/H4_FIRST_CELL_2026-12-12/localization.json"
out = base / "outputs"
frw, rows = original.load_inputs(out / "uvir003_frw_background_summary.json",
                                 out / "uvir003_frw_background_trajectory.csv")
reference = json.loads((out / "h4_exit_state_v1_20261206/receipt.json").read_bytes())["cases"][0]
assert reference["case"] == "baseline"
start = reference["exit_index"]
times=np.array([row["t"] for row in rows[start:]])
left,right=times[0],times[-1]
assert (left,right)==(6.19,8.0)
branch = frw["representative_branch"]
p = branch["parameters"]
initial = branch["initial_conditions"]
charge = initial["conserved_charge"]
mass_sq = branch["derived_parameters"]["M_cos_squared"]
initial_state = [initial[key] for key in ("a", "rho", "rho_dot", "H")]
params = original.background_parameters(frw, 1.0)
params["zeta_align"] = 1.0
def raw(state):
    h,r,v,mu,q = state
    mc,mp,d,c14 = (params[key] for key in ("M_cos_sq","M_P_sq","D_123","C_14"))
    m,lam,eta,l = (params[key] for key in ("m_squared","lambda4","lambda6","Lambda"))
    U=m*r*r/2+lam*r**4/8+eta*r**6/(24*l*l)
    Up=m*r+lam*r**3/2+eta*r**5/(4*l*l)
    Upp=m+3*lam*r*r/2+5*eta*r**4/(4*l*l)
    L=np.array([[c14*q*q-2*U,2*mc*h],[2*mc*h,-d]])
    B=np.array([[6*mc*h,-v,-r*r*mu],[-2*mc,0,0]])
    D=np.array([[2*mp*q*q,-(Up+r*mu*mu),0],[0,-v,-r*r*mu]])
    K=np.diag([-6*mc,1,r*r])-B.T@np.linalg.solve(L,B)
    P=np.array([[-18*mc*h,0,0],[3*v,0,0],[3*r*r*mu,2*r*mu,0]])-B.T@np.linalg.solve(L,D)
    C=np.array([[2*(mp*q*q-9*U),3*(r*mu*mu-Up),0],
                [3*(r*mu*mu-Up),mu*mu-Upp-q*q,0],
                [0,0,-r*r*(1+params["zeta_align"]*r*r)*q*q]])-D.T@np.linalg.solve(L,D)
    return K,P,C,L

def transformed(_params,state):
    h,r,v,mu,q=state
    mc=params["M_cos_sq"]
    Up=params["m_squared"]*r+params["lambda4"]*r**3/2+params["lambda6"]*r**5/(4*params["Lambda"]**2)
    hd=-(v*v+r*r*mu*mu)/(2*mc)
    vd=-3*h*v+r*mu*mu-Up
    mud=-(3*h+2*v/r)*mu
    T=np.array([[h/q,0,0],[v/q,1,0],[mu/q,0,1/r]])
    Td=np.array([[(hd+h*h)/q,0,0],[(vd+h*v)/q,0,0],[(mud+h*mu)/q,0,-v/r**2]])
    K,P,C,_=raw(state)
    return T.T@K@T, T.T@(K@Td+P@T), Td.T@K@Td+Td.T@P@T+T.T@P.T@Td+T.T@C@T

def physical_matrices(_symbolic,p,state):
    return transformed(p,state)

symbolic = {}
original.evaluate_physical_matrices = physical_matrices
archive_builder.evaluate_physical_matrices = physical_matrices

series = original.build_generator_series(symbolic, params, rows, 0.01)
momentum = series["comoving_momentum"]
zero = np.zeros((3, 3))

def rhs(t, state):
    a, rho, velocity, hubble = state
    mu = charge / (a**3 * rho**2)
    slope = p["m_squared"] * rho + p["lambda4"] * rho**3 / 2
    slope += p["lambda6"] * rho**5 / (4 * p["Lambda"]**2)
    return np.array([a * hubble, velocity, -3 * hubble * velocity + rho * mu**2 - slope,
                     -(velocity**2 + rho**2 * mu**2) / (2 * mass_sq)])

def coefficients(state):
    a, rho, velocity, hubble = state
    mu = charge / (a**3 * rho**2)
    k, mixed, coord = original.evaluate_physical_matrices(
        symbolic, params, np.array([hubble, rho, velocity, mu, momentum / a]))
    return k, mixed, coord

def norm(matrix):
    return float(np.linalg.norm(matrix, ord=2))

def state5(state):
    a, rho, velocity, h = state
    return np.array([h, rho, velocity, charge/(a**3*rho**2), momentum/a])

def adm(state):
    return raw(state5(state))

def unnormalized_to_canonical(state, k, mixed):
    volume = state[0]**3
    return np.block([[np.eye(3), zero], [volume*mixed, volume*k]])

def coordinate_map(state):
    a, rho, v, h = state
    _, _, _, mu, q = state5(state)
    hd = -(v*v+rho*rho*mu*mu)/(2*mass_sq)
    vd = rhs(0,state)[2]
    mud = -(3*h+2*v/rho)*mu
    transform = np.array([[h/q,0,0],[v/q,1,0],[mu/q,0,1/rho]])
    drift = np.array([[(hd+h*h)/q,0,0],[(vd+h*v)/q,0,0],
                      [(mud+h*mu)/q,0,-v/rho**2]])
    return np.block([[transform,zero],[drift,transform]])

def constraint_metrics(state, y, constraint):
    _, rho, v, h = state
    _, _, _, mu, q = state5(state)
    slope = p["m_squared"]*rho + p["lambda4"]*rho**3/2 + p["lambda6"]*rho**5/(4*p["Lambda"]**2)
    r, amplitude, phase, rd, amplitude_d, phase_d = y
    source = np.stack([
        6*mass_sq*h*rd + 2*params["M_P_sq"]*q*q*r
        - (slope+rho*mu*mu)*amplitude - v*amplitude_d - rho*rho*mu*phase_d,
        -2*mass_sq*rd - v*amplitude - rho*rho*mu*phase,
    ])
    auxiliary = np.linalg.solve(constraint,-source)
    residual = norm(constraint@auxiliary+source)/max(norm(source),1e-30)
    return residual, float(np.linalg.svd(constraint,compute_uv=False)[-1]), norm(auxiliary)

def integrate(native, rtol, atol, max_step):
    bg=solve_ivp(rhs,(0,right),initial_state,method="DOP853",rtol=rtol,atol=atol,dense_output=True)
    assert bg.success
    s0=bg.sol(left)
    k0,p0,_=coefficients(s0)
    n0,_=original.observable_normalization(k0,s0[-1])
    make_canonical=unnormalized_to_canonical(s0,*adm(s0)[:2])@coordinate_map(s0) if native else unnormalized_to_canonical(s0,k0,p0)
    initial_canonical = np.linalg.solve(n0.T,make_canonical.T).T
    trajectory=[initial_canonical]
    mapping=initial_canonical
    subdivisions=int(round(0.16/max_step))
    for lo,hi in zip(times[:-1],times[1:],strict=True):
        s=bg.sol(lo)
        k,p,_=coefficients(s)
        n,_=original.observable_normalization(k,s[-1])
        basis=unnormalized_to_canonical(s,*adm(s)[:2])@coordinate_map(s) if native else unnormalized_to_canonical(s,k,p)
        basis=np.linalg.solve(n.T,basis.T).T
        local=np.linalg.solve(basis,mapping)
        dt=(hi-lo)/subdivisions
        for j in range(subdivisions):
            nodes = []
            for offset in (0.5-np.sqrt(3)/6, 0.5+np.sqrt(3)/6):
                state = bg.sol(lo+(j+offset)*dt)
                matrices = adm(state)[:3] if native else coefficients(state)
                generator = canonical_generator(*matrices,state[0])
                nodes.append(np.linalg.solve(basis,generator@basis))
            early, late = nodes
            omega = dt*(early+late)/2 + np.sqrt(3)*dt**2*(late@early-early@late)/12
            local = expm(omega)@local
        mapping=basis@local
        trajectory.append(mapping)
    records=[]
    for t, flat in zip(times,trajectory,strict=True):
        s=bg.sol(t)
        n,min_k=original.observable_normalization(coefficients(s)[0],s[-1])
        _, readout=original.normalized_source_and_readout(coefficients(s)[0],s[-1])
        k,m,_,constraint=adm(s)
        if native:
            y=np.linalg.solve(unnormalized_to_canonical(s,k,m),flat.reshape(6,6))
            full=n@np.linalg.solve(coordinate_map(s),y)
        else:
            x=np.linalg.solve(unnormalized_to_canonical(s,*coefficients(s)[:2]),flat.reshape(6,6))
            full=n@x
            y=coordinate_map(s)@x
        residual,sigma,aux=constraint_metrics(s,y,constraint)
        records.append((full,readout@full,residual,sigma,aux,min_k))
    np.testing.assert_allclose(records[0][0],np.eye(6),atol=1e-9,rtol=0)
    assert min(r[3] for r in records)>0 and min(r[5] for r in records)>0
    assert max(r[2] for r in records)<1e-9
    return records

fine=integrate(True,1e-12,1e-14,0.0003125)
coarse=integrate(True,1e-10,1e-12,0.000625)
alternate=integrate(False,1e-12,1e-14,0.0003125)
archive_readouts=original.build_projection_series(symbolic,params,rows[start:],momentum)["readouts"]
archive_steps=original.interval_steps(series["exact_generators"][start:],times,32)
archived=[np.eye(6)]
for step in archive_steps:
    archived.append(step@archived[-1])
localized=json.loads(localization.read_bytes())
xi=np.asarray(localized["endpoint_difference_right"])
first_delta= fine[1][0]-archived[1]
# Compare later propagation of the isolated first-cell error with the full
# archived-versus-canonical discrepancy.
entrance_error=np.linalg.solve(fine[1][0],first_delta)
records=[]
for i,(t,new,old_flow,read) in enumerate(zip(times,fine,archived,archive_readouts,strict=True)):
    records.append(dict(t=float(t),canonical_readout=norm(new[1]),archive_readout=norm(read@old_flow),
                        readout_difference=norm(new[1]-read@old_flow),full_difference=norm(new[0]-old_flow),
                        isolated_first_cell_xi_readout=norm(new[1]@entrance_error@xi) if i else None,
                        coordinate_control=norm(new[1]-alternate[i][1]),
                        refined_readout_difference=norm(new[1]-coarse[i][1]),
                        constraint_relative_residual=new[2],constraint_minimum_singular=new[3],
                        maximum_auxiliary_map=new[4],minimum_kinetic=new[5]))
checks = {
    "coordinate_agreement": max(r["coordinate_control"] for r in records) < 1e-4,
    "refinement_agreement": max(r["refined_readout_difference"] for r in records) < 1e-4,
    "first_cell_reference": abs(records[1]["full_difference"]-localized["records"][-1]["full_discrepancy"]) < 5e-4,
}
with args.out.open("x",encoding="utf-8",newline="\n") as f:
    f.write(json.dumps(dict(samples=records,checks=checks,physics_pass=False,gate_effect="NONE",review_status="DEFERRED"),indent=2)+"\n")
