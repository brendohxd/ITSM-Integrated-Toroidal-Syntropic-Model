"""Enclose static high-order coefficients for the prepared nonlinear chart."""
import json
from math import factorial
from pathlib import Path

import mpmath as mp

from r4c1_prepared_operator_factory_v3 import SOURCE
from rtau_actual_trace_reconstruction_v1 import first_differential_only
from rtau_component_record_v1 import ROOT, run
from rtau_prepared_extra_rate_v1 import FACTORY, derivative, force_gradient, norm_square, prepare_high
from rtau_prepared_sobolev_caps_v2 import (
    CENTRE, DYADIC, ROOT_DATA, cap, gradients, hi, lo, upper_abs,
)


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUTPUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_HIGH_STATIC_V1_SPEC_2026-12-04.md"
PARENT = OUTPUT + "rtau_prepared_extra_rate_v1_20261204/receipt.json"
CAPS = OUTPUT + "rtau_prepared_sobolev_caps_v2_20261130/receipt.json"
POWERS = (0, 0, -1, 0, -1, -2, 0, 0, 1, 0, 0, 0, 0)


def calculate():
    iv = mp.iv
    env = prepare_high()
    jet, algebra = env["J"], env["j"]
    ordinary = json.loads((ROOT / ROOT_DATA).read_bytes())
    caps = json.loads((ROOT / CAPS).read_bytes())["details"]
    centre = json.loads((ROOT / CENTRE).read_bytes())["results"][-1]
    radius = iv.mpf([-1, 1])*iv.mpf(1139)/10**8
    shift_caps = [iv.mpf(value)/caps["cap_denominator"]
                  for value in caps["shift_component_sup_derivative_caps_dyadic"]]
    h, omega = [jet(iv.mpf(centre[k])+radius) for k in ("H", "omega")]
    step = 2*iv.pi/32
    cells = [jet.variable(iv.mpf([lo(i*step), hi((i+1)*step)])) for i in range(32)]
    profiles = [env["sc"]["profiles"](z) for z in cells]
    a_bar = jet(sum(p["scale"].c[0] for p in profiles)/32)
    beta = jet(iv.mpf(2)/5)
    sums = {}
    positive_force = True
    for z, profile in zip(cells, profiles):
        q = list(map(jet.cast, profile["q"][:14]))
        dq = list(map(jet.cast, profile["dz"][:14]))
        scale = profile["scale"]
        lam_t = h + profile["lamdot"]
        lam_z = -algebra.trig(z)/13000
        velocity = [jet(0) for _ in range(14)]
        for i in (0, 3, 5):
            velocity[i] = 2*lam_t*q[i]
        for i in range(3):
            velocity[6+i] = (profile["vt"][i]-lam_t*profile["vv"][i])/scale
        velocity[9:13] = [profile["ud"], omega+profile["vd"], profile["rd"], profile["psd"]]
        shift, shift_z = [], []
        for row in ordinary["parity_center_coefficients"]:
            center = sum((jet(row[2*n-2])*algebra.trig(n*z, True)
                          + jet(row[2*n-1])*algebra.trig(n*z)
                          for n in range(1, 17)), jet(0))
            d = [factorial(k)*center.c[k]+radius for k in range(3)]
            d += [iv.mpf([-hi(shift_caps[k]), hi(shift_caps[k])]) for k in (3, 4, 5)]
            # The highest shift coefficient is not used by any exported
            # momentum or density derivative in this spatial calculation.
            shift.append(jet(coefficients=[d[k]/factorial(k) for k in range(6)]))
            shift_z.append(jet(coefficients=[d[k+1]/factorial(k+1) for k in range(5)] + [iv.mpf(0)]))
        with first_differential_only(env["D"]):
            raw, lapse = gradients(env, q+velocity+dq+shift+shift_z, set(range(14, 27)) | {48, 49})
        jac = scale/a_bar
        pi0 = [raw.get(14+i, jet(0)) for i in range(13)]
        adapted_q = [jac**power*q[i] for i, power in enumerate(POWERS[:12])]
        adapted_pi = [jac**(-1-power)*pi0[i] for i, power in enumerate(POWERS)]
        proper = (velocity[12]-shift[2]*dq[12])/lapse
        force, partials, fps, force_gap = force_gradient(env, scale, q[6:9], proper, dq[12])
        positive_force &= lo(force_gap) > 0
        energy = proper*partials[0]-force
        rho = (raw[48]-derivative(raw[49], jet))/profile["volume"]
        sigma = rho + energy + jet(iv.mpf(5)/22)*q[13]**2
        # The anchored reference dictionary uses the fixed coefficient
        # and coordinate normalization from the prepared-rate owner.
        curvature = (lam_t-shift[2]*lam_z+shift_z[2])/lapse
        c = curvature*dq[12]/profile["volume"]
        alpha = -(proper*fps+partials[1])
        for name, fields, order in (
            ("ordinary_q_H4", adapted_q, 4),
            ("ordinary_pi_H3", adapted_pi[:12], 3),
            ("clock_q_H5", [q[12]], 5),
            ("clock_pi_H4", [adapted_pi[12]], 4),
            ("auxiliary_H4", [q[13]], 4),
            ("other_action_density_H3", [sigma], 3),
            ("anchored_c_H3", [c], 3),
            ("anchored_alpha_H3", [alpha], 3),
            ("inverse_jacobian_H4", [1/jac], 4),
        ):
            sums[name] = sums.get(name, iv.mpf(0))+norm_square(fields, order, jac, jet)/32

    bounds = {name: cap(iv.sqrt(total)) for name, total in sums.items()}
    return {
        "actual_anchor_and_positive_force_branch": lo(a_bar.c[0]) > 0 and positive_force,
        "higher_static_group_and_reference_coefficients_bounded": (
            len(bounds) == 9 and all(0 < bound < 10**4*DYADIC for bound in bounds.values())
        ),
    }, {
        "scope": "ACTUAL_PREPARED_STATIC_STRONG_GROUPS_ONLY",
        "static_caps_numerators": bounds,
        "denominator": DYADIC,
        "high_nonlinear_Hessian_on_joint_ball": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        CAPS, ROOT_DATA, CENTRE, FACTORY, SOURCE,
        "Analysis/MasterTests/rtau_prepared_extra_rate_v1.py",
        GATE + "RES001_RTAU_PREPARED_EXTRA_RATE_V1_REPORT_2026-12-04.md",
    ))
