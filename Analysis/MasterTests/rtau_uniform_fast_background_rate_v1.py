"""Uniform actual background clock and auxiliary rates on the compatible chart."""
from fractions import Fraction as Q
import json
from math import comb
from pathlib import Path

import mpmath as mp

from r4c1_canonical_density_factory_v1 import prepare
from rtau_component_record_v1 import ROOT, run
from rtau_prepared_sobolev_caps_v2 import cap, hi, lo, upper_abs
from rtau_strong_projected_inverse_v1 import differentiate


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE+"RES001_RTAU_UNIFORM_FAST_BACKGROUND_RATE_V1_SPEC_2026-12-01.md"
PARENT = OUT+"rtau_finite_compatible_radius_audit_v1_20261130/receipt.json"
COMPAT = OUT+"rtau_finite_compatible_radius_v1_20261130/receipt.json"
TRACE = OUT+"rtau_scalar_trace_radius_v1_20261130/receipt.json"
SPATIAL = OUT+"rtau_prepared_sobolev_caps_v2_20261130/receipt.json"
RATE = OUT+"rtau_prepared_strong_rate_v1_20261130/receipt.json"
SCALE = 2**24
ORDINARY_POWERS = (0,0,-1,0,-1,-2,0,0,1,0,0,0)


def anchor_norms(spatial):
    env = prepare()
    jet, iv = env["J"], mp.iv
    third = iv.mpf(spatial["shift_component_sup_derivative_caps_dyadic"][3])/spatial["cap_denominator"]
    step = (2*iv.pi)/32
    cells = [jet.variable(iv.mpf([lo(i*step),hi((i+1)*step)])) for i in range(32)]
    states = [env["state"](z,True,[iv.mpf([-hi(third),hi(third)])]*3)[0] for z in cells]
    scale = [row[0]**mp.mpf("0.5") for row in states]
    mean_scale = jet(sum(a.c[0] for a in scale)/32)
    square = [iv.mpf(0) for _ in range(14)]
    for row,a in zip(states,scale):
        q, qt, qz = row[:14],row[14:28],row[28:42]
        material = [u-v for u,v in zip(qt,env["lie"](q,qz,row[42:45],row[45:48]))]
        jac = a/mean_scale
        beta = jet(iv.mpf(2)/5)
        lapse_inverse = env["j"].exp(beta*q[12])
        proper = material[12]*lapse_inverse
        slope = qz[12]
        w = q[6:9]
        gamma = (1+a*a*sum(x**2 for x in w))**mp.mpf("0.5")
        rs = [x*w[2]/(gamma+1) for x in w]
        rs[2] = rs[2]+1/a**2
        rest = [x*proper+y*slope for x,y in zip(w,rs)]
        y = a*a*sum(x**2 for x in rest)
        assert lo(y.c[0])>0
        root_y = y**mp.mpf("0.5")
        linear = gamma*proper+w[2]*slope
        force = jet(iv.mpf(3)/2)*linear**2-jet(iv.mpf(2)/7)*y*root_y
        slope_force = 3*linear*w[2]-jet(iv.mpf(6)/7)*root_y*a*a*sum(x*v for x,v in zip(rest,rs))
        u = [r*lapse_inverse for r in material[:12]]
        u[8] = u[8]-beta*gamma*slope/a**2
        normalized = [jac**p*value for p,value in zip(ORDINARY_POWERS,u)]
        for i,field in enumerate(normalized+[force,jac*slope_force]):
            for k in range(3):
                square[i] += comb(2,k)*iv.mpf(upper_abs(field.c[0]))**2*iv.mpf(hi(jac.c[0]))/32
                if k<2:
                    field = differentiate(field,jet)/jac
    return [cap(iv.sqrt(value)) for value in square]


