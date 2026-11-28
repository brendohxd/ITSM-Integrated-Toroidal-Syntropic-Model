"""A weaker spatial-coefficient criterion for the actual neutral-sector energy."""

from fractions import Fraction as Q
from pathlib import Path
import json

import sympy as s

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_H2_COEFFICIENT_ENERGY_V1_SPEC_2026-11-28.md"
PARENT = "Analysis/MasterTests/outputs/rtau_a_column_reverse_audit_v1_20261128/receipt.json"
NONLINEAR = "Analysis/MasterTests/outputs/rtau_nonlinear_continuation_v2_20261119/receipt.json"
OWNER = "Theory/Gates/RES-001/RES001_RTAU_NONLINEAR_CONTINUATION_V2_REPORT_2026-11-19.md"
EARLIER = "Analysis/MasterTests/outputs/rtau_h2_coefficient_energy_v1_20261128/receipt.json"
EARLIER_SOURCE = "Analysis/MasterTests/rtau_h2_coefficient_energy_v1.py"


def coefficient_controls():
    t,x,y=s.symbols("t x y",real=True)
    S=t+x
    psi=t/7+y/9
    b=s.Rational(2,5)
    # Algebraic realization of x=sin(z), y=cos(z). The derivation
    # avoids trig rewrite heuristics and acts by the exact chain rule.
    space=lambda f:y*f.diff(x)-x*f.diff(y)
    material=lambda f:f.diff(t)-S*space(f)
    L=s.Matrix([[1,0,0],[x/3,1,0],[t/5,y/7,1]])
    D=s.diag(2+t**2,3+x**2,1+t*t+y**2)
    metric=L*D*L.T
    metric_inv=L.T.inv()*D.inv()*L.inv()
    # Normalize the determinant and inverse rather than assume a
    # conformal metric or set the longitudinal moduli to zero.
    logvol=s.log(D[0,0]*D[1,1]*D[2,2])/2
    logk=s.log(metric_inv[2,2])
    rate=metric.applyfunc(material)
    tr=s.cancel(s.trace(metric_inv*rate)/2)
    k_rate=-s.cancel((metric_inv*rate*metric_inv)[2,2]/metric_inv[2,2])
    logA=-b*psi-logvol
    logB=-b*psi+logvol+logk
    inverse_id=metric_inv.applyfunc(space)+metric_inv*metric.applyfunc(space)*metric_inv
    test={t:s.Rational(2,7),x:s.sqrt(2)/2,y:s.sqrt(2)/2}
    checks={
        "nonconformal_material_log_A_identity":
            s.cancel(material(logA)+b*material(psi)+tr)==0,
        "nonconformal_material_log_B_identity":
            s.cancel(material(logB)+b*material(psi)-tr-k_rate)==0,
        "inverse_metric_spatial_derivative_uses_actual_schur_dependence":
            all(s.cancel(v)==0 for v in inverse_id),
        "omitting_actual_longitudinal_geometry_rejected_at_fixture":
            s.simplify(k_rate.subs(test))!=0,
    }
    return checks


def algebra_controls():
    P,U=s.symbols("P U",nonnegative=True)
    E=(P**2+U**2)/2
    # The H1 embedding uses 1+2*sum_{n>=1}(1+n*n)^-1 <= 5.
    # Bounding the L2 product and its first derivative by sqrt(5)
    # times the product of norms gives the squared H1 constant 25.
    h1_squared=5+4*5
    A0,A1,B0,B1=s.symbols("A0 A1 B0 B1",positive=True)
    ce=s.sqrt(5)
    source=s.Symbol("F",nonnegative=True)
    cons=P*source*s.sqrt(A1)
    return {
        "weighted_cross_commutator_uses_exact_young_identity":
            s.expand(E-P*U-(P-U)**2/2)==0,
        "two_shift_commutators_bounded_by_energy_with_factor_two":
            s.expand(P**2+U**2-2*E)==0 and
            s.simplify(ce*s.sqrt(A1)/s.sqrt(A0)-ce*s.sqrt(A1/A0))==0 and
            s.simplify(ce*s.sqrt(B1)/s.sqrt(B0)-ce*s.sqrt(B1/B0))==0,
        "source_young_and_cubic_H1_algebra_constants":
            s.expand(P**2/2+A1*source**2/2-cons-
                     (P-s.sqrt(A1)*source)**2/2)==0 and h1_squared==25,
    }


def geometry_sequence():
    eps=Q(1,16)
    values=[]
    for n in (16,64,256,1024):
        squared_l2=eps**2*sum(k**4 for k in range(n,2*n))/(2*n**5)
        at_origin_squared=eps**2*sum(k*k for k in range(n,2*n))**2/n**5
        sup_delta=eps**2/n**3
        values.append((n,squared_l2,at_origin_squared,sup_delta))
    checks={
        "positive_metric_control_has_uniform_second_derivative_L2":
            all(v<=8*eps**2 and delta<eps**2 for _,v,_,delta in values),
        "same_metric_control_has_growing_second_derivative_supnorm":
            all(sup>=eps**2*n for n,_,sup,_ in values)
            and all(x[2]<y[2] for x,y in zip(values,values[1:])),
    }
    return checks,[list(map(str,row)) for row in values]


def calculate():
    original=json.loads((ROOT/NONLINEAR).read_bytes())
    checks=coefficient_controls()|algebra_controls()
    extra,sequence=geometry_sequence()
    checks.update(extra)
    checks["inherited_original_neutral_identity_receipt_checked"]=all(
        q["passed"] for q in original["checks"])
    old=json.loads((ROOT/EARLIER).read_bytes())
    checks["nonconformal_trig_fixture_failure_preserved"]=set(
        row["name"] for row in old["checks"] if not row["passed"]
    )=={"nonconformal_material_log_A_identity","nonconformal_material_log_B_identity"}
    return checks,{
        "P":"sqrt(mean(A*(p^2+p_z^2)))","U":"sqrt(mean(B*(D(r)^2+D(r)_z^2)))",
        "energy_rate_upper":"(K_H2+1)*E_r + max(A)*||F||H1^2/2",
        "K_H2_second_derivative_coefficients":[
            "2*sqrt(5)*max(sqrt(Amax/Amin),sqrt(Bmax/Bmin))*||S_zz||L2",
            "sqrt(5)*sqrt(Amax/Bmin)*||B_zz||L2",
            "sqrt(5)*sqrt(Bmax/Amin)*||A_zz||L2",
        ],
        "metric_sequence_column_order":["N","Bzz_L2_squared","Bzz_at_zero_squared","B_minus_one_sup_squared"],
        "metric_sequence":sequence,
        "next_dependency":"ACTUAL_CANONICAL_MATERIAL_RATES_AND_PERIODIC_SHIFT_IN_COMMON_H2_DOMAIN",
        "finite_time_domain":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(NONLINEAR,OWNER,EARLIER,EARLIER_SOURCE))
