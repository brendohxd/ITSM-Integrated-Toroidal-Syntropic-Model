"""First-order quadrupole response of the A04.2 static comparators."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp
from scipy.linalg import solve_banded

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
LEFT, RIGHT = 1.0, 4.0
ELL = 2
A0 = 1.0
TRACKING = (0.5, 2.0, 8.0)
BOUNDARIES = ("fixed_potential", "fixed_radial_flux")


def source(r):
    return ((r-LEFT)*(RIGHT-r))**2 / ((RIGHT-LEFT)/2)**4


def background(r):
    b = 1/r
    g = (b+np.sqrt(b*b+4*A0*b))/2
    tangent = g/(A0+g)
    radial = tangent + g*A0/(A0+g)**2
    return tangent, radial


def coefficients(kind, r, c=0.0):
    if kind == "laplace":
        return np.ones_like(r), np.ones_like(r)
    t, a = background(r)
    if kind == "parent":
        return t,a
    assert kind == "scalar"
    return c*t/(1-c*t), c*a/(1-c*a)


def boundary_value(kind, c, boundary, r):
    def rhs(q,y):
        t,a = coefficients(kind,q,c)
        return np.stack((y[1]/(q*q*a),ELL*(ELL+1)*t*y[0]+source(q)))
    row = 0 if boundary=="fixed_potential" else 1
    init = np.linspace(LEFT,RIGHT,49)
    solution = solve_bvp(rhs,lambda left,right:np.array([left[row],right[row]]),
                         init,np.zeros((2,init.size)),tol=1e-10,max_nodes=18000)
    assert solution.success, solution.message
    y = solution.sol(r)
    return np.stack((y[0],rhs(r,y)[0]))


def finite_volume(kind,c,boundary,n):
    h = (RIGHT-LEFT)/n
    r = np.linspace(LEFT,RIGHT,n+1)
    faces = r[:-1]+h/2
    _, radial = coefficients(kind,faces,c)
    t,_ = coefficients(kind,r,c)
    flux = faces**2*radial/h
    # Integrate each control volume. The endpoints have half-width cells in
    # the homogeneous Neumann case and prescribed values in the Dirichlet case.
    widths = np.full(n+1,h)
    widths[[0,-1]] *= 0.5
    matrix = np.zeros((3,n+1))
    matrix[0,1:] = flux
    matrix[2,:-1] = flux
    matrix[1] = -ELL*(ELL+1)*t*widths
    matrix[1,:-1] -= flux
    matrix[1,1:] -= flux
    rhs = widths*source(r)
    if boundary=="fixed_potential":
        matrix[1,[0,-1]]=1.
        matrix[0,1]=matrix[2,-2]=0.
        rhs[[0,-1]]=0.
    psi=solve_banded((1,1),matrix,rhs)
    return r,np.stack((psi,np.gradient(psi,h,edge_order=2)))


def force(response,r):
    # Coefficients of P2 in radial acceleration and dP2/dtheta in tangential acceleration.
    return np.stack((-response[1],-response[0]/r))


def maxabs(v):
    return float(np.max(np.abs(v)))


def calculate():
    pins=json.loads((HERE/"inputs.json").read_bytes())
    for name,digest in pins.items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    r=np.linspace(LEFT,RIGHT,1025)
    component_names=("radial","angular")
    results={}
    for bc in BOUNDARIES:
        parent=force(boundary_value("parent",0,bc,r),r)
        laplace=boundary_value("laplace",0,bc,r)
        solutions={}
        for lam in TRACKING:
            c=lam/(1+lam)
            t,a=background(r)
            ts,ars=coefficients("scalar",r,c)
            np.testing.assert_allclose(c+c/ars,1/a,rtol=1e-14,atol=0)
            np.testing.assert_allclose(c+c/ts,1/t,rtol=1e-14,atol=0)
            assert min(np.min(ts),np.min(ars),np.min(t),np.min(a))>0
            total=force(c*laplace+c*boundary_value("scalar",c,bc,r),r)
            differences=[]
            for n in (256,512,1024):
                radial,lap=finite_volume("laplace",0,bc,n)
                _,scalar=finite_volume("scalar",c,bc,n)
                _,single=finite_volume("parent",0,bc,n)
                # Each finite-volume grid is a subset of the BVP readout grid.
                reference=force(c*lap+c*scalar,radial)
                indices=np.arange(0,1025,1024//n)
                differences.append([maxabs(reference-total[:,indices]),
                                    maxabs(force(single,radial)-parent[:,indices])])
            errors=np.asarray(differences)
            assert np.all(errors[1:]<0.55*errors[:-1]),errors
            solutions[lam]=(total,errors)
        comparisons=[]
        for lo,hi in (("parent",0.5),(0.5,2.0),(2.0,8.0)):
            rhs, right_error=solutions[hi]
            if lo=="parent":
                lhs=parent
                numerical=right_error[-1].sum()
            else:
                lhs,left_error=solutions[lo]
                numerical=left_error[-1,0]+right_error[-1,0]
            maxima=[maxabs(row) for row in rhs-lhs]
            assert min(maxima)>10*numerical,(bc,lo,hi,maxima,numerical)
            comparisons.append({"pair":[lo,hi],"max_component_difference":dict(zip(component_names,maxima,strict=True)),
                                "finest_cross_solver_error_sum":float(numerical)})
        results[bc]={"comparison":comparisons,
                     "parent_peak_component":dict(zip(component_names,map(maxabs,parent),strict=True)),
                     "solver_refinement_errors":{str(k):e.tolist() for k,(_,e) in solutions.items()}}
    return {"ell":ELL,"shell":[LEFT,RIGHT],"model_a0_input":A0,"tracking":TRACKING,
            "units":"dimensionless response per unit perturbation amplitude",
            "results":results,"physics_pass":False,"gate_effect":"NONE","review_status":"DEFERRED"}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out",type=Path)
    group.add_argument("--verify",type=Path)
    args=parser.parse_args()
    output=(json.dumps(calculate(),indent=2,sort_keys=True)+"\n").encode()
    if args.out:
        with args.out.open("xb") as handle:
            handle.write(output)
    else:
        assert args.verify.read_bytes()==output
    print(output.decode(),end="")


if __name__=="__main__":
    main()
