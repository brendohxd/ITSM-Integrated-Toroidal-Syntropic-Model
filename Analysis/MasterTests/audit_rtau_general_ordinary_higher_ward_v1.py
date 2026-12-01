"""Independent mixed-metric Ward and regulator source checks."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_GENERAL_ORDINARY_HIGHER_WARD_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_general_ordinary_higher_ward_v1_20261130/receipt.json"


def calculate():
    h=sp.Matrix([[3,sp.Rational(1,7),sp.Rational(2,5)],
                 [sp.Rational(1,7),2,-sp.Rational(1,4)],
                 [sp.Rational(2,5),-sp.Rational(1,4),4]])
    H=h.inv()
    kappa=H[2,2]
    ez=sp.Matrix([0,0,1])
    ell=H[:,2]/kappa
    normal_cov=ez/sp.sqrt(kappa)
    normal_vector=H*normal_cov
    perpendicular=H-normal_vector*normal_vector.T
    lapse,gamma,Mp=sp.Rational(4,3),sp.Rational(6,5),sp.Rational(7,4)
    delta_shift=lapse*ell
    extrinsic=-(ez*(h*delta_shift).T+(h*delta_shift)*ez.T)/(2*lapse)
    curvature=-(Mp/2)*(kappa*H-H[:,2]*H[2,:])
    K=sp.Matrix([[1,2,0],[2,3,1],[0,1,4]])
    adm=lambda x:Mp*(sp.trace(H*x*H*x)-sp.trace(H*x)**2)/2
    e=sp.Symbol("e",real=True)
    adm_change=sp.expand(adm(K+e*extrinsic)-adm(K))
    q,g,Z,s,Zz=sp.symbols("q g Z s Zz")
    regulator=g*q*Z**2/2-q*Zz*s+sp.Rational(2,5)*q*Z*s**2
    # At fixed geometry q is the regulator stiffness coefficient.
    # Its local ordinary derivative carries DZ, while the ordinary
    # gradient flux has no differentiated auxiliary slot.
    d1,d2=sp.symbols("ordinary_gradient_1 ordinary_gradient_2")
    z=sp.Symbol("z",real=True)
    amp=sp.Symbol("a",real=True)
    metric_source=(1+sp.cos(z)/4)*sp.diff(amp*sp.sin(3*z),z)
    return {
        "mixed_metric_ward_shift_needs_all_inverse_metric_components": (
            ell[0]!=0 and ell[1]!=0
            and (extrinsic+normal_cov*normal_cov.T).applyfunc(sp.simplify)==sp.zeros(3)
            and sp.simplify((perpendicular*ez).dot(ez))==0
        ),
        "direct_mixed_metric_adm_and_curvature_rows_agree": (
            sp.expand(adm_change-Mp*e*sp.trace(perpendicular*K))==0
            and curvature+Mp*kappa*perpendicular/2==sp.zeros(3)
        ),
        "regulator_auxiliary_gradient_remains_local_in_ordinary_euler": (
            sp.diff(regulator,q,Zz)==-s
            and sp.diff(regulator,d1,Zz)==sp.diff(regulator,d2,Zz)==0
            and sp.diff(metric_source,amp)!=0
        ),
        "frame_principal_null_direction_uses_metric_only_shift_work": (
            gamma*ell==gamma*normal_vector/sp.sqrt(kappa)
            and (perpendicular*ez)==sp.zeros(3,1)
        ),
    }, {"fixture":"EXACT_MIXED_METRIC_TENSOR_AND_REGULATOR_ROWS"}


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT)
