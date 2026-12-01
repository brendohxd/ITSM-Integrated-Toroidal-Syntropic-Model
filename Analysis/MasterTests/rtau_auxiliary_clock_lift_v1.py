"""Bound the auxiliary clock lift on the actual prepared compatible image."""
from fractions import Fraction
from pathlib import Path
import json

import sympy as sp

from rtau_component_record_v1 import ROOT, run
from rtau_material_shift_domain_v1 import CELLS, decode, dot, iv, lo, mp, prepare, rational, read, sup
from rtau_reciprocal_mixed_core_v1 import mpf_exact


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_AUXILIARY_CLOCK_LIFT_V1_SPEC_2026-11-29.md"
PARENT = BASE + "rtau_reciprocal_mixed_core_audit_v1_20261129/receipt.json"
COORD = BASE + "rtau_strong_force_coordinate_v3_20261104/receipt.json"
MASS = BASE + "rtau_mixed_principal_assembly_v1_20261104/receipt.json"
SOURCES = (
    COORD, MASS, CELLS,
    GATE + "RES001_RTAU_RECIPROCAL_MIXED_CORE_V1_REPORT_2026-11-29.md",
    GATE + "RES001_RTAU_ACTUAL_FORCE_PAIR_V2_REPORT_2026-11-05.md",
)


def actual_coefficients():
    mp.mp.dps, iv.dps = 105, 62
    env = prepare()
    J = env["J"]
    par = env["env"]["env"]["exact"]
    K, A, beta = (
        J(rational(int(par[name].p), int(par[name].q))) for name in ("K_Q", "A", "beta")
    )
    cells = read(CELLS)["cells"]
    maxima = [mp.mpf(0)] * 4
    for cell in cells:
        y, _ = env["state"](J.variable(decode(cell["z"])), True, [0, 0, 0])
        q, rates, grad = y[:14], y[14:28], y[28:42]
        N, _, gamma, inv, _ = env["geometry"](q, grad)
        # This positive-metric certificate uses the prepared conformal slice.
        material = rates[12]-y[44]*grad[12]
        proper = material/N
        V = q[6:9]
        rest_s = [inv[i][2]+V[i]*V[2]/(gamma+1) for i in range(3)]
        rest = [proper*v+grad[12]*s for v,s in zip(V,rest_s)]
        Y = q[0]*sum((component**2 for component in rest), J(0))
        assert lo(Y.c[0]) > 0
        root = Y**mp.mpf("0.5")
        jp, js = q[0]*dot(V, rest), q[0]*dot(rest_s, rest)
        vv = q[0]*sum((component**2 for component in V), J(0))
        Fpp = K*gamma**2-3*A*(vv*root+jp**2/root)
        Fps = K*gamma*V[2]-3*A*(gamma*V[2]*root+jp*js/root)
        assert lo(Fpp.c[0]) > 0
        speed, lapse = y[44]-N*Fps/Fpp, -beta*material
        values = [sup(x) for x in (speed.c[0], speed.c[1], lapse.c[0], lapse.c[1])]
        maxima = [max(old,new) for old,new in zip(maxima, values)]
    return len(cells), maxima


def calculate():
    cells, maxima = actual_coefficients()
    ceilings = [Fraction(x) for x in ("0.001962", "0.003393", "0.080010", "0.00002711")]
    row = json.loads((ROOT / COORD).read_bytes())["constants_binary"]["force_H2_inverse"][2]
    xi_gain = mpf_exact(row[1])
    a_min = mpf_exact(json.loads((ROOT / MASS).read_bytes())["values_binary"]["force_inverse_mass"][0])
    # Analytic prepared geometry with lambda=cos(z)/13000.
    v_range = Fraction(3, 13000)
    v_hi, v_lo, nu = 1/(1-v_range), 1-v_range, 1-Fraction(1,13000)
    G_bound = Fraction(3,2)*(v_hi+2*v_hi*v_range)*(Fraction(3,2)+(v_hi-v_lo)/v_lo)/nu
    L_bound = (1+Fraction(1,13000))/(1-Fraction(2,13000))
    map_bound = (1+3*2)*(ceilings[0]+ceilings[1])+ceilings[2]+ceilings[3]
    inverse_factor = map_bound*xi_gain/a_min
    z = sp.Symbol("z", real=True)
    b,c,k,ell,chi = (sp.Function(name)(z) for name in ("b","c","kap","ell","chi"))
    D = lambda value: sp.diff(value,z)
    L = lambda value: -k*D(D(value))-ell*D(value)
    comm = L(b*D(chi))-b*D(L(chi))
    weak = (b*D(k)-k*D(b))*D(D(chi))+D(-k*D(b)*D(chi))
    weak += ((D(k)-ell)*D(b)+b*D(ell))*D(chi)
    return {
        "actual_spatial_advection_and_lapse_bounds_on_all_16_cells": cells == 16 and all(
            value < lo(rational(ceiling.numerator,ceiling.denominator))
            for value,ceiling in zip(maxima,ceilings)
        ),
        "exact_weak_auxiliary_commutator_preserves_velocity_gradient": sp.expand(comm-weak) == 0,
        "clock_lapse_term_includes_its_full_spatial_divergence": (
            sp.expand(L(c*chi)).coeff(D(D(c))) == -k*chi
        ),
        "prepared_weighted_Green_Hminus1_to_H1_bound": G_bound < 3,
        "prepared_L_H2_to_L2_bound": L_bound < 2,
        "compatible_clock_potential_change_has_small_inverse_factor": (
            a_min > 0 and xi_gain < Fraction("0.010016") and inverse_factor < Fraction("0.004")
        ),
    }, {
        "scope":"ACTUAL_PREPARED_COMPATIBLE_CLOCK_LIFT_AND_SUPPLIED_BOUND",
        "coefficients_strict_upper":["0.001962","0.003393","0.080010","0.00002711"],
        "compatible_inverse_factor_strict_upper":"0.004",
        "remaining_metric_constraint_terms_and_persistence":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, SOURCES)
