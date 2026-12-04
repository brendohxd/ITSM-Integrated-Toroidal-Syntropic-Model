"""Enclose the prepared ordinary action rate one Sobolev order higher."""

import json
from math import factorial
from pathlib import Path

import mpmath as mp

from r4c1_prepared_operator_factory_v3 import prepare
from rtau_actual_trace_reconstruction_v1 import first_differential_only
from rtau_component_record_v1 import ROOT, run
from rtau_prepared_sobolev_caps_v2 import (
    CENTRE, DYADIC, ORDER, ROOT_DATA, cap, derivative, gradients, hi, lo,
    norm_square, upper_abs,
)
from rtau_prepared_strong_rate_v1 import CAPS, POWERS, gauge_velocity


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_ORDINARY_EXTRA_ORDER_V1_SPEC_2026-12-04.md"
PARENT = OUT + "rtau_prepared_strong_rate_audit_v3_20261130/receipt.json"


def calculate():
    assert ORDER == 4
    iv = mp.iv
    env = prepare(order=ORDER)
    jet, algebra = env["J"], env["j"]
    root = json.loads((ROOT / ROOT_DATA).read_bytes())
    anchor = json.loads((ROOT / CENTRE).read_bytes())["results"][-1]
    caps = json.loads((ROOT / CAPS).read_bytes())["details"]
    shift_caps = [iv.mpf(v) / caps["cap_denominator"]
                  for v in caps["shift_component_sup_derivative_caps_dyadic"]]
    assert len(shift_caps) == 6
    radius = iv.mpf([-1, 1]) * iv.mpf(1139) / 10**8
    root_error = iv.mpf(mp.mpf(tuple(root["eta_binary"][1]))) / (
        1 - iv.mpf(mp.mpf(tuple(root["q_binary"][1])))
    )
    assert hi(root_error) < lo(iv.mpf(1139) / 10**8)
    h_rate = jet(iv.mpf(anchor["H"]) + radius)
    omega = jet(iv.mpf(anchor["omega"]) + radius)
    count = 32
    step = 2 * iv.pi / count
    cells = [jet.variable(iv.mpf([lo(i * step), hi((i + 1) * step)])) for i in range(count)]
    profiles = [env["sc"]["profiles"](z) for z in cells]
    a_bar = sum(p["scale"].c[0] for p in profiles) / count
    cosine_mean = sum((p["scale"] * algebra.trig(2 * z, True)).c[0]
                      for z, p in zip(cells, profiles)) / (count * a_bar)
    cosine_rate = jet(cosine_mean) / 31000
    w_bound = hi(count * step * iv.exp(iv.mpf(2) / 13000)
                 * (1 + iv.mpf(upper_abs(cosine_mean))) / 31000)
    w_box = iv.mpf([-w_bound, w_bound])
    sums = {name: iv.mpf(0) for name in ("q_H4", "pi_H3", "raw_flux_H3_in_x_measure")}
    trace_compatible = True

    for z, p in zip(cells, profiles):
        q = list(map(jet.cast, p["q"][:14]))
        dq = list(map(jet.cast, p["dz"][:14]))
        a = p["scale"]
        lam_t = h_rate + p["lamdot"]
        lam_z = -algebra.trig(z) / 13000
        velocity = [jet(0) for _ in range(14)]
        for i in (0, 3, 5):
            velocity[i] = 2 * lam_t * q[i]
        for i in range(3):
            velocity[6 + i] = (p["vt"][i] - lam_t * p["vv"][i]) / a
        velocity[9:13] = [p["ud"], omega + p["vd"], p["rd"], p["psd"]]
        shift, shift_z = [], []
        for row in root["parity_center_coefficients"]:
            profile = sum((jet(row[2*n-2]) * algebra.trig(n*z, True)
                           + jet(row[2*n-1]) * algebra.trig(n*z)
                           for n in range(1, 17)), jet(0))
            d = [factorial(k) * profile.c[k] + radius for k in range(3)]
            d.extend(iv.mpf([-hi(shift_caps[k]), hi(shift_caps[k])]) for k in (3, 4, 5))
            shift.append(jet(coefficients=[d[k] / factorial(k) for k in range(5)]))
            shift_z.append(jet(coefficients=[d[k+1] / factorial(k) for k in range(5)]))
        with first_differential_only(env["D"]):
            raw, _ = gradients(env, q + velocity + dq + shift + shift_z, set(range(42)))
        zero = jet(0)
        momentum = [raw.get(14 + i, zero) for i in range(12)]
        flux = [raw.get(28 + i, zero) for i in range(12)]
        pi_t = [raw.get(i, zero) - derivative(flux[i], jet) for i in range(12)]
        jac = a / jet(a_bar)
        forcing = p["lamdot"] - cosine_rate
        w = gauge_velocity(jet, forcing, lam_z, w_box)
        dw = forcing - lam_z * w
        q_rate = [jac**power * (velocity[i] - w*dq[i] + power*dw*q[i])
                  for i, power in enumerate(POWERS[:12])]
        q_rate[5] = 2 * jet(a_bar)**2 * (h_rate + cosine_rate)
        pi_rate = [
            jac**(-1-power) * (pi_t[i] - w*derivative(momentum[i], jet)
                              + (-1-power)*dw*momentum[i])
            for i, power in enumerate(POWERS[:12])
        ]
        trace_compatible &= q_rate[0] == q_rate[3] and q_rate[1] == zero
        for name, fields, order in (
            ("q_H4", q_rate, 4),
            ("pi_H3", pi_rate, 3),
            ("raw_flux_H3_in_x_measure", flux, 3),
        ):
            sums[name] += norm_square(fields, order, jac, jet) / count

    result = {name: cap(iv.sqrt(total)) for name, total in sums.items()}
    return {
        "original_32_cells_positive_jacobian_and_periodic_gauge": (
            len(cells) == 32 and lo(a_bar) > 0 and w_bound < mp.mpf(1)/1000
        ),
        "prepared_trace_symmetry_and_all_ordinary_slots_retained": trace_compatible,
        "outward_extra_order_rate_and_flux_caps_finite": (
            all(0 < value < 10**8 * DYADIC for value in result.values())
        ),
    }, {
        "scope": "EXACT_PREPARED_ORDINARY_ANCHOR_EXTRA_ORDER",
        "caps_numerators": result,
        "cap_denominator": DYADIC,
        "displaced_predictor_strong_defect_and_chart_renewal": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        CAPS, ROOT_DATA, CENTRE,
        "Analysis/MasterTests/rtau_prepared_strong_rate_v1.py",
        GATE + "RES001_RTAU_STRONG_CHART_RATE_GAP_V1_REPORT_2026-12-04.md",
    ))
