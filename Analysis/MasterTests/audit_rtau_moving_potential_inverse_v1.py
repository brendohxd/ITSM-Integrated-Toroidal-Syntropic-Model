"""Independent moving projected range and actual residual controls."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT,run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_moving_potential_inverse_v1_20261130/receipt.json"


def calculate():
    t,z = sp.symbols("t z",real=True)
    sine,cosine = sp.sin(z),sp.cos(z)
    mean = lambda value: sp.integrate(sp.expand(value),(z,0,2*sp.pi))/(2*sp.pi)
    v = 1+t*cosine/4
    source = cosine
    weighted_mean = mean(v*source)/mean(v)
    right = v*(source-weighted_mean)
    solution = (1-t**2/32)*cosine+t*sp.cos(2*z)/32
    defect = sp.simplify(-sp.diff(solution,z,2)/v-source)
    # A matrix analogue holds its ambient space fixed while the
    # compatible fiber rotates. Recover both original residuals.
    block = sp.Matrix([[2+t,sp.Rational(1,5)],[t/7,3]])
    lifting = block.inv()*sp.Matrix([1,0])
    correction = (sp.Matrix([[sp.Rational(1,7),t/9]])*lifting)[0]
    y = sp.Symbol("y", real=True)
    compatible = sp.Matrix([1,t])
    residual = sp.Matrix([[-t,1]])
    inverse_Y = sp.cancel(y/(1+correction))
    return {
        "weighted_projection_solves_in_fixed_zero_mean_space": (
            mean(right) == 0 and mean(solution) == 0
            and sp.trigsimp(-sp.diff(solution,z,2)-right) == 0
        ),
        "original_weighted_range_defect_is_retained_after_projection": (
            sp.trigsimp(defect+weighted_mean) == 0 and weighted_mean != 0
        ),
        "moving_compatible_fiber_requires_the_transported_residual_row": (
            residual*compatible == sp.zeros(1,1)
            and residual.subs(t,0)*compatible != sp.zeros(1,1)
        ),
        "ambient_inverse_recovers_the_input_and_original_admission_stays_separate": (
            sp.cancel((1+correction)*inverse_Y-y) == 0
            and abs(correction.subs(t,sp.Rational(1,5))) < sp.Rational(1,5)
        ),
    }, {"fixture":"MOVING_WEIGHTED_MEAN_AND_ROTATING_COMPATIBLE_FIBER"}


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT)
