"""Independent Euler integrations and exact residual aggregation audit."""

import argparse
from fractions import Fraction as Q
import gzip
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
import sympy as s

from r4c1_portal_retarded_jet_v1 import BASE, ROOT, digest, event, load, snapshot
from r4c1_portal_two_time_v1 import SPEC


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
MAIN = "Analysis/MasterTests/r4c1_portal_two_time_v1.py"
FOLDER = BASE+"r4c1_portal_two_time_v1_20261128/"
PARENT = FOLDER+"receipt.json"
POLY = FOLDER+"fundamental.json.gz"
T = Q(1,20)


def at(row,scale):
    lo,hi=map(int,row)
    return np.array([float(Q(lo,scale)),float(Q(hi,scale))])


def exact_budget(proof,tiles):
    values=[list(map(Q,row)) for row in proof["taylor_tile_certificate_rows"]]
    defect=sum(sum(row[:4])*T/tiles+row[4] for row in values)
    error=Q(proof["continuous_fundamental_error"])
    growth=Q(proof["growth"])
    inverse=Q(proof["inverse_growth"])
    bound=Q(proof["approximate_inverse_norm_bound"])
    return (0<defect<=error/growth and inverse*error<1 and
            inverse/(1-inverse*error)<=bound and
            error*bound*(1+growth)<=Q(proof["uniform_transition_error"]))


