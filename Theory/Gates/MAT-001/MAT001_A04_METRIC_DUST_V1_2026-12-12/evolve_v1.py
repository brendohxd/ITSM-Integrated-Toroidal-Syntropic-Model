"""Short evolving dust check using the exported M4 source-dressed matrices."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
import sympy as s

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[3]
SOURCE = "Analysis/MAT/MAT-001/PKM1_METRIC_HOST/outputs/m4_actual_source_kernel_v3_20261105/receipt.json"


def calculate():
    pins = json.loads((BASE / "evolution_inputs.json").read_bytes())
    for path,digest in pins.items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest() == digest, path
    block = json.loads((ROOT/SOURCE).read_bytes())["nonzero_mode"]
    a,r,v,H,k = s.symbols("a rho rho_dot H k", real=True)
    M,CJ,mu,q,V,Vr,Vrr,E,j,tau = s.symbols("M CJ mu q V V_rho V_rhorho delta_e j tau", real=True)
    sy = {z.name:z for z in (r,v,H,M,CJ,mu,q,V,Vr,Vrr,E,j,tau)}
    r0 = s.S.One
    potential = r*r/2 + r**4/16 + r**6/480
    charge = s.sqrt(s.diff(potential,r).subs(r,r0))
    chem = charge/(a**3*r*r)
    bg = s.Matrix([a*H,v,-3*H*v+r*chem**2-s.diff(potential,r),-(v*v+r*r*chem**2)/2])
    sub = {M:1,CJ:2,q:k/a,mu:chem,V:potential,Vr:s.diff(potential,r),Vrr:s.diff(potential,r,2),
           E:a**(-3),j:0,tau:0}

    def matrix(key):
        return s.Matrix([[s.sympify(z,locals=sy) for z in row] for row in block[key]]).subs(sub)

    def dot(matrix):
        return matrix.applyfunc(lambda f:sum(s.diff(f,z)*dz for z,dz in zip((a,r,v,H),bg,strict=True)))

    K,D,F,C,Bv,Bx,sv,sx = [matrix(key) for key in (
        "K","D","F","C","B_velocity","B_field","source_velocity","source_field")]
    source = s.Matrix([-a**(-3),0])
    damp = dot(K)+3*H*K+D-D.T
    stiffness = dot(D)+3*H*D-F
    forcing = sx-dot(sv)-3*H*sv
    X = s.Matrix(s.symbols("x0:2"))
    W = s.Matrix(s.symbols("w0:2"))
    Z = s.Matrix(s.symbols("z0:2"))
    aux = -C.inv()*(Bv*W+Bx*X+source)
    beta = aux[1]*a*a/(k*k)
    psi = -X[0]-H*beta
    phi = aux[0]+dot(s.Matrix([beta]))[0]+sum(s.diff(beta,x)*w for x,w in zip(X,W,strict=True))+sum(s.diff(beta,w)*z for w,z in zip(W,Z,strict=True))
    field_rates = s.lambdify((a,r,v,H,k),(K,D,F,sv,sx,damp,stiffness,forcing),"numpy",cse=True)
    metric = s.lambdify((a,r,v,H,k,*X,*W,*Z),(phi,psi),"numpy",cse=True)
    background = s.lambdify((a,r,v,H),bg,"numpy",cse=True)
    initial_background = np.array([1.,1.,0.,float(s.sqrt((charge**2/2+potential.subs(r,1))/3))])
    times = np.linspace(0,.05,21)
    background_solution = solve_ivp(lambda _,y:background(*y).ravel(),(0,.05),initial_background,
                                    rtol=1e-12,atol=1e-14,dense_output=True,method="DOP853")
    assert background_solution.success

    def evolve(mode, canonical):
        def rate(t,y):
            state = background_solution.sol(t)
            k0,d,f,g,h,p,m,b = field_rates(*state,mode)
            x,z = y[:2],y[2:]
            if canonical:
                velocity = np.linalg.solve(k0,z/state[0]**3 - d@x - g.ravel())
                return np.r_[velocity,state[0]**3*(d.T@velocity+f@x+h.ravel())]
            return np.r_[z,np.linalg.solve(k0,b.ravel()-p@z-m@x)]

        # Zero X and Xdot. The canonical momentum already contains the source shift.
        initial = np.zeros(4)
        if canonical:
            initial[2:] = field_rates(*initial_background,mode)[3].ravel()
        solution = solve_ivp(rate,(0,.05),initial,t_eval=times,rtol=1e-11,atol=1e-13,
                             method="DOP853" if canonical else "RK45")
        assert solution.success
        potentials = []
        for t,y in zip(times,solution.y.T,strict=True):
            state = background_solution.sol(t)
            k0,d,_,g,_,p,m,b = field_rates(*state,mode)
            x,z = y[:2],y[2:]
            w = np.linalg.solve(k0,z/state[0]**3-d@x-g.ravel()) if canonical else z
            acc = np.linalg.solve(k0,b.ravel()-p@w-m@x)
            potentials.append(metric(*state,mode,*x,*w,*acc))
        return np.asarray(potentials)

    records = []
    exact_rate = -float(charge)**2/(2*initial_background[-1])
    for mode in (1,4):
        canon = evolve(mode,True)
        euler = evolve(mode,False)
        direct = -1/(2*mode**2*background_solution.sol(times)[0])
        frac = canon[:,1]/direct-1
        observed = (-3*frac[0]+4*frac[1]-frac[2])/(2*times[1])
        checks = {
            "initial_metric_is_direct": bool(np.max(np.abs(canon[0]-direct[0]))<1e-12),
            "two_evolution_forms_agree": bool(np.max(np.abs(canon-euler))<1e-9),
            "traceless_metric_equation": bool(np.max(np.abs(canon[:,0]-canon[:,1]))<1e-9),
            "recovers_exact_initial_excess_rate": bool(abs(observed-exact_rate)<1e-4),
        }
        records.append({"comoving_mode":mode,"checks":checks,
                        "max_canonical_euler_difference":float(np.max(np.abs(canon-euler))),
                        "max_gravitational_slip":float(np.max(np.abs(canon[:,0]-canon[:,1]))),
                        "initial_fractional_rate_exact":exact_rate,"initial_fractional_rate_sampled":float(observed),
                        "endpoint_fractional_metric_excess":float(frac[-1])})
    return {"interval":[0,.05],"records":records,"external_dust":True,"source_is_linear_response_per_unit_amplitude":True,
            "physical_static_pole":"UNESTABLISHED_DOMAIN","physics_pass":False,"gate_effect":"NONE","review_status":"DEFERRED"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--out",type=Path)
    action.add_argument("--verify",type=Path)
    args = parser.parse_args()
    result = calculate()
    payload = (json.dumps(result,sort_keys=True,indent=2)+"\n").encode()
    if args.out:
        with args.out.open("xb") as handle:
            handle.write(payload)
    else:
        assert args.verify.read_bytes()==payload
    print(payload.decode(),end="")
    return any(not all(row["checks"].values()) for row in result["records"])


if __name__=="__main__":
    raise SystemExit(main())