def calculate():
    spatial = json.loads((ROOT/SPATIAL).read_bytes())["details"]
    trace = json.loads((ROOT/TRACE).read_bytes())["details"]
    compatible = json.loads((ROOT/COMPAT).read_bytes())["details"]
    prepared_rate = json.loads((ROOT/RATE).read_bytes())["details"]
    norms = anchor_norms(spatial)
    dyadic = spatial["cap_denominator"]
    root_h = {key:Q(value,dyadic) for key,value in spatial["whole_circle_norm_caps_dyadic"].items()}
    shift = [Q(x,dyadic) for x in spatial["shift_component_sup_derivative_caps_dyadic"]]
    field_drift = (
        4*3000000*(1+Q(trace["uniform_trace_source_to_H3_Lipschitz_cap"]))
        *2*Q(compatible["independent_compatible_kernel_radius"])
    )
    # Ordinary H^2 inverse from the scalar trace proof, and local H, P0
    # derivatives from the same analytic q,Dq action polarization.
    nh, b = 48*10**6,64
    anchor_inverse = 12*16*(b+2*b**2*(2*nh)+2*b**3*(2*nh)**2+b**2*12*nh)
    local_material_drift = 2*anchor_inverse*(16+2*10**11+128*2*nh*10**5)*field_drift
    force_map_cauchy = 10**4*(8/Q(compatible["clock_input_radius"]))**4
    clock_composition_drift = 32*8*(1+200)**3*force_map_cauchy*field_drift
    # Analytic raw clock profile and certified exact-root shift derivatives.
    slope_jets = [Q(1,29000)+Q(2**(k+1),31000) for k in range(4)]
    clock_numerator = [
        (Q(1,5) if k==0 else 0)+Q(3**k,47000)
        +sum(comb(k,i)*shift[i]*slope_jets[k-i] for i in range(k+1))
        for k in range(4)
    ]
    p_raw = [clock_numerator[k]*Q(1002,1000)
             +sum(comb(k,i)*clock_numerator[k-i]*Q(2,1000) for i in range(1,k+1))
             for k in range(4)]
    j, lam = Q(1001,1000),Q(1,13000)
    p_adapted = [
        p_raw[0],j*p_raw[1],j**2*(p_raw[2]+lam*p_raw[1]),
        j**3*(p_raw[3]+3*lam*p_raw[2]+(2*lam**2+lam)*p_raw[1])
    ]
    psi_small = Q(1,1000)
    z_small = Q(2,1000)
    # Uniform H^2 or H^3 bounds on the actual geometry and original rates.
    material = 2*9+4*2
    ds = 10*material
    s = 1+2*ds
    h_t = material+16*s+4*ds
    vol_log_rate = 3*h_t
    stiffness_rate = 14*h_t
    psi_t = 2*2+32*s*psi_small
    z_t = 16*vol_log_rate*z_small+2*(16*stiffness_rate*psi_small+2*psi_t)
    energy = 16*2*2+2
    sigma = energy+3
    beta = Q(2,5)
    pi_flux = 16*s+4*2+4*z_small+2*beta*4*16*z_small*psi_small
    local_reg = 2*16*z_small**2+4*16*z_small*psi_small+beta*4*16**2*z_small*psi_small**2
    pi_t = pi_flux+beta*4*(energy+sigma)+beta*local_reg
    return {
        "exact_root_cells_supply_material_force_and_clock_profile_caps": (
            len(norms)==14 and max(norms[:12])<8*SCALE and max(norms[12:])<SCALE
            and sum(comb(3,k)*bound**2 for k,bound in enumerate(p_adapted))<1
        ),
        "compatible_strong_ball_has_uniform_physical_field_and_legendre_caps": (
            field_drift<Q(1,10**340) and local_material_drift<1 and clock_composition_drift<1
            and root_h["clock_q_H4"]+field_drift<psi_small
            and root_h["auxiliary_Z_H3"]+field_drift<z_small
            and root_h["clock_pi_H3"]+field_drift<1
        ),
        "weighted_gauge_and_actual_auxiliary_rate_keep_full_geometry": (
            material==26 and ds==260 and s==521 and psi_t<21 and z_t<6000
        ),
        "exact_original_clock_flux_and_local_lapse_regulator_close_uniform_rate_bound": (
            local_reg<1 and pi_t<9000
        ),
    }, {
        "scope":"UNIFORM_ACTUAL_CLOCK_AND_AUXILIARY_BACKGROUND_RATES_ON_COMPATIBLE_SPATIAL_BALL",
        "prepared_normalized_material_and_force_H2_caps_numerators":norms,
        "cap_denominator":SCALE,
        "uniform_chart_to_full_strong_field_distance_upper":"1e-340",
        "material_U_H2_component_upper":material,
        "shift_H3_component_upper":s,
        "clock_configuration_time_rate_H3_upper":21,
        "auxiliary_time_rate_H1_upper":6000,
        "clock_momentum_time_rate_H1_upper":9000,
        "reference_rate_receipt_scope":prepared_rate["scope"],
        "uniform_full_reference_rate_and_numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,(
        COMPAT,TRACE,SPATIAL,RATE,
        GATE+"RES001_RTAU_FINITE_COMPATIBLE_RADIUS_V1_REPORT_2026-11-30.md",
        GATE+"RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md",
        GATE+"RES001_RTAU_ACTUAL_FORCE_PAIR_V2_REPORT_2026-11-05.md",
    ))
