"""Bound the fixed four-column inverse and the prepared strong source norm."""
from fractions import Fraction as Q
import json
from math import comb
from pathlib import Path

import mpmath as mp

from r4c1_canonical_density_factory_v1 import prepare
from rtau_actual_trace_reconstruction_v1 import force_coefficients
from rtau_component_record_v1 import ROOT, run
from rtau_prepared_sobolev_caps_v2 import cap, hi, lo, upper_abs
from rtau_strong_projected_inverse_v1 import differentiate


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_FIXED_COMPLEMENT_V1_SPEC_2026-11-30.md"
PARENT = OUT + "rtau_strong_projected_inverse_audit_v1_20261130/receipt.json"
SPATIAL = OUT + "rtau_prepared_sobolev_caps_v2_20261130/receipt.json"
WEAK = OUT + "rtau_compatible_inverse_neighborhood_v1_20261130/receipt.json"
SCALE = 2**24


def root_caps(spatial):
    """Enclose source multipliers using the exact-root shift jets."""
    env = prepare()
    jet, iv = env["J"], mp.iv
    third = iv.mpf(spatial["shift_component_sup_derivative_caps_dyadic"][3]) / spatial["cap_denominator"]
    step = 2*iv.pi/32
    cells = [jet.variable(iv.mpf([lo(i*step), hi((i+1)*step)])) for i in range(32)]
    states = [env["state"](z, True, [iv.mpf([-hi(third), hi(third)])]*3)[0] for z in cells]
    scales = [row[0]**mp.mpf("0.5") for row in states]
    mean_a = jet(sum(a.c[0] for a in scales)/32)
    norm_sums = {}
    suprema = {}
    for z, row, a in zip(cells, states, scales):
        q, qt, qz = row[:14], row[14:28], row[28:42]
        shift, shift_z = row[42:45], row[45:48]
        normal = [rate-lie for rate, lie in zip(qt, env["lie"](q, qz, shift, shift_z))]
        jac = a/mean_a
        beta = jet(iv.mpf(2)/5)
        lapse = env["j"].exp(-beta*q[12])
        volume = a**3
        measure = lapse*volume
        gamma = (1+a*a*sum(component**2 for component in q[6:9]))**mp.mpf("0.5")
        _, alpha_z, p_fps, _, pfp, trace_force, _ = force_coefficients(
            env, row, a.c[0], lapse.c[0], volume.c[0], gamma.c[0])
        # The proper-rate derivative is invariant. The slope partial is
        # multiplied by J when expressed against the adapted clock slope.
        fields = {
            "reservoir_material_H2": ([jac*normal[11]/measure], 2),
            "imaginary_material_H2": ([jac*normal[10]/measure], 2),
            "eliminated_material_H2": ([normal[2]/measure, normal[4]/measure,
                                        normal[5]/(jac*measure)], 2),
            "inverse_weighted_metric_H2": ([1/a**2, 1/a**2, 1/(2*mean_a**2)], 2),
            "original_mean_weight_offset_H1": ([1/jac-1], 1),
            "sine_momentum_H2": ([env["j"].trig(3*z)], 2),
            "reservoir_slope_H1": ([qz[11]/jac], 1),
            "imaginary_slope_H1": ([qz[10]/jac], 1),
        }
        for label, (values, order) in fields.items():
            square = iv.mpf(0)
            for field in values:
                assert len(field.c) > order
                for k in range(order+1):
                    square += comb(order,k)*iv.mpf(upper_abs(field.c[0]))**2
                    if k < order:
                        field = differentiate(field, jet)/jac
            norm_sums[label] = norm_sums.get(label, iv.mpf(0)) + square*iv.mpf(hi(jac.c[0]))/32
        pointwise = {
            "adapted_volume": volume.c[0]/jac.c[0], "lapse": lapse.c[0],
            "adapted_measure": measure.c[0]/jac.c[0], "pFp": pfp,
            "trace_force": trace_force, "adapted_slope_force": -jac.c[0]*(alpha_z+p_fps),
            "sine_momentum_derivative": 3/jac.c[0],
        }
        for label, value in pointwise.items():
            suprema[label] = max(suprema.get(label, 0), upper_abs(value))
    return ({label:cap(iv.sqrt(value)) for label,value in norm_sums.items()},
            {label:cap(iv.mpf(value)) for label,value in suprema.items()})


