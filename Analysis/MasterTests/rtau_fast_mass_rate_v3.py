"""Canonical momentum sensitivity of the actual prepared force Legendre mass."""
from pathlib import Path

import sympy as sp

from rtau_component_record_v1 import ROOT, run
from rtau_material_shift_domain_v1 import (
    CELLS, decode, dot, hi, iv, lo, mp, prepare, rational, read,
)


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
BASE = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_FAST_MASS_RATE_V1_SPEC_2026-11-29.md"
REPORT = GATE + "RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_REPORT_2026-11-28.md"
PARENT = BASE + "rtau_frozen_fast_graph_energy_audit_v1_20261128/receipt.json"


def evaluate(env, cell):
    J = env["J"]
    y, _ = env["state"](J.variable(decode(cell["z"])), True, [0, 0, 0])
    q, rates, gradients = y[:14], y[14:28], y[28:42]
    N, volume, gamma, inv, _ = env["geometry"](q, gradients)
    q, N, volume, gamma = [item.c[0] for item in q], N.c[0], volume.c[0], gamma.c[0]
    V = q[6:9]
    h = [[q[0], q[1], q[2]], [q[1], q[3], q[4]], [q[2], q[4], q[5]]]
    grad = gradients[12].c[0]
    material = rates[12].c[0] - y[44].c[0] * grad
    proper = material / N
    G = [
        proper * V[i] + grad * (inv[i][2].c[0] + V[i] * V[2] / (gamma + 1))
        for i in range(3)
    ]
    hG, hV = [dot(row, G) for row in h], [dot(row, V) for row in h]
    metric_min = min(
        lo(h[i][i] - sum((abs(h[i][k]) for k in range(3) if k != i), iv.mpf(0)))
        for i in range(3)
    )
    assert metric_min > 0
    euclidean_norm_squared = sum((component**2 for component in G), iv.mpf(0))
    direct_Y = dot(G, hG)
    comparison = iv.mpf(metric_min) * euclidean_norm_squared
    Y = iv.mpf([max(lo(direct_Y), lo(comparison)), hi(direct_Y)])
    assert lo(Y) > 0
    j, c = dot(V, hG), dot(V, hV)
    parameters = env["env"]["env"]["exact"]
    K, A, b = (rational(int(parameters[name].p), int(parameters[name].q))
               for name in ("K_Q", "A", "b"))
    mass = (volume / N) * (K * gamma**2 - 3 * A * (c * iv.sqrt(Y) + j**2 / iv.sqrt(Y)))
    assert lo(mass) > 0
    fppp = -3 * A * j * (3 * c * Y - j**2) / (Y * iv.sqrt(Y))
    sensitivity = -(volume / N**2) * fppp / mass**3
    rate_coefficient = sensitivity * b * N * volume * inv[2][2].c[0]
    return sensitivity, rate_coefficient


def outward(value):
    scale = 10**18
    return [str(mp.floor(lo(value) * scale) / scale),
            str(mp.ceil(hi(value) * scale) / scale)]


def calculate():
    mp.mp.dps, iv.dps = 105, 62
    p, c, B, C, A = sp.symbols("p c B C A", real=True)
    Y, j = c * p**2 + 2 * B * p + C, c * p + B
    fppp = -3 * A * j * (3 * c * Y - j**2) / Y**sp.Rational(3, 2)
    exact = sp.simplify(sp.diff(-A * Y**sp.Rational(3, 2), p, 3) - fppp) == 0
    env = prepare()
    results = [evaluate(env, cell) for cell in read(CELLS)["cells"]]
    labels = ["positive" if lo(rate) > 0 else "negative" if hi(rate) < 0 else "contains_zero"
              for _, rate in results]
    counts = {name: labels.count(name) for name in ("positive", "negative", "contains_zero")}
    return {
        "exact_norm_cubed_third_force_derivative": exact,
        "all_sixteen_prepared_root_cells_evaluated_on_regular_branch": len(results) == 16,
        "canonical_momentum_dependence_resolved_nonzero_on_some_cells": counts["contains_zero"] < 16,
        "raw_mass_rate_coefficient_has_matching_sign": all(
            (label != "positive" or lo(sensitivity) > 0)
            and (label != "negative" or hi(sensitivity) < 0)
            for label, (sensitivity, _) in zip(labels, results)
        ),
    }, {
        "raw_mass_rate_D2Z_coefficient_signs": counts,
        "cells": [
            {"cell": i, "inverse_mass_momentum_sensitivity": outward(sensitivity),
             "D2Z_coefficient": outward(rate), "sign": label}
            for i, ((sensitivity, rate), label) in enumerate(zip(results, labels))
        ],
        "constraints_and_coupled_cancellation": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        REPORT, CELLS, "Analysis/MasterTests/rtau_fast_mass_rate_v1.py",
        "Analysis/MasterTests/rtau_fast_mass_rate_v2.py",
        BASE + "rtau_fast_mass_rate_v2_20261129/receipt.json",
    ))
