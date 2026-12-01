"""Outward local trace jets and a quantitative strong projected inverse."""
from fractions import Fraction as Q
import json
from pathlib import Path

import mpmath as mp

from r4c1_canonical_density_factory_v1 import prepare
from rtau_actual_trace_reconstruction_v1 import first_differential_only
from rtau_component_record_v1 import ROOT, run
from rtau_other_action_factory_v1 import build
from rtau_prepared_sobolev_caps_v2 import cap, hi, lo, upper_abs
from rtau_prepared_strong_rate_v1 import force_gradient


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_STRONG_PROJECTED_INVERSE_V1_SPEC_2026-11-30.md"
PARENT = OUT + "rtau_compatible_inverse_neighborhood_audit_v1_20261130/receipt.json"
SPATIAL = OUT + "rtau_prepared_sobolev_caps_v2_20261130/receipt.json"
WEAK = OUT + "rtau_compatible_inverse_neighborhood_v1_20261130/receipt.json"
SCALE = 2**24


def differentiate(field, jet):
    coefficients = field.c
    return jet(coefficients=[k*coefficients[k] for k in range(1, len(coefficients))]+[mp.iv.mpf(0)])


def trace_coefficients(env, other, y):
    jet, dual = env["J"], env["D"]
    zero = jet(0)
    q, velocity, d, shift, shift_z = y[:14], y[14:28], y[28:42], y[42:45], y[45:48]
    tau = [q[k] if k in (0, 3) else zero for k in range(14)]
    dtau = [d[k] if k in (0, 3) else zero for k in range(14)]
    with first_differential_only(dual):
        action = other(y)
        pi = [action.g.get(14+k, zero) for k in range(12)]
        field, gradient = dual.var(zero, 0), dual.var(zero, 1)
        probe_q = [dual(value)+field*t for value, t in zip(q, tau)]
        probe_d = [dual(value)+field*dt+gradient*t for value, dt, t in zip(d, dtau, tau)]
        lapse, volume, gamma, inverse, flux = env["geometry"](probe_q, probe_d)
        mp2 = env["env"]["env"]["exact"]["MP2"]
        scale = jet(mp.iv.mpf(int(mp2.p))/int(mp2.q))
        improvement = (lapse*gamma*sum(inverse[i][2]*pi[6+i] for i in range(3))
                       -lapse*scale*flux/2)

    measure = (lapse*volume).c
    lien = env["lie"](q, d, shift, shift_z)
    normal = [v-l for v, l in zip(velocity, lien)]
    sigma = (action.c-sum(pi[i]*normal[i] for i in range(12))
             -differentiate(improvement.c, jet))/measure
    lie_tau = env["lie"](tau, dtau, shift, shift_z)
    bf = improvement.g.get(0, zero)
    bd = improvement.g.get(1, zero)
    local = sum(action.g.get(k, zero)*tau[k]+action.g.get(28+k, zero)*dtau[k]
                +pi[k]*lie_tau[k] for k in range(12))
    slope = sum((action.g.get(28+k, zero)+shift[2]*pi[k])*tau[k] for k in range(12))
    a0 = (local-differentiate(bf, jet))/measure-sigma
    a1 = (slope-bf-differentiate(bd, jet))/measure
    a2 = -bd/measure
    return (a2, a1, a0), normal, lapse.c, volume.c


def strong_majorant(weak_inverse):
    # L2 trace recovery: (a1,a0,b,alpha) <= (2,10,4,1).
    # The two momentum projection bounds are 5 (L2) and 9 (H1).
    m_l2 = 2*(5+9+3)+17
    m_h1 = 3*(5+9+3)+2*32
    f2_from_weak = 2+2*(2+10+4*5*m_l2+1)
    f3_from_f2 = 2+4*(2*2)
    f3_from_weak = 4*(2*10+2*4*9*m_h1+2*1)
    f3_cap = 2*f3_from_f2+4+weak_inverse*(f3_from_f2*f2_from_weak+f3_from_weak)
    # H3 algebra cap 32, H2 cap 16 and primitive recovery cap 2.
    aux_from_f3 = 2*16*Q(1,20)+32*Q(1,20)
    chi_cap = 2*32*2*3*(2+aux_from_f3*f3_cap)
    return f2_from_weak, f3_cap, chi_cap, f3_cap+chi_cap


