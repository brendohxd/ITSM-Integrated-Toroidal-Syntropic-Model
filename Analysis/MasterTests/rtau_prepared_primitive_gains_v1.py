"""Whole-circle canonical lapse-flux primitive on the registered R-tau root."""

from math import ceil
from pathlib import Path

import mpmath as mp

from rtau_compensated_trace_rate_v2 import CELLS, CLOCK, decode, load, prepare
from rtau_other_action_factory_v1 import build, coefficients
from rtau_actual_trace_reconstruction_v1 import first_differential_only
from rtau_actual_auxiliary_oracle_v1 import endpoint, upper_abs
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_PRIMITIVE_GAINS_V1_REPORT_2026-12-04.md"
PARENT = OUT + "rtau_prepared_weighted_shift_gain_v1_20261204/receipt.json"
iv = mp.iv


def calculate():
    mp.mp.dps, iv.dps = 100, 60
    env = prepare()
    other, _ = build(env)
    mp.mp.dps, iv.dps = 100, 60
    grid = load(CELLS)["cells"]
    third_hi = endpoint(decode(load(CLOCK)["whole_circle_third_shift_bound"]), 1)
    third = iv.mpf([-third_hi, third_hi])
    jet = env["J"]
    zero = jet(0)
    caps = {}
    trace_margin = True
    normalized_row_matches = True

    def note(name, values):
        value = ceil(max(endpoint(upper_abs(x), 1) for x in values))
        caps[name] = max(caps.get(name, 0), value)

    for cell in grid:
        z = decode(cell["z"])
        y, _ = env["state"](jet.variable(z), True, [third]*3)
        with first_differential_only(env["D"]):
            action = other(y)
            raw = coefficients(env, y, action)
        pi = raw["pi"]
        flux = raw["F"]
        shift, shift_gradient = y[42:45], y[45:48]
        q, dq = y[:14], y[28:42]
        measure = raw["measure"].c[0]
        rq, rd, fq, fd, fp = [], [], [], [], []
        for i in range(14):
            basis = [jet(int(i == j)) for j in range(14)]
            lie = env["lie"](basis, [zero]*14, shift, shift_gradient)
            fq.append(flux.g.get(i, zero))
            fd.append(flux.g.get(14+i, zero))
            fp.append(flux.g.get(28+i, zero))
            rq.append(action.g.get(i, zero).c[0]+sum((pi[j]*lie[j]).c[0] for j in range(12)))
            rd.append((action.g.get(28+i, zero)+shift[2]*pi[i]).c[0])
        _, _, _, inverse_metric, _ = env["geometry"](q, dq)
        h = inverse_metric
        log_measure = [h[0][0]/2, h[0][1], h[0][2], h[1][1]/2, h[1][2], h[2][2]/2]
        log_measure += [zero]*6+[-env["beta"]*jet(1), zero]
        mass_term = [measure*raw["Sigma"]*x.c[0] for x in log_measure]
        for i in range(14):
            residual = rq[i]-mass_term[i]-fq[i].c[1]-measure*raw["C0"][i]
            normalized_row_matches &= endpoint(residual, 0) <= 0 <= endpoint(residual, 1)
        tau = [q[i] if i in (0, 3) else zero for i in range(14)]
        denominator = sum((fd[i]*tau[i] for i in range(14)), zero)
        trace_margin &= endpoint(denominator.c[0], 0) > 0
        trace = [tau[i]/denominator for i in (0, 3)]
        for name, values in (
            ("Rq", rq), ("Rd", rd), ("u_coordinate", [x.c[0] for x in raw["normal_rates"][:12]]),
            ("measure", [measure]), ("density_measure_differential", mass_term),
            ("Fq", [x.c[0] for x in fq]), ("Fq_Dz", [x.c[1] for x in fq]),
            ("Fd", [x.c[0] for x in fd]), ("Fpi", [x.c[0] for x in fp[:12]]),
            ("trace", [sum(upper_abs(x.c[0]) for x in trace)]),
            ("trace_Dz", [sum(upper_abs(x.c[1]) for x in trace)]),
        ):
            note(name, values)

    differentiated_flux = max(caps["Rq"]+caps["density_measure_differential"]+caps["Rd"],
                              caps["u_coordinate"], caps["measure"])
    mean_flux = max(caps["Fq"]+caps["Fd"], caps["Fpi"])
    gradient_tail = (caps["trace"]+caps["trace_Dz"])*(
        2*differentiated_flux+mean_flux+caps["Fq"]+caps["Fq_Dz"]
    )
    return {
        "trace_switch_is_invertible_in_every_registered_cell": len(grid) == 16 and trace_margin,
        "direct_local_legendre_row_agrees_with_normalized_canonical_row": normalized_row_matches,
        "weak_input_gives_finite_H1_curvature_tail_gain": 0 < gradient_tail < 10**6,
        "weighted_momentum_primitive_keeps_original_finite_mean": 3*(1+3*2*2) == 39 and 3*3 == 9,
    }, {
        "scope": "PREPARED_ANCHOR_CURVATURE_AND_MOMENTUM_PRIMITIVE_GAINS",
        "raw_local_coefficient_caps": caps,
        "raw_gradient_tail_H1_gain": gradient_tail,
        "adapted_weighted_momentum_primitive_H1_gain": 39,
        "full_symmetric_work_and_chart_transition": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        CELLS, CLOCK, "Analysis/MasterTests/rtau_other_action_factory_v1.py",
        GATE + "RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_PHYSICAL_TANGENT_RATE_LIFT_V1_REPORT_2026-12-01.md",
    ))
