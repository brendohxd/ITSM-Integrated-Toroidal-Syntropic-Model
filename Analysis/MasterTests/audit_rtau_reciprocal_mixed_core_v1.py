"""Independent potential-energy, root-bound and periodic density controls."""
from fractions import Fraction
from pathlib import Path
import json

import sympy as sp

from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_RECIPROCAL_MIXED_CORE_V1_SPEC_2026-11-29.md"
BASE = "Analysis/MasterTests/outputs/"
PARENT = BASE + "rtau_reciprocal_mixed_core_v1_20261129/receipt.json"
SOURCE = BASE + "rtau_mixed_principal_assembly_v1_20261104/receipt.json"


def calculate():
    v = json.loads((ROOT / SOURCE).read_bytes())["values_binary"]
    def bound(name, index):
        sign, mantissa, exponent, _ = v[name][index]
        return Fraction((-1 if sign else 1)*mantissa) * Fraction(2)**exponent
    raw_of = bound("force_to_ordinary_norm", 1)
    raw_fo = bound("ordinary_to_force_norm", 1)
    kap = bound("kappa", 0)
    d = bound("d", 0)
    a = bound("force_inverse_mass", 0)

    z = sp.Symbol("z", real=True)
    s, r, V, x, y = [sp.Function(name)(z) for name in ("s", "r", "V", "x", "y")]
    D = lambda f: sp.diff(f,z)
    P = lambda f: -D(V*D(f))
    X,Y = r*x,s*y
    rates = sp.Matrix([r**2*P(Y), -s**2*P(X)])
    normalized = sp.diag(1/r,1/s)*rates
    flux = V*((s*y)*D(r*x)-(r*x)*D(s*y))
    k = (1+sp.cos(z)) * (1+sp.sin(z))
    # An ordinary input with nonzero mean generates a reverse density term.
    primitive2 = -sp.cos(z)-sp.sin(z)-sp.sin(2*z)/8
    return {
        "separate_whole_root_bounds_from_raw_action_cross_blocks": (
            max(raw_fo/kap, raw_of/(d*a)) < Fraction(201,1000)
        ),
        "potential_graph_uses_exact_reciprocal_adjoint_pair": (
            normalized-sp.Matrix([r*P(s*y),-s*P(r*x)])
        ).applyfunc(sp.simplify)==sp.zeros(2,1),
        "normalized_pair_energy_derivative_is_periodic_divergence": sp.simplify(
            x*normalized[0]+y*normalized[1]-D(flux)
        )==0,
        "two_primitives_retain_weighted_density_source_mean": (
            sp.trigsimp(D(D(primitive2))-(k-1))==0
            and sp.integrate(primitive2,(z,0,2*sp.pi))==0
        ),
        "omitting_mean_in_reverse_source_drift_is_detectable": sp.trigsimp(
            D(D(primitive2))-k
        )==-1,
    }, {"scope":"SEPARATE_POTENTIAL_GRAPH_AND_ACTUAL_ROOT_NORM_CONTROL"}


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (SOURCE,))
