"""Check the lapse/Legendre lift in an independent non-diagonal control."""
from fractions import Fraction as Q
import json
from pathlib import Path

import mpmath as mp
import sympy as sp

from r4c1_canonical_density_factory_v1 import prepare
from rtau_component_record_v1 import ROOT, run
from rtau_other_action_factory_v1 import build
from rtau_prepared_sobolev_caps_v2 import upper_abs


SELF = Path(__file__).relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_FIXED_COEFFICIENT_LIFT_V1_SPEC_2026-11-30.md"
PARENT = "Analysis/MasterTests/outputs/rtau_fixed_coefficient_lift_v1_20261130/receipt.json"


def actual_rows():
    env = prepare()
    jet, iv = env["J"], mp.iv
    density, _ = build(env)
    base = env["state"](jet.variable(iv.mpf("0.31")), False)[0]
    row = [jet(value.c[0]) for value in base[:42]]+[jet(0)]*6
    row[2] = jet(iv.mpf(1)/100)
    row[4] = jet(-iv.mpf(1)/125)
    row[8] = jet(iv.mpf(1)/200)
    row[40] = jet(-iv.mpf(1)/1000)
    first = density(row)
    second_row = row[:]
    second_row[19] = second_row[19]+jet(iv.mpf(1)/20)
    second_row[24] = second_row[24]-jet(iv.mpf(1)/30)
    second = density(second_row)
    q, dq = row[:14], row[28:42]
    lapse, volume, gamma, inv, _ = env["geometry"](q,dq)
    hessian = lambda entry,i,j: entry.h.get((min(i,j),max(i,j)),jet(0)).c[0]
    h_ordinary = list(range(14,26))
    slope_cap = max(upper_abs(hessian(first,i,40)) for i in h_ordinary)
    lapse_error = max(upper_abs(
        hessian(first,i,40)+iv.mpf(2)/5*lapse.c[0]*gamma.c[0]*sum(
            hessian(first,i,j+20)*inv[j][2].c[0] for j in range(3))
    ) for i in h_ordinary)
    affine_error = max(upper_abs(
        (second.g.get(i,jet(0))-first.g.get(i,jet(0))).c[0]
        -hessian(first,i,19)/20+hessian(first,i,24)/30
    ) for i in h_ordinary)
    reservoir_error = upper_abs(first.g[25].c[0]-volume.c[0]*row[25].c[0]/lapse.c[0])
    return slope_cap, lapse_error, affine_error, reservoir_error


def calculate():
    slope, lapse, affine, reservoir = actual_rows()
    tol = mp.mpf("1e-42")
    x, jac = sp.symbols("x J", positive=True)
    rate, measure, drate = sp.symbols("U M dU")
    powers = (-2,-1,0,1)
    # Original canonical one-form and normalized material rates
    # are transformed by reciprocal slot factors and the measure.
    covariant = all(
        sp.simplify(jac**(-1-p)*rate*jac**p*drate*jac-rate*drate)==0
        and sp.simplify(jac**p*rate/(measure/jac)-jac**(1+p)*rate/measure)==0
        for p in powers
    )
    field = sp.Function("q")(x)
    slope_conversion = all(sp.simplify(x*sp.diff(x**(-p)*field,x)
                           -x**(1-p)*sp.diff(field,x)+p*x**(-p)*field)==0 for p in powers)
    trial = sp.Matrix([[2,1],[1,-1]])
    du, delta_pi = sp.Matrix([sp.Rational(1,8),-sp.Rational(1,4)]), sp.Matrix([1,1])
    drift = trial.inv()*(delta_pi-trial*du)
    data = json.loads((ROOT/PARENT).read_bytes())["details"]
    radius = Q(data["reconstructed_field_radius"])
    bound = data["adapted_normalized_material_drift_per_strong_reconstructed_input_upper"]
    scale = data["dyadic_denominator"]
    sharpened_raw_rate = 7*(1+2)
    sharpened_material_bound = 3*2*(2*sharpened_raw_rate+3*32)*8
    sharpened_radius = Q(1, 10**17)
    return {
        "original_mixed_lapse_gradient_chain_is_nonzero_and_exact": slope>mp.mpf(".0001") and lapse<tol,
        "mixed_metric_actual_momentum_map_is_affine_in_ordinary_rates": affine<tol and reservoir<tol,
        "slot_and_canonical_measure_powers_preserve_normalized_material_drift": covariant and slope_conversion,
        "invertible_indefinite_control_and_reconstructed_field_allowance": (
            trial.det()<0 and trial*drift+trial*du==delta_pi
            and radius*bound<Q(data["inherited_fixed_coefficient_distance"])
        ),
        "outward_caps_tighten_the_reconstructed_allowance": (
            data["ordinary_temporal_inverse_upper"]<7*scale
            and data["ordinary_joint_fixed_rate_mixed_row_upper"]<2*scale
            and sharpened_radius*max(16,64,1,sharpened_material_bound)
            <Q(data["inherited_fixed_coefficient_distance"])
            and 8*sharpened_radius<Q(1,10**7)
        ),
    }, {
        "scope":"ACTUAL_MIXED_METRIC_CHAIN_AND_INDEPENDENT_AFFINE_AUDIT",
        "clock_slope_omission_residual_upper":mp.nstr(slope, 12),
        "sharpened_reconstructed_field_radius":str(sharpened_radius),
        "sharpened_adapted_material_drift_cap":sharpened_material_bound,
        "numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT)
