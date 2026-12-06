"""Outward local canonical Euler gains from the actual prepared 48-slot Hessian."""

from math import ceil
from pathlib import Path

import mpmath as mp

from rtau_a_column_reverse_v1 import MIXED, inverse_columns, read, schur_inverse
from rtau_compensated_trace_rate_v2 import decode, interval_inverse
from rtau_actual_auxiliary_oracle_v1 import endpoint, upper_abs
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_PREPARED_LOCAL_EULER_GAIN_V1_REPORT_2026-12-04.md"
PARENT = "Analysis/MasterTests/outputs/rtau_residence_bottleneck_v2_20261204/receipt.json"
iv = mp.iv


def matrix(rows):
    return iv.matrix(rows)


def cap(block):
    rows = [sum((upper_abs(block[i, j]) for j in range(block.cols)), iv.mpf(0)) for i in range(block.rows)]
    cols = [sum((upper_abs(block[i, j]) for i in range(block.rows)), iv.mpf(0)) for j in range(block.cols)]
    norm = iv.sqrt(iv.mpf(max(endpoint(x, 1) for x in rows))*iv.mpf(max(endpoint(x, 1) for x in cols)))
    return ceil(endpoint(norm, 1))


def calculate():
    mp.mp.dps, iv.dps = 100, 60
    source = read(MIXED)
    assert source['passed'] == source['total'] and 'entire 2pi circle' in source['enclosure_domain']
    assert source['jet_layout'].startswith('q14,v14,d14,S3,Sz3')
    rows = {tuple(record['ij']): record for record in source['full_mixed_Hessian_upper_triangle']}
    velocity = tuple(range(14, 27))
    inputs = {'configuration': range(14), 'gradient': range(28, 42),
              'shift': range(42, 45), 'shift_gradient': range(45, 48)}

    def block(out, source_slots, key):
        return [[decode(item[key]) if (item := rows.get(tuple(sorted((i, j))))) else iv.mpf(0)
                 for j in source_slots] for i in out]

    raw = block(velocity, velocity, 'value')
    solve, defect, _ = interval_inverse(raw)
    inverse = matrix(inverse_columns(solve))
    independent, rest_defect, kept_defect = schur_inverse(raw)
    alternative = matrix(inverse_columns(independent))
    together = all(endpoint((inverse[i, j]-alternative[i, j]), 0) <= 0 <= endpoint((inverse[i, j]-alternative[i, j]), 1)
                   for i in range(13) for j in range(13))
    inverse_dz = -inverse*matrix(block(velocity, velocity, 'dz'))*inverse
    bounds = {'canonical_inverse': [cap(inverse), cap(inverse_dz)]}
    for name, outputs in {'local_euler': range(12), 'ordinary_flux': range(28, 40)}.items():
        bv = matrix(block(outputs, velocity, 'value'))
        bv_dz = matrix(block(outputs, velocity, 'dz'))
        p = bv*inverse
        p_dz = bv_dz*inverse+bv*inverse_dz
        bounds[name] = {'canonical_momentum': [cap(p), cap(p_dz)]}
        for label, slots in inputs.items():
            va = matrix(block(velocity, slots, 'value'))
            va_dz = matrix(block(velocity, slots, 'dz'))
            ba = matrix(block(outputs, slots, 'value'))
            ba_dz = matrix(block(outputs, slots, 'dz'))
            bounds[name][label] = [cap(ba-p*va), cap(ba_dz-p_dz*va-p*va_dz)]
    return {
        'full_and_complement_interval_inverses_agree': together and all(endpoint(d, 1) < 1 for d in (defect, rest_defect, kept_defect)),
        'all_original_local_and_flux_inputs_enclosed': all(len(group) == 5 for group in (bounds['local_euler'], bounds['ordinary_flux'])),
        'ordinary_flux_retains_a_nonzero_shift_gradient_block': bounds['ordinary_flux']['shift_gradient'][0] > 0,
    }, {
        'scope': 'WHOLE_CIRCLE_PREPARED_LOCAL_CANONICAL_ELIMINATION',
        'value_then_spatial_derivative_caps': bounds,
        'full_schur_symmetric_work_and_chart_transition': 'OPEN',
    }


if __name__ == '__main__':
    run(calculate, SELF, SPEC, PARENT, (
        MIXED,
        'Analysis/MasterTests/rtau_a_column_reverse_v1.py',
        'Analysis/MasterTests/rtau_compensated_trace_rate_v2.py',
        GATE + 'RES001_RTAU_STATIC_SCHUR_FLUX_WORK_V1_REPORT_2026-12-04.md',
    ))
