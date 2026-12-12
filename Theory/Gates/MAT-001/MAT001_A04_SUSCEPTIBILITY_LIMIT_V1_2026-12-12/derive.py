"""Static variational and regularization controls for the A04.6 question."""
import argparse
import hashlib
import json
from pathlib import Path

import sympy as s

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]


def evaluate():
    for name,digest in json.loads((HERE/"inputs.json").read_bytes()).items():
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    Y,a,z,e,d,g=s.symbols("Y a0 z epsilon delta g",positive=True)
    E=Y**2/(2*a*a*(z+e))+a*a*z**3/6
    y_on=a*a*z*(z+e)
    branch=(s.sqrt(e*e+4*Y/a**2)-e)/2
    stiffness=s.factor(s.diff(E,z,2).subs(Y,y_on))
    envelope=s.factor(E.subs(z,branch))
    ratio=s.sqrt(z/(z+e))
    threshold=(1-d)**2/(d*(2-d))
    # Analytic non-affine control: a stable critical auxiliary can yield
    # a nonanalytic contribution, but relaxation fixes its leading sign.
    h,b,w=s.symbols("h b w",positive=True)
    critical=b*w**6/6-h*Y*w**2/2
    active=(h*Y/b)**s.Rational(1,4)
    critical_energy=s.simplify(critical.subs(w,active))

    def zero(expr):return s.simplify(expr)==0
    checks={
        "regularized_stationarity":zero(s.diff(E,z).subs(Y,y_on)),
        "explicit_root_positive_and_solves_quadratic":zero(branch*(branch+e)-Y/a**2),
        "positive_stiffness":stiffness.is_positive is True,
        "envelope_derivative_is_susceptibility":zero(s.diff(envelope,Y)-branch),
        "smoothed_low_gradient_slope":zero(s.limit(branch/Y,Y,0,dir="+")-1/(a*a*e)),
        "smoothed_low_gradient_flux_cubic":zero(s.limit((branch*g).subs(Y,g*g)/g**3,g,0,dir="+")-1/(a*a*e)),
        "singular_branch_recovers_quadratic_flux":zero(s.limit(branch,e,0,dir="+")-s.sqrt(Y)/a),
        "iterated_limits_differ":zero(s.limit(branch/s.sqrt(Y),Y,0,dir="+")) and zero(s.limit(branch/s.sqrt(Y),e,0,dir="+")-1/a),
        "relative_accuracy_threshold":zero((ratio**2).subs(z,e*threshold)-(1-d)**2),
        "stable_analytic_critical_stationarity":zero(s.diff(critical,w).subs(w,active)),
        "stable_analytic_critical_negative_cubic":zero(critical_energy+h**s.Rational(3,2)*Y**s.Rational(3,2)/(3*s.sqrt(b))),
        "stable_analytic_critical_positive_stiffness":s.simplify(s.diff(critical,w,2).subs(w,active)).is_positive is True,
    }
    return dict(checks=checks,regularized_susceptibility=str(branch),
        minimum_stiffness=str(stiffness),stiffness_at_zero_gradient=str(s.limit(stiffness,z,0,dir="+")),
        critical_energy=str(critical_energy),critical_axis="analytic stable relaxation control",
        tolerance_z_over_eps=str(threshold),
        tolerance_g_over_a_eps=str(s.factor(s.sqrt(threshold*(1+threshold))).subs(d,s.Rational(1,100))),
        physics_pass=False,gate_effect="NONE",review_status="DEFERRED")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--out",type=Path)
    g.add_argument("--verify",type=Path)
    args=p.parse_args()
    result=evaluate()
    payload=(json.dumps(result,sort_keys=True,indent=2)+"\n").encode()
    if args.out:
        with args.out.open("xb") as fp:fp.write(payload)
    else:
        assert args.verify.read_bytes()==payload
    print(payload.decode(),end="")
    return not all(result["checks"].values())


if __name__=="__main__":raise SystemExit(main())