def calculate():
    spatial = json.loads((ROOT/SPATIAL).read_bytes())["details"]
    parent = json.loads((ROOT/WEAK).read_bytes())["details"]
    norms, suprema = root_caps(spatial)
    threshold = Q(1, 10**13)
    # Columns differing only in (Z, w_*, eta). The trace source includes
    # the weighted constant multiplying eta, which is not mean-free.
    mean_term = 4*Q(101,100)*3
    projected = parent["moving_projected_weak_inverse_upper"]*13
    # f,chi terms from volume, potential, clock slope, lapse and off-range current.
    b = Q(5,11)
    clock_reconstruction = 2*(2*2+1+2+Q(2,5))+b*2*Q(1,100)*Q(1,10)
    clock_sources = 2+2*b*2*Q(1,100)
    residual = 20*projected+3
    eliminated_drift = 2*(Q(1,1000)+Q(101,100))
    momentum_mean_drift = 2*eliminated_drift
    density_drift = 1+Q(202,100000)+4*eliminated_drift
    matrix_drift = 56000*61
    moving_inverse = parent["original_residual_amplitude_inverse_upper"]
    fixed_inverse = moving_inverse/(1-moving_inverse*matrix_drift*threshold)
    momentum_h2 = 16*2*3*2*4*Q(1,1000)
    density_h2 = 16*(10*12+10)
    strong_column_norm = 2+3*(12+density_h2+2)
    norm_limits = {
        "reservoir_material_H2":10, "imaginary_material_H2":10, "eliminated_material_H2":10,
        "inverse_weighted_metric_H2":2, "original_mean_weight_offset_H1":Q(1,100),
        "sine_momentum_H2":12, "reservoir_slope_H1":Q(1,1000),
        "imaginary_slope_H1":Q(1,1000),
    }
    sup_limits = {
        "adapted_volume":2, "lapse":2, "adapted_measure":2, "pFp":1, "trace_force":1,
        "adapted_slope_force":1, "sine_momentum_derivative":4,
    }
    physical = spatial["whole_circle_norm_caps_dyadic"]
    physical_scale = spatial["cap_denominator"]
    return {
        "actual_root_strong_source_multipliers_and_profiles": all(
            norms[label]<limit*SCALE for label,limit in norm_limits.items()),
        "actual_root_clock_and_off_range_residual_caps": (
            all(suprema[label]<limit*SCALE for label,limit in sup_limits.items())
            and 2*physical["raw_reconstructed_dust_rho_H2"]<physical_scale
            and 2*physical["auxiliary_Z_H3"]<Q(1,100)*physical_scale
        ),
        "original_residual_bound_includes_weighted_mean_and_off_range_clock_correction": (
            mean_term<13 and clock_reconstruction<20 and clock_sources<3
            and max(2+Q(1,10)*projected,17*projected,residual)<56000
        ),
        "fixed_complement_neumann_margin": (
            eliminated_drift<3 and momentum_mean_drift<6 and density_drift<14
            and momentum_mean_drift+density_drift<20
            and 0<moving_inverse*matrix_drift*threshold<1 and fixed_inverse<600000
        ),
        "prepared_source_columns_bounded_in_strong_tier": momentum_h2<1 and strong_column_norm<6300,
    }, {
        "scope":"FIXED_PREPARED_ORIGINAL_RESIDUAL_INVERSE_ON_DECLARED_COEFFICIENT_SET",
        "root_Hm_caps_numerators":norms, "root_sup_caps_numerators":suprema, "cap_denominator":SCALE,
        "fixed_column_coefficient_distance":str(threshold), "matrix_drift_coefficient":matrix_drift,
        "fixed_amplitude_inverse_upper":600000, "fixed_strong_source_columns_upper":6300,
        "fixed_strong_finite_residual_right_inverse_upper":3780000000,
        "compatible_source_chart_radius":"OPEN", "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        SPATIAL, WEAK,
        GATE + "RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_STRONG_PROJECTED_INVERSE_V1_REPORT_2026-11-30.md",
    ))