def independent_samples(data):
    parent,op,checks,seed=event()
    chart=op.chart(checks,(data["mode"],0,0))
    axis=parent.old.IDX
    uidx,vidx,ridx=(chart["names"].index(k) for k in ("du","dv","dr"))
    init=np.array([float(seed[x]) for x in op.bg])
    nodes=data["tiles"]
    time=lambda i:float(T*Q(i,nodes))

    def setup_background(initial):
        sol=solve_ivp(lambda t,q:np.asarray(op.bg_fn(q),dtype=float).reshape(-1),
                      (0,float(T)),initial,dense_output=True,
                      method="DOP853",rtol=3e-14,atol=3e-15)
        assert sol.success
        return sol.sol

    def R(b):
        u,v=b[2],b[4]
        r=np.zeros((2,10))
        r[0,uidx],r[0,vidx]=np.array([u,v])/np.hypot(u,v)
        r[1,ridx]=1
        return r

    def kick(start,epoch,indices,constant):
        b0=start(time(epoch))
        v0=R(b0).T
        y0=np.vstack((np.zeros((10,2)),v0)).ravel().astype(complex)

        def acceleration(b,q,v):
            E0,E1,_,K=chart["fun"](b)
            if constant:
                read=R(b)
                strength=(3/7)*(np.hypot(b[2],b[4])*b[6]-1)
                E0=E0+strength*read[::-1,:].T@read
            return np.linalg.solve(K,E0@q+E1@v)

        def rhs(t,y):
            q,v=y.reshape(20,2).reshape(2,10,2)
            return np.vstack((v,acceleration(start(t),q,v))).ravel()

        solution=solve_ivp(rhs,(time(epoch),time(indices[-1])),y0,
                           t_eval=[time(i) for i in indices],
                           method="DOP853",rtol=3e-13,atol=2e-15)
        assert solution.success
        observations=[]
        for i,y in zip(indices,solution.y.T):
            b=start(time(i))
            q,v=y.reshape(2,10,2)
            acc=acceleration(b,q,v)
            # The original reconstruction, including the longitudinal
            # shift, supplies the observation maps in this path.
            out=[]
            for j in range(2):
                full,*_=op.reconstruct(chart,b,q[:,j],v[:,j],acc[:,j])
                tr=sum(full[axis[x]] for x in ("Mxx","Myy","Mzz"))
                number=b[-1]**4*full[axis["Em"]]/b[-2]+tr/2+(6/5)*full[axis["Pi"]]
                flux=1j*full[axis["Sx"]]/b[0]
                out.append(np.r_[R(b)@q[:,j],number,flux])
            arr=np.array(out).T
            assert np.max(np.abs(np.imag(arr)))<3e-11
            observations.append((i,np.real(arr)))
        return observations

    digest_scale=int(data["integer_endpoint_scale"])
    bg=setup_background(init)
    worst=0.
    for name,constant in (("candidate",False),("constant_strength_control",True)):
        table={(i,j):val for i,j,val in data["triangular_samples"][name]}
        for j in (0,nodes//2):
            times=sorted({j,j+(nodes-j)//2,nodes})
            for i,actual in kick(bg,j,times,constant):
                envelope=np.array([[at(z,digest_scale) for z in row] for row in table[i,j]])
                delta=np.maximum(envelope[:,:,0]-actual,actual-envelope[:,:,1])
                worst=max(worst,float(np.max(delta)))
    reflected=init.copy()
    reflected[[6,7]]=0
    rc=op.constraint.subs({**dict(zip(op.bg,reflected)),op.bg[1]:0})
    reflected[1]=float(s.sqrt(-rc/s.Rational(33,10)))
    null_state=kick(setup_background(reflected),0,[nodes],False)[0][1]
    null_abs=max(abs(null_state[0,1]),abs(null_state[1,0]))
    return worst,float(null_abs)


def calculate():
    data=load(PARENT)
    d=data["details"]
    assert data["polynomial_artifact_sha256"]==digest(ROOT/POLY)
    polys=json.loads(gzip.decompress((ROOT/POLY).read_bytes()))
    matches=all(len(polys[branch])==d["tiles"] and
                all(len(x)==d["local_polynomial_degree"]+1 for x in polys[branch])
                for branch in d["branches"])
    worst,null=independent_samples(d)
    scale=int(d["integer_endpoint_scale"])
    row=d["control_number_ledger_bulk_terminal"]
    cmp=d["candidate_minus_control_terminal_observable"]
    results={
        "all_fundamental_tiles_are_replayably_retained":matches,
        "exact_fraction_residual_and_two_time_errors_check":all(
            exact_budget(p,d["tiles"]) for p in d["branches"].values()),
        "independent_Euler_and_full_current_match_two_source_epochs":worst<3e-10,
        "independent_reflected_numerical_cross_null":null<1e-12,
        "matching_failure_and_two_signed_terminal_differences":(
            at(row[0],scale)[1]<0 and at(cmp[0][1],scale)[1]<0 and at(cmp[1][0],scale)[1]<0),
    }
    return results,{"independent_maximum_interval_distance":format(worst,".12g"),
                    "reflected_numeric_cross_abs":format(null,".12g"),
                    "finite_time_kernel":"CONDITIONAL_OLD_B1_ONLY"}


def main():
    parser=argparse.ArgumentParser()
    output=parser.add_mutually_exclusive_group(required=True)
    output.add_argument("--out",type=Path)
    output.add_argument("--replay",type=Path)
    args=parser.parse_args()
    pins=dict(load(PARENT)["source_pins"])
    for rel in (SELF,SPEC,PARENT,MAIN,POLY):
        found=digest(ROOT/rel)
        assert rel not in pins or pins[rel]==found,rel
        pins[rel]=found
    before=snapshot(pins)
    checks,details=calculate()
    checks["all_pinned_inputs_and_sidecars_preserved"]=snapshot(pins)==before
    raw=(json.dumps({
        "checks":[{"name":k,"passed":bool(v)} for k,v in checks.items()],
        "details":details,"source_pins":pins,
        "physics_pass":False,"gate_effect":"NONE","review_status":"DEFERRED",
        "scope":"INDEPENDENT_OLD_B1_TWO_TIME_KERNEL_AUDIT_ELL4",
    },sort_keys=True,indent=2)+"\n").encode()
    if args.out:
        args.out.mkdir(parents=True,exist_ok=False)
        path=args.out/"receipt.json"
        path.write_bytes(raw)
        Path(str(path)+".sha256").write_text(digest(path)+"\n",encoding="ascii")
    else:
        assert (args.replay/"receipt.json").read_bytes()==raw,"Replay differs"
    failed=[k for k,v in checks.items() if not v]
    print(json.dumps({"checks":len(checks),"failed":failed,"pins":len(pins),"replay":bool(args.replay)}))
    assert not failed,failed


if __name__=="__main__":
    main()
