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
        return solution.sol

    import sympy as s
    from scipy.special import roots_legendre
    # Registered P0-B radial balance: rho=1, M_P^2=1, V'(1)=101/80.
    mu2=s.Rational(101,80)
    mr2=(1+s.Rational(3,4)+s.Rational(5,80))-mu2
    mk2=s.factor(mu2*(mr2+4*mu2)/(2*mr2))
    ratio=s.factor(mk2/mr2)
    assert mr2==s.Rational(11,20) and ratio>1
    # Euler variation of the static ADM density, normalized by M_P^2,
    # gives the spatial equation Delta(Psi-Phi)=0. Its homogeneous
    # solution is fixed by isolated boundary conditions.
    x,y,z=s.symbols("x y z",real=True)
    variables=(x,y,z)
    phi=s.Function("Phi")(*variables)
    psi=s.Function("Psi")(*variables)
    gradients=lambda f:s.Matrix([s.diff(f,k) for k in variables])
    gp,gs=gradients(phi),gradients(psi)
    ell=gs.dot(gs)-2*gp.dot(gs)-s.Function("J")(gp.dot(gp))
    spatial=sum(s.diff(s.diff(ell,s.diff(psi,k)),k) for k in variables)
    assert s.simplify(spatial-2*sum(s.diff(psi-phi,k,2) for k in variables))==0

    def projected(field,R,cut,n):
        node,weight=roots_legendre(n)
        # Split the line into logarithmic-scale panels to resolve the core
        # while bounding the line truncation by an independent cutoff check.
        edges=np.r_[0.,np.geomspace(.05,cut,17)]
        z=np.concatenate([(hi+lo)/2+(hi-lo)*node/2 for lo,hi in zip(edges[:-1],edges[1:])])
        weights=np.concatenate([(hi-lo)*weight for lo,hi in zip(edges[:-1],edges[1:])])
        radius=np.sqrt(R*R+z*z)
        return float(np.dot(weights,field(np.log(radius))[0]*R*R/radius**2))

    def polar(f,R,h):
        f0=f(R)
        fp=(f(R+h)-f(R-h))/(2*h)
        fpp=(f(R+h)-2*f0+f(R-h))/h**2
        return np.array([.5*(fp/R-4*f0/R**2-fpp),2*(fp/R-f0/R**2)])

    def cartesian(f,R,h):
        theta=np.pi/8
        x=R*np.cos(theta)
        y=R*np.sin(theta)
        def value(x,y):
            r=np.hypot(x,y)
            return f(r)*(x*x-y*y)/(r*r)
        mid=value(x,y)
        xx=(value(x+h,y)-2*mid+value(x-h,y))/h**2
        yy=(value(x,y+h)-2*mid+value(x,y-h))/h**2
        xy=(value(x+h,y+h)-value(x+h,y-h)-value(x-h,y+h)+value(x-h,y-h))/(4*h*h)
        t=-.5*(xx-yy)*np.cos(2*theta)-xy*np.sin(2*theta)
        cross=.5*(xx-yy)*np.sin(2*theta)-xy*np.cos(2*theta)
        return np.array([t/np.cos(2*theta),cross/np.sin(2*theta)])

    # Normalization control: point-mass angular lensing potential log R
    # has gamma_t=R^-2, kappa=0 away from the lens.
    R=1.3
    for h in (1e-3,5e-4):
        f0=np.log(R)
        first=(np.log(R+h)-np.log(R-h))/(2*h)
        second=(np.log(R+h)-2*f0+np.log(R-h))/h**2
        assert abs(.5*(first/R-second)-1/R**2)<1e-6
        assert abs(.5*(first/R+second))<1e-6
    field=solve("parent",0,.0001,1000.,2e-10)
    samples=[]
    for radius in (.5,1.,2.,4.):
        full=lambda R:projected(field,R,160.,20)
        short=lambda R:projected(field,R,80.,20)
        h=radius/1000
        values=polar(full,radius,h)
        angular_check=cartesian(full,radius,h)
        derivative_refinement=polar(full,radius,h/2)
        cutoff_change=polar(short,radius,h)-values
        assert np.max(abs(values-angular_check))<3e-6
        assert np.max(abs(values-derivative_refinement))<3e-6
        assert np.max(abs(cutoff_change))<3e-5
        samples.append({"R":radius,"tangential_cos2":float(values[0]),"cross_sin2":float(values[1]),
                        "cartesian_difference":float(np.max(abs(values-angular_check))),
                        "step_difference":float(np.max(abs(values-derivative_refinement))),
                        "line_cutoff_difference":float(np.max(abs(cutoff_change)))})
    return {"registered_mK2":str(mk2),"registered_Mrho2":str(mr2),
            "locality_ratio_lower_bound":str(ratio),"registered_window":"NO_TF_AQUAL_OVERLAP_AT_REGISTERED_EVENT",
            "conditional_static_shear":samples,
            "scope":"isolated local P0-B leading static projection with geometric and source amplitude factored out",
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
