"""A04.4 matched Plummer interior/exterior quadrupole benchmark."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
read_r=np.geomspace(.2,8,501)
inner_scalar=(np.sqrt(57)-3)/4
outer_scalar=-np.sqrt(3)


def calculate():
    pins=json.loads((HERE/"inputs.json").read_bytes())
    for name,digest in pins.items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name

    def density(r):
        # A finite quadrupole supported inside r=2, atop the unit Plummer mass.
        return r*r*np.maximum(0,1-r*r/4)**3

    def solve(kind,c,lo,hi,tolerance):
        def coeff(r):
            if kind=="newton":
                return np.ones_like(r),np.ones_like(r)
            newton=r/(1+r*r)**1.5
            g=(newton+np.sqrt(newton*newton+4*newton))/2
            t=g/(1+g)
            a=t+g/(1+g)**2
            if kind=="scalar":
                return c*t/(1-c*t),c*a/(1-c*a)
            return t,a

        # Log radius, state=(potential coefficient, radial flux).
        def rhs(log_r,y):
            r=np.exp(log_r)
            t,a=coeff(r)
            return np.stack((y[1]/(r*a),6*r*t*y[0]+r**3*density(r)))

        p,q=(2.,-3.) if kind=="newton" else (inner_scalar,outer_scalar)
        a_lo=coeff(np.array([lo]))[1][0]
        a_hi=coeff(np.array([hi]))[1][0]
        def bc(yl,yr):
            return np.array([yl[1]-p*lo*a_lo*yl[0],yr[1]-q*hi*a_hi*yr[0]])

        grid=np.sort(np.r_[np.linspace(np.log(lo),np.log(hi),241),np.log(2.)])
        solution=solve_bvp(rhs,bc,grid,np.zeros((2,len(grid))),tol=tolerance,max_nodes=16000)
        assert solution.success,solution.message
        field=solution.sol(np.log(read_r))
        derivative=rhs(np.log(read_r),field)[0]/read_r
        # Newtonian test-particle acceleration per quadrupole amplitude.
        observable=np.stack((-derivative,-field[0]/read_r))
        return observable, float(np.max(solution.rms_residuals))

    def run(lo,hi,tolerance):
        p,rp=solve("parent",0,lo,hi,tolerance)
        n,rn=solve("newton",0,lo,hi,tolerance)
        curves={"parent":p}
        residuals=[rp,rn]
        for lam in (.5,2.,8.):
            c=lam/(1+lam)
            scalar,residual=solve("scalar",c,lo,hi,tolerance)
            curves[str(lam)]=c*(n+scalar)
            residuals.append(residual)
        return curves,max(residuals)

    coarse,_=run(.001,100.,2e-9)
    fine,residual=run(.0001,1000.,2e-10)
    tighter,_=run(.0001,1000.,4e-11)
    errors={k:{"boundary":float(np.max(abs(fine[k]-coarse[k]))),
               "solver":float(np.max(abs(fine[k]-tighter[k])))} for k in fine}
    comparisons=[]
    for lhs,rhs in (("parent","0.5"),("0.5","2.0"),("2.0","8.0")):
        diff=abs(tighter[lhs]-tighter[rhs])
        limits=[float(np.max(d)) for d in diff]
        numerical=sum(sum(errors[k].values()) for k in (lhs,rhs))
        assert min(limits)>10*numerical,(lhs,rhs,limits,numerical)
        comparisons.append({"pair":[lhs,rhs],"radial":limits[0],"angular":limits[1],
                            "error_proxy_sum":numerical})
    return {"model_a0_input":1,"comparisons":comparisons,"errors":errors,
            "max_fine_bvp_residual":residual,"inner_scalar_exponent":inner_scalar,
            "outer_scalar_exponent":outer_scalar,"readout_radius":[.2,8],
            "scope":"static isolated local comparator; test-particle acceleration",
            "physics_pass":False,"gate_effect":"NONE","review_status":"DEFERRED"}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    group=p.add_mutually_exclusive_group(required=True)
    group.add_argument("--out",type=Path)
    group.add_argument("--verify",type=Path)
    args=p.parse_args()
    receipt=(json.dumps(calculate(),indent=2,sort_keys=True)+"\n").encode()
    if args.out:
        with args.out.open("xb") as f:
            f.write(receipt)
    else:
        assert args.verify.read_bytes()==receipt
    print(receipt.decode(),end="")


if __name__=="__main__":
    main()
