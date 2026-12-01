"""Independent force, original charge and four-amplitude controls."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FINITE_COMPATIBLE_RADIUS_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_finite_compatible_radius_v1_20261130/receipt.json"
TRACE = "Analysis/MasterTests/outputs/rtau_scalar_trace_radius_v1_20261130/receipt.json"


def calculate():
    p, gamma, u, slope, a, b, c = sp.symbols("p gamma u s a b c", real=True)
    strength = sp.Rational(2,7)
    y = a*p**2+2*b*p+c
    force = sp.Rational(3,2)*(gamma*p+u*slope)**2-strength*y**sp.Rational(3,2)
    second = 3*gamma**2-3*strength*(a*sp.sqrt(y)+(a*p+b)**2/sp.sqrt(y))
    energy = p*force.diff(p)-force

    n, volume, z, sigma, e, reg, aux = sp.symbols("N v Z Sigma E b0 Raux")
    delta_clock = -z-aux/volume
    original_clock = n*volume*(sigma-e+reg*(z**2/2+z*delta_clock))
    off_range = n*volume*(sigma-e-reg*z**2/2)-reg*n*z*aux
    dropped = n*volume*(sigma-e-reg*z**2/2)

    s = sp.Symbol("t")
    linear = sp.Matrix([[-1,0,0,0],[0,sp.Rational(1,13),0,0],[0,0,1,0],
                        [0,-sp.Rational(1,4),sp.Rational(1,10),-sp.Rational(1,4)]])
    drift = sp.zeros(4)
    drift[3,0] = 1
    defect = sp.Matrix([1,2,-1,3])
    amplitudes = -(linear+s*drift).inv()*defect*s**2
    residual = (linear+s*drift)*amplitudes+defect*s**2
    anchor_only = -linear.inv()*defect*s**2
    omitted = (linear+s*drift)*anchor_only+defect*s**2

    result = json.loads((ROOT/PARENT).read_bytes())["details"]
    projected = json.loads((ROOT/TRACE).read_bytes())["details"]
    rx = Q(result["independent_compatible_kernel_radius"])
    ra = Q(result["finite_amplitude_trial_radius"])
    rs = Q(projected["independent_projected_source_ball"])
    a_inverse = Q(450000)
    d_columns = Q(100000)
    derivative = 16*10000/rs**2
    finite_loss = a_inverse*derivative*2*rx*d_columns
    return {
        "norm_cubed_clock_hessian_and_legendre_derivative": (
            sp.simplify(force.diff(p,2)-second)==0
            and sp.simplify(energy.diff(p)-p*second)==0
            and sp.simplify(second-3*gamma**2)!=0
        ),
        "off_range_clock_charge_requires_original_auxiliary_term": (
            sp.expand(original_clock-off_range)==0
            and sp.expand(original_clock-dropped)==-reg*n*z*aux
            and original_clock.subs(aux,0).expand()==dropped.expand()
        ),
        "finite_graph_is_curved_and_keeps_drifting_charge_correction": (
            residual.applyfunc(sp.simplify)==sp.zeros(4,1)
            and amplitudes.diff(s).subs(s,0)==sp.zeros(4,1)
            and amplitudes.diff(s,2).subs(s,0)==-2*linear.inv()*defect
            and omitted[3]!=0
        ),
        "exact_rational_full_chart_radii_have_finite_inverse_and_density_slack": (
            rx==d_columns*ra and 2*rx<rs/2 and finite_loss<=Q(1,4)
            and Q(188,1000)-2*10000/rs*(2*rx)>Q(result["compatible_reconstructed_dust_density_lower"])
        ),
    }, {
        "scope":"INDEPENDENT_FORCE_AUXILIARY_CHARGE_AND_FINITE_GRAPH_CONTROLS",
        "omitted_dynamic_charge_fixture":str(omitted[3]),
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (TRACE,))
