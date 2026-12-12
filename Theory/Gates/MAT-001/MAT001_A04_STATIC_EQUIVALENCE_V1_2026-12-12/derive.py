"""Static spherical inverse construction for the published two-potential template."""
import argparse
import hashlib
import json
from pathlib import Path

import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def evaluate():
    pins = json.loads((HERE/"inputs.json").read_bytes())
    for name,digest in pins.items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest, name
    a,g,u,L,b = s.symbols("a0 g u lambda g_N", positive=True)
    c = L/(1+L)
    mu = g/(a+g)
    newton = mu*g
    scalar = s.factor(g-c*newton)
    # j is the derivative of the scalar free function with respect to u**2.
    j = s.factor(c*newton/scalar)
    g_from_u = s.factor(scalar-u).as_numer_denom()[0]
    candidate = (u-a+s.sqrt((a-u)**2+4*(1-c)*a*u))/(2*(1-c))
    slope = s.factor(s.diff(scalar,g))
    lower_margin = s.factor(slope-(1-c))
    p0_g = (b+s.sqrt(b*b+4*a*b))/2
    j_of_u = j.subs(g,candidate)
    small = s.simplify(s.limit(j_of_u/u,u,0,dir="+"))
    big = s.simplify(s.limit(j_of_u,u,s.oo))

    def says_zero(expr):
        return s.simplify(expr)==0

    fixture=[]
    for lam in (s.Rational(1,2),s.Integer(2),s.Integer(8)):
        for baryon in (s.Rational(1,100),s.Integer(1),s.Integer(100)):
            inputs={L:lam,a:s.Rational(2,3)}
            # Independent solve of j(u)*u-rhs, with its own bracketing.
            import mpmath as mp
            with mp.workdps(45):
                current=s.lambdify(u,(j_of_u*u).subs(inputs),"mpmath")
                target=mp.mpf(str(s.N((c*baryon).subs(inputs),45)))
                lo,hi=mp.mpf(0),mp.mpf(1)
                while current(hi)<target:
                    hi*=2
                for _ in range(150):
                    mid=(lo+hi)/2
                    if current(mid)<target:
                        lo=mid
                    else:
                        hi=mid
                total=(lo+hi)/2+target
                expected=mp.mpf(str(s.N(p0_g.subs({a:s.Rational(2,3),b:baryon}),45)))
                fixture.append({"lambda":str(lam),"g_N":str(baryon),
                                "relative_error":float(abs(total/expected-1))})
    checks={
        "exact_flux_with_same_observed_force": says_zero(j*scalar-c*newton),
        "invertible_scalar_map_lower_slope_margin": says_zero(lower_margin-c*a*a/(a+g)**2),
        "explicit_positive_root": says_zero(g_from_u.subs(g,candidate)),
        "scalar_low_gradient_coefficient": says_zero(small-c/a),
        "scalar_high_gradient_tracking": says_zero(big-L),
        "fixed_high_gradient_Newton_normalization": says_zero(c*(1+1/L)-1),
        "low_branch_scale_remains_in_free_function": says_zero(s.diff(small,a)+c/a**2),
        "same_spherical_curve_different_internal_gradient": says_zero(s.diff(scalar,L)+newton/(1+L)**2),
        "independent_bisection_controls": max(x["relative_error"] for x in fixture)<1e-38,
    }
    return dict(checks=checks,fixtures=fixture,scalar_gradient=str(scalar),
                scalar_slope_minus_lower_bound=str(lower_margin),j_parametric=str(j),
                j_low_gradient_slope=str(small),j_high_limit=str(big),
                g_as_function_of_scalar_gradient=str(candidate),
                source="Skordis and Zlosnik, arXiv:2007.00082v3, Eq. (2) and tracking limit",
                matching="NON_IDENTIFIED_BY_SPHERICAL_CURVE_AND_NEWTON_LIMIT",
                physics_pass=False,gate_effect="NONE",review_status="DEFERRED")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    group=p.add_mutually_exclusive_group(required=True)
    group.add_argument("--out",type=Path)
    group.add_argument("--verify",type=Path)
    args=p.parse_args()
    receipt=evaluate()
    data=(json.dumps(receipt,indent=2,sort_keys=True)+"\n").encode()
    if args.out:
        with args.out.open("xb") as f:
            f.write(data)
    else:
        assert args.verify.read_bytes()==data
    print(data.decode(),end="")
    return not all(receipt["checks"].values())


if __name__=="__main__":
    raise SystemExit(main())
