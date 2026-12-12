"""Sourced FLRW stress balance and the registered R4C1 B1 pressure readout."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
import sympy as s

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
BASE=ROOT/"Analysis/MasterTests/outputs"
STEM="test_01_r4c1_interacting_background"


def symbolic_checks():
    coords=s.symbols("t x1 x2 x3")
    t=coords[0]
    a=s.Function("a")(t)
    H=s.diff(a,t)/a
    metric=s.diag(-1,a*a,a*a,a*a)
    inverse=metric.inv()
    rho=s.Function("rho")(*coords)
    j=s.Matrix([s.Function(f"j{i}")(*coords) for i in range(3)])
    S=s.Matrix(3,3,lambda i,k:s.Function(f"S{min(i,k)}{max(i,k)}")(*coords))
    tensor=s.Matrix([[rho]]).row_join(j.T/a).col_join((j/a).row_join(S/a**2))

    def gamma(u,v,w):
        return sum(inverse[u,k]*(s.diff(metric[k,w],coords[v])+s.diff(metric[k,v],coords[w])
                   -s.diff(metric[v,w],coords[k]))/2 for k in range(4))

    def div(nu):
        return sum(s.diff(tensor[m,nu],coords[m])+sum(gamma(m,m,k)*tensor[k,nu]
                   +gamma(nu,m,k)*tensor[m,k] for k in range(4)) for m in range(4))

    energy=s.diff(rho,t)+3*H*rho+H*s.trace(S)+sum(s.diff(j[k],coords[k+1]) for k in range(3))/a
    momentum=[s.diff(j[i],t)+4*H*j[i]+sum(s.diff(S[k,i],coords[k+1]) for k in range(3))/a
              for i in range(3)]
    # Independent moving-cube fixture. Homogeneous stress and zero j imply
    # a vanishing momentum moment but a nonzero weighted face stress.
    L=s.Function("L")(t)
    rh=s.Function("rh")(t)
    p=s.Function("p")(t)
    volume=L**3
    moment=rh*L**5/12
    trace_moment=3*p*L**5/12
    source=(s.diff(rh,t)+3*H*(rh+p))*L**5/12
    relative_speed=H-s.diff(L,t)/L
    energy_face=5*relative_speed*moment
    weighted_pressure_faces=volume*p
    J=trace_moment-moment
    source_mp,source_syn=s.symbols("Qmp Qsyn")
    checks={
        "covariant_energy_row":s.simplify(div(0)-energy)==0,
        "covariant_momentum_rows":all(s.simplify(a*div(i+1)-momentum[i])==0 for i in range(3)),
        "moving_cube_energy_moment":s.simplify(s.diff(moment,t)-2*H*moment+H*trace_moment-source+energy_face)==0,
        "localized_paper_moment_combination":s.simplify((s.diff(moment,t)-2*H*moment+H*trace_moment)-(s.diff(moment,t)-H*moment+H*J))==0,
        "comoving_energy_face_zero":s.simplify(energy_face.subs(s.diff(L,t),H*L))==0,
        "fixed_physical_face_retained":s.simplify(energy_face.subs(s.diff(L,t),0)-5*H*moment)==0,
        "periodic_weighted_face_contains_pressure":s.simplify(weighted_pressure_faces-volume*p)==0 and weighted_pressure_faces!=0,
        "sector_sources_cancel":source_mp+(-source_mp+source_syn)-source_syn==0,
    }
    return {k:bool(v) for k,v in checks.items()}


def evaluate():
    pins=json.loads((HERE/"inputs.json").read_bytes())
    for path,digest in pins.items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest,path
    checks=symbolic_checks()
    config=json.loads((BASE/(STEM+"_summary.json")).read_bytes())
    p=config["parameters"]
    x=np.genfromtxt(BASE/(STEM+"_trajectory.csv"),delimiter=",",names=True)
    t,a,H=x["t"],x["a"],x["H"]
    u,ud,v,vd,r,rd,psid,rm=(x[k] for k in ("u","ud","v","vd","r","rd","psid","rho_m"))
    r2=u*u+v*v
    vp=p["m2"]*r2/2+p["l4"]*r2*r2/8+p["l6"]*r2**3/(24*p["cutoff"]**2)
    vr=p["mr2"]*r*r/2+p["lr"]*r**4/4
    portal=p["gr"]*r2*r*r/4
    k=ud*ud+vd*vd+rd*rd+p["K"]*psid*psid
    potential=vp+vr+portal+p["vacuum"]
    mc=config["M_cos_squared"]
    hdot=-(k+rm)/(2*mc)
    rho_u=x["rhoU"]
    pressure_u=p["MU2"]*(p["c1"]+3*p["c2"]+p["c3"])*(hdot+1.5*H*H)
    pp=k/2-rd*rd/2-vp-portal+pressure_u
    pr=rd*rd/2-vr
    pressure=pp+pr-p["vacuum"]
    source_m=p["beta"]*rm*psid
    source_syn=p["gr"]*r2*r*rd/2
    np.testing.assert_allclose(source_m,x["Qmp"],atol=1e-14)
    np.testing.assert_allclose(source_syn,x["Qsyn"],atol=1e-14)
    volume=a**3

    def balance(rho,pressure,source):
        extensive=volume*rho
        delta=extensive[-1]-extensive[0]
        integral=simpson(volume*(source-3*H*pressure),x=t)
        return float(delta-integral)

    work={"matter":balance(rm,0,source_m),"plenum_with_frame":balance(x["rhoP"],pp,-source_m+source_syn),
          "reservoir":balance(x["rhoR"],pr,-source_syn),
          "total":balance(x["rhoP"]+x["rhoR"]+rm+p["vacuum"],pressure,0)}
    accel=H*H+hdot
    active=2*k-2*potential+rm
    np.testing.assert_allclose(accel,-active/(6*mc),rtol=0,atol=2e-11)
    # For canonical aligned scalar fields, spatial gradients vanish. The
    # reduced homogeneous source retained in the acceleration is K,U,dust.
    checks["registered_friedmann_constraint"]=bool(np.max(abs(x["constraint"]))<2e-10)
    checks["sampled_integrated_sector_work"]=max(map(abs,work.values()))<2e-5
    checks["original_exchange_signs"]=bool(np.max(abs(source_m))>0 and np.max(abs(source_syn))>0)
    return {"checks":checks,"work_quadrature_residuals":work,"sample_count":len(t),
            "interval":[float(t[0]),float(t[-1])],"positive_acceleration_samples":int(np.sum(accel>0)),
            "negative_pressure_samples":int(np.sum(pressure<0)),
            "pressure_range":[float(np.min(pressure)),float(np.max(pressure))],
            "acceleration_range":[float(np.min(accel)),float(np.max(accel))],
            "max_acceleration_time":float(t[np.argmax(accel)]),
            "scope":"registered B1 sampled background; no spatial winding",
            "physics_pass":False,"gate_effect":"NONE","review_status":"DEFERRED"}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    choice=parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--out",type=Path)
    choice.add_argument("--verify",type=Path)
    args=parser.parse_args()
    result=evaluate()
    payload=(json.dumps(result,indent=2,sort_keys=True)+"\n").encode()
    if args.out:
        with args.out.open("xb") as f:
            f.write(payload)
    else:
        assert args.verify.read_bytes()==payload
    print(payload.decode(),end="")
    return not all(result["checks"].values())


if __name__=="__main__":
    raise SystemExit(main())