def calculate():
    env = prepare()
    other, _ = build(env)
    jet = env["J"]
    iv = mp.iv
    spatial = json.loads((ROOT/SPATIAL).read_bytes())["details"]
    third = iv.mpf(spatial["shift_component_sup_derivative_caps_dyadic"][3])/spatial["cap_denominator"]
    step = 2*iv.pi/32
    coords = [jet.variable(iv.mpf([lo(i*step), hi((i+1)*step)])) for i in range(32)]
    states = [env["state"](z, True, [iv.mpf([-hi(third), hi(third)])]*3)[0] for z in coords]
    scales = [row[0]**mp.mpf("0.5") for row in states]
    mean_a = jet(sum(entry.c[0] for entry in scales)/32)
    limits = {name: [mp.mpf(0), mp.mpf(0)] for name in ("a0", "a1", "b_m", "alpha")}
    principal = True
    force_positive = True
    for row, a in zip(states, scales):
        (a2, a1, a0), normal, lapse, volume = trace_coefficients(env, other, row)
        jac = a/mean_a
        d_jac = differentiate(jac, jet)
        # D_z^2 f = J^2 D_x^2 f + (D_z J)D_x f.
        adapted_a1 = a1*jac+a2*d_jac
        adapted_a2 = a2*jac**2
        expected = -1/mean_a**2
        overlap = (lo(adapted_a2.c[0]) <= hi(expected.c[0])
                   and lo(expected.c[0]) <= hi(adapted_a2.c[0]))
        principal = principal and overlap and hi(adapted_a2.c[0]) < -mp.mpf("0.5")

        material = [normal[i]*weight/(lapse*volume) for i, weight in ((2,1),(4,1),(5,1/jac))]
        p = (row[26]-row[44]*row[40])/lapse
        _, force, fps, y_norm = force_gradient(env["env"]["env"], a, row[6:9], p, row[40])
        alpha = -(p*fps+force[1])*jac
        force_positive = force_positive and lo(y_norm)>0
        for name, group in (("a0", [a0]), ("a1", [adapted_a1]), ("b_m", material), ("alpha", [alpha])):
            found = [sum(upper_abs(v.c[0]) for v in group),
                     sum(upper_abs(v.c[1]/jac.c[0]) for v in group)]
            limits[name] = list(map(max, zip(limits[name], found)))

    weak = json.loads((ROOT/WEAK).read_bytes())["details"]["moving_projected_weak_inverse_upper"]
    f2, f3, chi, bound = strong_majorant(weak)
    factors = Q(101,100)
    product_l2 = factors+3*factors**3
    product_h1 = 2*factors+2*factors*3*factors**2
    aux = {name: Q(value, spatial["cap_denominator"])
           for name,value in spatial["whole_circle_norm_caps_dyadic"].items()}
    slot_dyadic = {name: [cap(iv.mpf(value)) for value in values] for name,values in limits.items()}
    expected_caps = {"a0":10, "a1":2, "b_m":4, "alpha":1}
    return {
        "all_32_actual_root_cells_have_negative_trace_and_positive_force": len(states)==32 and principal and force_positive,
        "actual_adapted_weighted_trace_coefficients_satisfy_strong_caps": all(
            max(values) < expected_caps[name]*SCALE for name,values in slot_dyadic.items()),
        "other_prepared_strong_caps_follow_from_original_profile_and_spatial_norms": (
            16*2*aux["auxiliary_Z_H3"]<Q(1,20)
            and 32*2*aux["clock_q_H4"]<Q(1,20)
            and 2*4*(1+2)<32 and 2*aux["ordinary_pi_H2"]<4
        ),
        "momentum_projection_caps_preserve_the_fixed_weighted_normalization": product_l2<5 and product_h1<9,
        "two_trace_recoveries_and_periodic_stiffness_inverse_fit_the_strong_cap": (
            weak == 215 and f2==2068 and f3>0 and chi>0 and bound<20000000000
        ),
    }, {
        "scope": "ACTUAL_PREPARED_AND_CONDITIONAL_MOVING_STRONG_PROJECTED_INVERSE",
        "adapted_local_value_and_first_derivative_caps_numerators": slot_dyadic,
        "cap_denominator": SCALE,
        "trace_H3_inverse_cap": str(f3),
        "auxiliary_H4_inverse_cap": str(chi),
        "strong_projected_inverse_cap": str(bound),
        "fixed_complement_strong_radius": "OPEN",
        "numerical_duration": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        SPATIAL, WEAK,
        GATE + "RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md",
        "Analysis/MasterTests/r4c1_canonical_density_factory_v1.py",
        "Analysis/MasterTests/rtau_other_action_factory_v1.py",
    ))
