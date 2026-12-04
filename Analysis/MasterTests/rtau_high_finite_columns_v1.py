"""Outward bounds for the extra-order trace and auxiliary coefficients."""

import ast
from math import factorial
from pathlib import Path
import json

import mpmath as mp

from r4c1_prepared_operator_factory_v3 import prepare
from rtau_component_record_v1 import ROOT, run
from rtau_other_action_factory_v1 import build
from rtau_prepared_sobolev_caps_v2 import CENTRE, ROOT_DATA, cap, derivative, hi, lo, norm_square, upper_abs
from rtau_prepared_strong_rate_v1 import CAPS, force_gradient
from rtau_strong_projected_inverse_v1 import differentiate, trace_coefficients


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_HIGH_FINITE_COLUMNS_V1_SPEC_2026-12-04.md"
PARENT = OUT + "rtau_prepared_high_projected_cap_v1_20261204/receipt.json"


CANONICAL = "Analysis/MasterTests/test_01_r4c1_rtau_canonical_density_graph_v2.py"
CLOCK = "Analysis/MasterTests/test_01_r4c1_rtau_clock_density_v3.py"


def prepared_environment():
    mixed = prepare(order=4)
    jet, dual, algebra = (mixed[k] for k in ("J", "D", "j"))
    scope = dict(mp=mp, J=jet, D=dual, j=algebra, hm=mixed["hm"], beta=mp.mpf(2)/5)
    for rel, names in ((CLOCK, {"tensor", "lie", "lifted"}), (CANONICAL, {"geometry"})):
        tree = ast.parse((ROOT / rel).read_text())
        calculate_node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "calculate")
        functions = [n for n in calculate_node.body if isinstance(n, ast.FunctionDef) and n.name in names]
        assert {n.name for n in functions} == names
        exec(compile(ast.Module(body=functions, type_ignores=[]), rel, "exec"), scope)
    return dict(scope, env={"env": mixed, "lifted": scope["lifted"], "j": algebra})


