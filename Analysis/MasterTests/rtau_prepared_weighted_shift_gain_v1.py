"""Prepared material-rate input caps and the original weighted gauge gain."""

from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as sp

from rtau_a_column_reverse_v1 import MIXED, inverse_columns, read
from rtau_compensated_trace_rate_v2 import decode, interval_inverse
from rtau_actual_auxiliary_oracle_v1 import endpoint
from rtau_prepared_local_euler_gain_v1 import cap, iv, matrix, mp
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_WEIGHTED_SHIFT_GAIN_V1_REPORT_2026-12-04.md"
PARENT = OUT + "rtau_prepared_local_euler_gain_v1_20261204/receipt.json"
SHIFT = OUT + "rtau_prepared_sobolev_caps_v2_20261130/receipt.json"


def calculate():
    mp.mp.dps, iv.dps = 100, 60
    source = read(MIXED)
    slots = range(14, 27)
    rows = {tuple(item["ij"]): item for item in source["full_mixed_Hessian_upper_triangle"]}

    def block(out, inp, key):
        return [[decode(item[key]) if (item := rows.get(tuple(sorted((i, j))))) else iv.mpf(0)
                 for j in inp] for i in out]

    solve, defect, _ = interval_inverse(block(slots, slots, "value"))
    inverse = matrix(inverse_columns(solve))
    inverse_dz = -inverse*matrix(block(slots, slots, "dz"))*inverse
    caps = {"momentum": [cap(inverse), cap(inverse_dz)]}
    for name, inputs in (("configuration", range(14)), ("gradient", range(28, 42))):
        field = matrix(block(slots, inputs, "value"))
        field_dz = matrix(block(slots, inputs, "dz"))
        caps[name] = [cap(inverse*field), cap(inverse_dz*field+inverse*field_dz)]

    # An exact non-diagonal control of the weighted mean and differentiated gauge.
    h = [sp.Matrix([[3, 1, 0], [1, 2, 0], [0, 0, 2]]), sp.diag(2, 3, 4)]
    dh = [sp.diag(1, 0, -1), sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 2]])]
    s = [sp.Matrix([1, 0, 2]), sp.Matrix([-1, 0, -2])]
    b = [sp.Matrix([0, 2, 1]), sp.Matrix([2, -1, 0])]
    r = sp.diag(1, 1, sp.Rational(1, 2))
    forcing = [r*bi+dhi*si for bi, dhi, si in zip(b, dh, s)]
    inverse_h = [item.inv() for item in h]
    finite = (inverse_h[0]+inverse_h[1]).inv()*(inverse_h[0]*forcing[0]+inverse_h[1]*forcing[1])
    response = [ki*(finite-fi) for ki, fi in zip(inverse_h, forcing)]

    raw_shift = json.loads((ROOT/SHIFT).read_bytes())["details"]
    shift, first, second = [Q(n, raw_shift["cap_denominator"])
                            for n in raw_shift["shift_component_sup_derivative_caps_dyadic"][:3]]
    # |a/J derivatives| follow from |D log a|, |D^2 log a| <= 1/13000.
    jac = Q(1001, 1000)
    j_prime = jac/13000
    j_second = jac*(Q(1, 13000)+Q(1, 13000**2))
    adapted_shift_derivative = jac*(3*jac*first+j_prime*shift)
    adapted_shift_second = (jac**2*(3*jac*second+2*j_prime*first+j_second*shift)
                            + jac**3*j_prime*(3*jac*first+j_prime*shift))
    return {
        "original_full_temporal_and_field_multipliers_measured": (
            endpoint(defect, 1) < 1 and all(0 < n < 100 for pair in caps.values() for n in pair)
        ),
        "fixed_adapted_shift_first_jet_budget": adapted_shift_derivative+adapted_shift_second < 1,
        "weighted_modulus_variation_recovers_original_periodic_gauge": (
            response[0]+response[1] == sp.zeros(3, 1)
            and all(hi*yi+fi == finite for hi, yi, fi in zip(h, response, forcing))
            and (inverse_h[0]+inverse_h[1])*finite != sp.zeros(3, 1)
        ),
    }, {
        "scope": "PREPARED_WEIGHTED_GAUGE_AND_FINITE_MODULUS_DIFFERENTIAL",
        "raw_material_value_then_spatial_derivative_caps": caps,
        "adapted_finite_modulus_parameter_gain": 4,
        "adapted_meanzero_shift_H1_gain": 3,
        "full_symmetric_work_and_chart_transition": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        SHIFT, MIXED, "Analysis/MasterTests/rtau_prepared_local_euler_gain_v1.py",
        GATE + "RES001_RTAU_PLANAR_GAUGE_DOMAIN_V3_REPORT_2026-11-19.md",
        GATE + "RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
    ))
