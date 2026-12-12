"""Isotropic Weyl projection with the quadrupole receipt's normalization."""
import argparse
import hashlib
import json
from pathlib import Path

from scipy.integrate import quad

here=Path(__file__).resolve().parent


def shear(R,kind):
    def integrand(z):
        radius=(R*R+z*z)**.5
        newton=radius/(1+radius*radius)**1.5
        slope=(1-2*radius*radius)/(1+radius*radius)**2.5
        if kind=="parent":
            g=(newton+(newton*newton+4*newton)**.5)/2
            slope=slope/(g*(2+g)/(1+g)**2)
        else:
            g=newton
        return .5*R**2*(g/radius-slope)/radius**2
    fine,error=quad(integrand,0,float("inf"),epsabs=1e-12,epsrel=1e-12)
    coarse,_=quad(integrand,0,float("inf"),epsabs=1e-9,epsrel=1e-9)
    assert abs(fine-coarse)<1e-9
    return fine,error


def main():
    p=argparse.ArgumentParser(description=__doc__)
    choice=p.add_mutually_exclusive_group(required=True)
    choice.add_argument("--out",type=Path)
    choice.add_argument("--verify",type=Path)
    args=p.parse_args()
    source=(here/"receipt.json").read_bytes()
    assert (here/"receipt.json.sha256").read_text().split()[0]==hashlib.sha256(source).hexdigest()
    rows=[]
    for item in json.loads(source)["conditional_static_shear"]:
        R=item["R"]
        gr,_=shear(R,"gr")
        assert abs(gr-R*R/(1+R*R)**2)<1e-11
        mono,error=shear(R,"parent")
        rows.append({"R":R,"tangential_monopole":mono,"quadrature_error_estimate":error,
                     "gr_plummer_tangential":gr,**item})
    payload=(json.dumps({"samples":rows,"physics_pass":False,"gate_effect":"NONE"},indent=2,sort_keys=True)+"\n").encode()
    if args.out:
        with args.out.open("xb") as f:f.write(payload)
    else:
        assert args.verify.read_bytes()==payload
    print(payload.decode(),end="")


if __name__=="__main__":
    main()
