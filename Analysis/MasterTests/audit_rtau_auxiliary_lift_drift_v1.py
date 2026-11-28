"""Check the prepared auxiliary map using geometry and Laurent coefficients."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
BASE = "Analysis/MasterTests/outputs/"
SPEC = "Theory/Gates/RES-001/RES001_RTAU_AUXILIARY_LIFT_DRIFT_V1_SPEC_2026-11-27.md"
PARENT = BASE + "rtau_auxiliary_lift_drift_v1_20261127/receipt.json"
MATRIX = BASE + "rtau_density_residual_matrix_v1_20261127/receipt.json"
SOLVE = BASE + "rtau_projected_joint_solve_v1_20261125/receipt.json"
PRODUCTION = "Analysis/MasterTests/rtau_auxiliary_lift_drift_v1.py"


def load(path):
    return json.loads((ROOT / path).read_bytes())


def gram_from_laurent():
    trials = [record["trial_coefficients_scaled_by_1e12"]
              for record in load(MATRIX)["details"]["columns"]
              if record["source"] in ("sin3","sin4")]
    z = s.Symbol("z", nonzero=True)
    multiplier = (z**3-z**-3)/(2*s.I)
    polynomials = [s.expand(sum(s.Rational(coef*n,2*10**12)*(z**n+z**-n)
                                for n,_,coef in trial)*multiplier)
                   for trial in trials]
    primitive = [s.expand(sum(term/(s.I*term.as_powers_dict()[z])
                              for term in s.Add.make_args(p)))
                 for p in polynomials]

    def norms(frame, low, high):
        matrix = s.Matrix(2,2,lambda i,j:s.expand(frame[i]*frame[j]).coeff(z,0))
        lo2,hi2 = (s.Rational(x)**2/2 for x in (low,high))
        return all(M[0,0]>0 and M.det()>0 for M in
                   (matrix-lo2*s.eye(2),hi2*s.eye(2)-matrix))

    return norms(polynomials,"0.148","0.168"),norms(primitive,"0.0247","0.120")


def calculate():
    f, g11, g12, g22, c, k = s.symbols("f g11 g12 g22 c k")
    G = s.Matrix([[g11,g12],[g12,g22]])
    m = s.Matrix(s.symbols("m1 m2"))
    scale = 1+k*f
    v = s.Symbol("v", positive=True)
    hzz = 1/c+(m.T*G.inv()*m)[0]/(scale*c**2)
    area_jet = s.simplify(s.diff(v*scale*hzz,k).subs(k,0))
    z = s.Symbol("z",real=True)
    a, Lam, u, ud, d, df = (s.Function(n)(z) for n in ("a","Lam","s","st","d","fz"))
    D = lambda x:s.diff(x,z)
    lapse_rate = D(a)/a
    zeta = -(D(d)+lapse_rate*d+u*df)/a**2
    metric_drift = -2*Lam*zeta-(ud*df+D(Lam)*d)/a**2
    # Independent linear equation with variable d_t. The coefficient
    # terms return to the original auxiliary equation after division by a.
    dtime = s.Function("dt")(z)
    residual = (D(a*dtime)+a*(ud*df+D(Lam)*d))/a**3
    complete = -s.diff(dtime,z)/a**2-lapse_rate*dtime/a**2+metric_drift
    comparison = s.simplify((complete+residual).subs(D(d),-lapse_rate*d-u*df))
    product,primitive = gram_from_laurent()
    parent = load(PARENT)
    results = parent["details"]

    radius = Q(1,13000)
    field = Q("0.00126")
    scale_term = Q(2,31000)*Q("0.11726")*Q(load(SOLVE)["details"]["rational_constants"]["auxiliary_gradient"])
    geometric_upper = 1/(1-2*radius)
    independent_lower = (1-2*radius)*(Q(3,47000)*(Q("0.148")-field)-scale_term)
    independent_upper = geometric_upper*(Q(3,47000)*(Q("0.168")+field)+scale_term)
    lower,upper = map(Q,results["ordinary_auxiliary_norm_interval"])

    m1,m2,ell1,ell2,t = s.symbols("m n e h t", nonzero=True)
    raw = s.Matrix([ell2,-ell1])
    row = s.Matrix([[ell1+t*m1,ell2+t*m2]])
    repaired = raw-s.Matrix([1,0])*(row*raw)[0]/row[0,0]
    checks = {
        "trace_variation_of_general_spatial_flux_weight": area_jet==v*f/c,
        "independent_differentiated_ordinary_auxiliary_residual": comparison==0,
        "exact_laurent_product_norm_enclosure": product,
        "exact_laurent_periodic_primitive_norm_enclosure": primitive,
        "ordinary_drift_interval_reproduced": independent_lower>lower and independent_upper<upper,
        "zero_auxiliary_value_cannot_eliminate_geometry_and_clock_drift":
            metric_drift.subs(D(d),-lapse_rate*d-u*df)!=0,
        "finite_rank_alt_lift_satisfies_original_moving_row":
            s.cancel((row*repaired)[0])==0 and repaired.subs(t,0)==raw,
        "scope_keeps_full_dynamics_open": parent["physics_pass"] is False and
            results["complete_projected_coupling"]=="OPEN",
    }
    return checks,{"exact_laurent_check":True,"full_constrained_lift_rate":"OPEN",
                   "full_cross_block":"OPEN"}


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(PRODUCTION,MATRIX,SOLVE))
