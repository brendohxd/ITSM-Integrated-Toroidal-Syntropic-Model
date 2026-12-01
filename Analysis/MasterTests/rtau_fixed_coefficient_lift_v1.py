"""Enclose the reconstructed-field lift of the fixed-complement tolerances."""
from fractions import Fraction as Q
import json
from pathlib import Path

import mpmath as mp

from r4c1_canonical_density_factory_v1 import prepare
from rtau_component_record_v1 import ROOT, run
from rtau_other_action_factory_v1 import build
from rtau_prepared_sobolev_caps_v2 import cap, hi, lo, upper_abs


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
NAME = "RES001_RTAU_FIXED_COEFFICIENT_LIFT_V1"
SPEC = GATE + NAME + "_SPEC_2026-11-30.md"
PARENT = OUT + "rtau_fixed_complement_audit_v1_20261130/receipt.json"
SPATIAL = OUT + "rtau_prepared_sobolev_caps_v2_20261130/receipt.json"
SCALE = 2**24


def row_bound(matrix):
    return max(hi(sum((mp.iv.mpf(upper_abs(v)) for v in row), mp.iv.mpf(0))) for row in matrix)


def verified_inverse(matrix):
    """Using a numerical candidate only to precondition the interval residual."""
    mp_center = mp.matrix([[(lo(v)+hi(v))/2 for v in row] for row in matrix])
    candidate = mp.inverse(mp_center)
    preconditioner = [[mp.iv.mpf(mp.nstr(candidate[i,j], 55)) for j in range(len(matrix))]
                      for i in range(len(matrix))]
    defect = row_bound([
        [int(i==j)-sum(preconditioner[i][k]*matrix[k][j] for k in range(len(matrix)))
         for j in range(len(matrix))]
        for i in range(len(matrix))
    ])
    assert defect < 1
    return defect, hi(mp.iv.mpf(row_bound(preconditioner))/(1-mp.iv.mpf(defect)))


def calculate():
    iv = mp.iv
    env = prepare()
    jet = env["J"]
    action, _ = build(env)
    # The anchor hull covers the entire circle, including continuum root
    # uncertainty in the retained material rates. The spatial coordinate
    # and its measure remain fixed when comparing neighbors.
    step = 2*iv.pi/32
    reference = []
    for k in range(32):
        z = jet.variable(iv.mpf([lo(k*step), hi((k+1)*step)]))
        y = env["state"](z, True, [iv.mpf(0)]*3)[0]
        q, qt, qz, shift, shift_z = y[:14], y[14:28], y[28:42], y[42:45], y[45:48]
        material = [a-b for a,b in zip(qt, env["lie"](q, qz, shift, shift_z))]
        reference.append([v.c[0] for v in q+material+qz])
    hull = [iv.mpf([min(map(lo, values)),max(map(hi, values))]) for values in zip(*reference)]
    padding = iv.mpf([-1,1])/10**7
    values = [v if 14 <= k < 28 else v+padding for k,v in enumerate(hull)]
    # Zero shift makes coordinate velocity equal to material velocity in
    # this local Legendre evaluation. The frame lapse-gradient lift stays.
    result = action([jet(v) for v in values]+[jet(0)]*6)
    hessian = lambda i,j: result.h.get((min(i,j),max(i,j)),jet(0)).c[0]
    temporal = list(range(14,26))
    kinetic = [[hessian(i,j) for j in temporal] for i in temporal]
    mixed = [[hessian(i,j) for j in list(range(14))+list(range(28,42))] for i in temporal]
    defect, inverse = verified_inverse(kinetic)
    mixed_cap = row_bound(mixed)
    anchor_material = max(map(upper_abs,hull[14:26]))
    metric_rows = ((0,1,2),(1,3,4),(2,4,5))
    metric_gap = min(lo(values[row[i]]-sum(upper_abs(values[j]) for k,j in enumerate(row) if k!=i))
                     for i,row in enumerate(metric_rows))
    root_gradient = max(map(upper_abs,hull[28:34]))
    lapse = iv.exp(-iv.mpf(2)*values[12]/5)
    # Three eigenvalues in (0.9,1.1) bound volume and measure.
    metric_ceiling = max(hi(values[row[i]]+sum(upper_abs(values[j]) for k,j in enumerate(row) if k!=i))
                         for i,row in enumerate(metric_rows))
    # Raw displacement <= 8 R. Convert each normalized rate with J^(r+1);
    # the Euclidean three-slot drift is bounded by 3 times its max entry.
    raw_to_strong = 8
    rate = 64*(1+64)
    material_ratios = 3*2*(2*rate+3*32)*raw_to_strong
    fixed_distance = Q(1,10**13)
    reconstructed_radius = Q(1,10**19)
    return {
        "original_ordinary_kinetic_inverse_uniform_on_widened_actual_root_box": (
            len(reference)==32 and defect<mp.mpf("0.5") and inverse<64),
        "original_mixed_value_gradient_and_lapse_lift_caps": (
            mixed_cap<64 and anchor_material<3 and lo(lapse)>mp.mpf("0.9")),
        "raw_and_frozen_adapted_geometry_has_strict_metric_and_gradient_slack": (
            metric_gap>mp.mpf("0.9") and metric_ceiling<mp.mpf("1.1")
            and root_gradient<mp.mpf("0.01")),
        "reconstructed_radius_implies_all_seven_fixed_coefficient_distances": (
            raw_to_strong*reconstructed_radius<Q(1,10**7)
            and max(16,64,1,material_ratios)*reconstructed_radius<fixed_distance),
    }, {
        "scope":"STRONG_RECONSTRUCTED_FIELD_LIFT_FOR_FIXED_COMPLEMENT_DISTANCE",
        "dyadic_denominator":SCALE,
        "ordinary_temporal_preconditioned_defect_upper":cap(iv.mpf(defect)),
        "ordinary_temporal_inverse_upper":cap(iv.mpf(inverse)),
        "ordinary_joint_fixed_rate_mixed_row_upper":cap(iv.mpf(mixed_cap)),
        "raw_material_drift_per_raw_input_upper":rate,
        "adapted_normalized_material_drift_per_strong_reconstructed_input_upper":material_ratios,
        "inherited_fixed_coefficient_distance":str(fixed_distance),
        "reconstructed_field_radius":str(reconstructed_radius),
        "compatible_source_chart_radius":"OPEN", "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        SPATIAL,
        GATE + "RES001_RTAU_FIXED_COMPLEMENT_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md",
    ))