def calculate():
    env = prepared_environment()
    jet, algebra = env["J"], env["j"]
    other, _ = build(env)
    iv = mp.iv
    source = json.loads((ROOT / ROOT_DATA).read_bytes())
    anchor = json.loads((ROOT / CENTRE).read_bytes())["results"][-1]
    spatial = json.loads((ROOT / CAPS).read_bytes())["details"]
    shift_caps = [iv.mpf(v) / spatial["cap_denominator"]
                  for v in spatial["shift_component_sup_derivative_caps_dyadic"]]
    error = iv.mpf(1139) / 10**8
    root_error = iv.mpf(mp.mpf(tuple(source["eta_binary"][1]))) / (
        1 - iv.mpf(mp.mpf(tuple(source["q_binary"][1])))
    )
    assert hi(root_error) < lo(error) and len(shift_caps) == 6
    rad = iv.mpf([-1, 1]) * error
    h, omega = (jet(iv.mpf(anchor[k]) + rad) for k in ("H", "omega"))
    step = 2 * iv.pi / 32
    cells = [jet.variable(iv.mpf([lo(i*step), hi((i+1)*step)])) for i in range(32)]
    profiles = [env["env"]["env"]["sc"]["profiles"](z) for z in cells]
    a_bar = jet(sum(p["scale"].c[0] for p in profiles) / 32)
    trace = {k: [mp.mpf(0)] * 3 for k in ("a0", "a1", "b_m", "alpha")}
    auxiliary = {k: iv.mpf(0) for k in ("H_a_H3", "G_a_H4", "V_inverse_H4")}
    negative_trace = positive_force = True
    column_data = {k: iv.mpf(0) for k in ("material_H3", "sine_H3", "source_gradient_H2", "rho_weight_H2", "A_H3")}

    for z, p in zip(cells, profiles):
        a = p["scale"]
        q = list(map(jet.cast, p["q"][:14]))
        dq = list(map(jet.cast, p["dz"][:14]))
        lam_t = h + p["lamdot"]
        velocity = [jet(0) for _ in range(14)]
        for i in (0, 3, 5):
            velocity[i] = 2 * lam_t*q[i]
        for i in range(3):
            velocity[6+i] = (p["vt"][i] - lam_t*p["vv"][i])/a
        velocity[9:13] = [p["ud"], omega+p["vd"], p["rd"], p["psd"]]
        shift, shift_z = [], []
        for row in source["parity_center_coefficients"]:
            center = sum((jet(row[2*n-2])*algebra.trig(n*z, True)
                          + jet(row[2*n-1])*algebra.trig(n*z)
                          for n in range(1, 17)), jet(0))
            d = [factorial(k)*center.c[k] + rad for k in range(3)]
            d += [iv.mpf([-hi(shift_caps[k]), hi(shift_caps[k])]) for k in (3, 4, 5)]
            shift.append(jet(coefficients=[d[k]/factorial(k) for k in range(5)]))
            shift_z.append(jet(coefficients=[d[k+1]/factorial(k) for k in range(5)]))
        row = q + velocity + dq + shift + shift_z
        (a2, a1, a0), normal, lapse, volume = trace_coefficients(env, other, row)
        jac = a/a_bar
        adapted_a2 = a2*jac**2
        expected = (-1/a_bar**2).c[0]
        leading = adapted_a2.c[0]
        negative_trace &= (
            lo(leading) <= hi(expected) and lo(expected) <= hi(leading) and hi(leading) < -0.5
        )
        material = [normal[i]*weight/(lapse*volume)
                    for i, weight in ((2, 1), (4, 1), (5, 1/jac))]
        proper = (velocity[12] - shift[2]*dq[12])/lapse
        _, force, fps, y_norm = force_gradient(env["env"]["env"], a, q[6:9], proper, dq[12])
        positive_force &= lo(y_norm) > 0
        for name, fields in (
            ("a0", [a0]), ("a1", [a1*jac+a2*differentiate(jac, jet)]),
            ("b_m", material), ("alpha", [-(proper*fps+force[1])*jac]),
        ):
            for k in range(3):
                trace[name][k] = max(trace[name][k], sum(upper_abs(f.c[0]) for f in fields))
                if k < 2:
                    fields = [derivative(f, jet)/jac for f in fields]
        # The original free r and v_c slots carry unit canonical weight.
        # The eliminated longitudinal metric slot carries the extra J^-1.
        for name, fields, order in (
            ("material_H3", material + [normal[i]/(lapse*volume) for i in (10, 11)], 3),
            ("sine_H3", [algebra.trig(3*z)], 3),
            ("source_gradient_H2", [dq[i]/jac for i in (10, 11)], 2),
            ("rho_weight_H2", [1/jac-1], 2),
            ("A_H3", [1/a**2, 1/a**2, 1/(2*a_bar**2)], 3),
        ):
            column_data[name] += norm_square(fields, order, jac, jet)/32
        v, V = a*a*a_bar, a*a/a_bar
        for name, field, order in (
            ("H_a_H3", v*q[13], 3),
            ("G_a_H4", V*dq[12]/jac, 4),
            ("V_inverse_H4", 1/V, 4),
        ):
            auxiliary[name] += norm_square([field], order, jac, jet)/32

    local = {k: [cap(iv.mpf(v)) for v in values] for k, values in trace.items()}
    aux = {k: cap(iv.sqrt(v)) for k, v in auxiliary.items()}
    col = {k: cap(iv.sqrt(v)) for k, v in column_data.items()}
    d = 2**24
    return {
        "higher_finite_column_source_factors": (
            0 < col["material_H3"] < 10*d and 0 < col["sine_H3"] < 40*d
            and 0 < col["source_gradient_H2"] < d/100
            and 0 <= col["rho_weight_H2"] < d/100 and 0 < col["A_H3"] < 2*d
        ),
        "negative_adapted_principal_term_and_positive_force_branch": negative_trace and positive_force,
        "trace_value_and_two_derivative_caps": all(
            0 <= value < 10*2**24 for values in local.values() for value in values
        ),
        "auxiliary_high_order_caps": (
            0 < aux["H_a_H3"] < 2**24 and 0 < aux["G_a_H4"] < 2**24
            and 0 < aux["V_inverse_H4"] < 2*2**24
        ),
    }, {
        "scope": "ACTUAL_PREPARED_TRACE_AND_AUXILIARY_COEFFICIENTS_ONLY",
        "local_sup_dyadic": local,
        "aux_sobolev_dyadic": aux,
        "denominator": 2**24,
        "higher_finite_column_input_caps_dyadic": col,
        "displaced_inverse": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        CAPS, ROOT_DATA, CENTRE,
        "Analysis/MasterTests/rtau_strong_projected_inverse_v1.py",
        CANONICAL, CLOCK,
        "Analysis/MasterTests/r4c1_prepared_operator_factory_v3.py",
        "Analysis/MasterTests/rtau_higher_inverse_coefficients_v2.py",
        "Analysis/MasterTests/rtau_other_action_factory_v1.py",
    ))
