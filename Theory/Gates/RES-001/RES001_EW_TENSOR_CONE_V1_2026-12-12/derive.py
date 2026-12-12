"""Directional R4C1 tensor characteristics and the matched photon clock."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import sympy as s

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]


def evaluate():
    for name,digest in json.loads((HERE/"inputs.json").read_bytes()).items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    alpha,boost,z,speed=s.symbols("alpha v z s",real=True)
    eta=s.diag(-1,1,1,1)
    U=s.Matrix([1,0,0,0])
    inverse=eta+alpha*(U*U.T)
    covariant=eta-alpha/(1-alpha)*(eta*U)*(eta*U).T
    assert (inverse*covariant-s.eye(4)).applyfunc(s.simplify)==s.zeros(4)
    assert inverse[0,0]==alpha-1
    d=alpha/((1-alpha)*(1-boost*boost))
    ray=s.expand(speed*speed-1-d*(1-boost*z*speed)**2)
    assert s.simplify(ray.subs(alpha,0)-(speed*speed-1))==0
    assert s.simplify(ray.subs(boost,0)-(speed*speed-1/(1-alpha)))==0

    mp.mp.dps=65
    c=lambda a:1/mp.sqrt(1-a)
    def ray_speed(a,v,z):
        d=a/((1-a)*(1-v*v))
        # Outgoing solution in the observer chart with spacelike time slices.
        A=1-d*v*v*z*z
        assert A>0
        return (-d*v*z+mp.sqrt((d*v*z)**2+A*(1+d)))/A
    maxcheck=mp.mpf(0)
    for at in ("0","0.02","0.10"):
        a=mp.mpf(at)
        for vt in ("0","0.1","0.4"):
            v=mp.mpf(vt)
            for nt in ("-1","-0.65","0","0.7","1"):
                n=mp.mpf(nt)
                vx=(c(a)*n+v)/(1+v*c(a)*n)
                vy=c(a)*mp.sqrt(1-n*n)*mp.sqrt(1-v*v)/(1+v*c(a)*n)
                magnitude=mp.sqrt(vx*vx+vy*vy)
                error=abs(magnitude-ray_speed(a,v,vx/magnitude))
                maxcheck=max(maxcheck,error)
    assert maxcheck<mp.mpf("1e-58")

    low,hi=mp.mpf("-3e-15"),mp.mpf("7e-16")
    # Solve s=(1-alpha)^(-1/2) for alpha, using the published speed bounds.
    loalpha,hialpha=[1-1/(1+x)**2 for x in (low,hi)]
    distance_seconds=26*mp.mpf("3.0856775814913673e22")/299792458
    cases=[]
    for name,a in (("B1-frame",mp.mpf(0)),("G3",mp.mpf(1)/32),("hierarchical",mp.mpf(1)/128)):
        propagation=distance_seconds*(1-1/c(a))
        # Illustrative local observer velocities, not a fitted or registered
        # GW source axis. Axis extrema match exact boosted axial rays.
        v=mp.mpf("0.25")
        axial=[ray_speed(a,v,z) for z in (-1,1)]
        if a>0:
            assert axial[0]>axial[1]>1
        cases.append(dict(family=name,alpha13=str(a),fractional_speed_excess=mp.nstr(c(a)-1,18),
                          aligned_propagation_only_delay_seconds=mp.nstr(propagation,18),
                          intrinsic_delay_required_in_static_fixture_seconds=mp.nstr(mp.mpf("1.74")-propagation,18),
                          illustrative_axis_speed_range=[mp.nstr(min(axial),18),mp.nstr(max(axial),18)],
                          aligned_speed_comparator_pass=bool(low<=c(a)-1<=hi)))
    return {"eta_fixture":"1/4","distance_fixture_mpc":26,"ray_polynomial":str(s.factor(ray)),
            "boost_control_max_absolute_error":mp.nstr(maxcheck,9),
            "conditional_alpha13_bounds":[mp.nstr(loalpha,20),mp.nstr(hialpha,20)],
            "published_observed_delay_seconds":[1.74,.05],"cases":cases,
            "tilt_axis_and_band_status":"UNESTABLISHED_FOR_GW170817",
            "physics_pass":False,"gate_effect":"NONE","review_status":"DEFERRED"}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    group=p.add_mutually_exclusive_group(required=True)
    group.add_argument("--out",type=Path)
    group.add_argument("--verify",type=Path)
    args=p.parse_args()
    raw=(json.dumps(evaluate(),indent=2,sort_keys=True)+"\n").encode()
    if args.out:
        with args.out.open("xb") as f:f.write(raw)
    else:
        assert args.verify.read_bytes()==raw
    print(raw.decode(),end="")


if __name__=="__main__":main()
