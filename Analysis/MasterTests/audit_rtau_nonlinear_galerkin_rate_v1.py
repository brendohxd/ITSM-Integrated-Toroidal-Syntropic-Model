"""Independent interpolation envelope and weighted Green derivative checks."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_nonlinear_galerkin_rate_v1_20261130/receipt.json"


def calculate():
    s = sp.Symbol("s")
    base = sp.Matrix([[3, 1], [1, 2]])
    delta = sp.Matrix([[1, -1], [-1, 2]])
    low = base + s*delta
    high = sp.Matrix([[6, 1], [1, 5]]) + s*sp.diag(2, 3)
    p = sp.Matrix([1, 2])
    at_zero = lambda value: value.subs(s, 0)
    minimize = (low + high).inv() * low * p
    u = at_zero(minimize).applyfunc(sp.cancel)
    variation = at_zero(minimize.diff(s)).applyfunc(sp.cancel)
    k = (p-minimize).dot(low*(p-minimize)) + minimize.dot(high*minimize)
    envelope = (p-u).dot(delta*(p-u)) + u.dot(high.diff(s)*u)
    moving = -2*variation.dot(at_zero(low)*(p-u)) + 2*variation.dot(at_zero(high)*u)

    z = sp.Symbol("z", real=True)
    w = 3 + sp.sin(z)/2 + s*sp.cos(z)
    stiffness = 2 + sp.cos(z)/3 + s*sp.sin(z)
    phi = sp.sin(z) + s*sp.cos(2*z)
    source = -(stiffness*phi.diff(z)).diff(z)/w + 2+s
    relative = source - (2+s)
    direct_rhs = sp.cancel((w*relative).diff(s))
    known_flux = -(stiffness.diff(s)*phi.diff(z)).diff(z)
    required_rate_flux = -(stiffness*phi.diff(z, s)).diff(z)
    return {
        "interpolation_infimum_differential_matches_fixed_minimizer_form": (
            sp.cancel(at_zero(k.diff(s))-envelope) == 0
            and moving == 0 and variation != sp.zeros(2, 1)
        ),
        "omitting_either_endpoint_metric_derivative_changes_envelope": (
            (p-u).dot(delta*(p-u)) != 0 and u.dot(high.diff(s)*u) != 0
        ),
        "weak_green_rate_keeps_stiffness_measure_and_normalized_target": (
            sp.cancel(direct_rhs - known_flux - required_rate_flux) == 0
            and sp.cancel(w.diff(s)*relative) != 0 and sp.expand(known_flux) != 0
        ),
    }, {"fixture": "INDEPENDENT_INTERPOLATION_ENVELOPE_AND_WEIGHTED_GREEN_RATE"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
