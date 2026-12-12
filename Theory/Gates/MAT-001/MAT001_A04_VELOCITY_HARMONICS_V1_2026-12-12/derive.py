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
    from scipy.integrate import trapezoid
    import sympy as s

    # All amplitudes are linear responses per unit perturbation.
    R=read_r
    gN=R/(1+R*R)**1.5
    g=(gN+np.sqrt(gN*gN+4*gN))/2
    dg=(1-2*R*R)/(1+R*R)**2.5/(g*(2+g)/(1+g)**2)
    omega=np.sqrt(g/R)
    kappa2=dg+3*g/R
    denominator=kappa2-4*omega**2
    assert np.min(kappa2)>0
    assert np.min(abs(denominator)/omega**2)>.4

    def velocity(force):
        potential=-R*force[1]
        derivative=-force[0]
        radial_displacement=-(derivative+2*potential/R)/denominator
        radial=-2*omega*radial_displacement
        tangent=-potential/(R*omega)-kappa2*radial_displacement/(2*omega)
        first=(radial+tangent)/2
        third=(tangent-radial)/2
        # Independent discrete projection from an actual azimuthal ring.
        theta=np.linspace(0,2*np.pi,64,endpoint=False)
        projected=(radial[:,None]*np.sin(2*theta)*np.sin(theta)
                   +tangent[:,None]*np.cos(2*theta)*np.cos(theta))
        np.testing.assert_allclose(np.mean(2*projected*np.cos(theta),axis=1),first,atol=1e-13)
        np.testing.assert_allclose(np.mean(2*projected*np.cos(3*theta),axis=1),third,atol=1e-13)
        return first,third

    fine_signals={name:velocity(field) for name,field in tighter.items()}
    err={}
    for name in tighter:
        a=velocity(coarse[name])[1]
        b=velocity(fine[name])[1]
        c=velocity(tighter[name])[1]
        err[name]=float(np.max(abs(a-b))+np.max(abs(b-c)))
    def inner(a,b):
        return float(trapezoid(a*b,x=np.log(R)))
    def norm(a):
        return inner(a,a)**.5
    outcomes=[]
    for lhs,rhs in (("parent","0.5"),("0.5","2.0"),("2.0","8.0")):
        h=fine_signals[lhs][1]
        j=fine_signals[rhs][1]
        scale=inner(h,j)/inner(j,j)
        residual=norm(h-scale*j)/norm(h)
        maximum_difference=float(np.max(abs(h-j)))
        assert maximum_difference>10*(err[lhs]+err[rhs])
        # The shape residual is separated from the two endpoint-solver
        # error proxies even after refitting one overall amplitude.
        assert norm(h-scale*j)>10*np.sqrt(np.log(R[-1]/R[0]))*(err[lhs]+abs(scale)*err[rhs])
        outcomes.append(dict(pair=[lhs,rhs],maximum_h3_difference=maximum_difference,
                             matched_amplitude_scale=scale,relative_shape_residual=residual,
                             error_proxy_sum=err[lhs]+err[rhs]))

    # Solve the two planar forced orbit equations independently for the
    # cosine radial displacement X and sine angular displacement Theta.
    X,Theta,O,K,R0,P,Pd=s.symbols("X Theta Omega kappa2 R Phi2 Phi2_prime",nonzero=True)
    matrix=s.Matrix([[K-8*O**2,-4*R0*O**2],[-4*O**2,-4*R0*O**2]])
    solved=matrix.inv()*s.Matrix([-Pd,2*P/R0])
    assert s.simplify(solved[0]+(Pd+2*P/R0)/(K-4*O**2))==0
    return {"pairs":outcomes,"readout_radius":[float(R[0]),float(R[-1])],
            "minimum_normalized_detuning":float(np.min(abs(denominator)/omega**2)),
            "scope":"cold nearly circular tracer, stationary aligned m=2; velocities divided by sin(inclination)",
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
