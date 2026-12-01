"""Actual reciprocal graph equivalence and coefficient derivative constants."""
from fractions import Fraction as Q
import json
from pathlib import Path

import mpmath as mp

from r4c1_canonical_density_factory_v1 import prepare
from rtau_actual_trace_reconstruction_v1 import first_differential_only
from rtau_component_record_v1 import ROOT, run
from rtau_prepared_sobolev_caps_v2 import cap, hi, lo, upper_abs
from rtau_uniform_fast_background_rate_v1 import ORDINARY_POWERS


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE+"RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_SPEC_2026-12-01.md"
PARENT = OUT+"rtau_uniform_reference_background_rate_audit_v1_20261201/receipt.json"
FAST = OUT+"rtau_uniform_fast_background_rate_v1_20261201/receipt.json"
REFERENCE = OUT+"rtau_uniform_reference_background_rate_v1_20261201/receipt.json"
SPATIAL = OUT+"rtau_prepared_sobolev_caps_v2_20261130/receipt.json"
COMPAT = OUT+"rtau_finite_compatible_radius_v1_20261130/receipt.json"
SCALE = 2**24


def force_partial_bounds(spatial):
    env = prepare()
    jet, dual, iv = env["J"],env["D"],mp.iv
    body = env["env"]["env"]["action"].body
    step = 2*iv.pi/32
    cells = [jet.variable(iv.mpf([lo(i*step),hi((i+1)*step)])) for i in range(32)]
    third = iv.mpf(spatial["shift_component_sup_derivative_caps_dyadic"][3])/spatial["cap_denominator"]
    states = [env["state"](z,True,[iv.mpf([-hi(third),hi(third)])]*3)[0] for z in cells]
    scales = [row[0]**mp.mpf("0.5") for row in states]
    mean_a = jet(sum(a.c[0] for a in scales)/32)
    deviation = mp.mpf(0)
    partial_p = [mp.mpf(0)]*10
    partial_pp = [mp.mpf(0)]*11
    for row,a in zip(states,scales):
        jac = a/mean_a
        proper = (row[26]-row[44]*row[40])*env["j"].exp(jet(iv.mpf(2)/5)*row[12])
        adapted = [value*jac**power for value,power in zip(row[:9],ORDINARY_POWERS)]
        x = adapted+[jac*row[40],proper]
        with first_differential_only(dual):
            inputs = [dual.var(value,i) for i,value in enumerate(x)]
            h = body.tensor(inputs)
            h_inv = body.inv3(h)
            w,s,p = inputs[6:9],inputs[9],inputs[10]
            dot = lambda left,right:body.dot(left,body.mv(h,right))
            def squared_norm(vector):
                return (sum(h[i][i]*vector[i]**2 for i in range(3))
                        +2*sum(h[i][j]*vector[i]*vector[j] for i in range(3) for j in range(i+1,3)))
            tilt = squared_norm(w)
            gamma = (1+tilt)**mp.mpf("0.5")
            rest = [p*wi+s*(h_inv[i][2]+wi*w[2]/(gamma+1)) for i,wi in enumerate(w)]
            y = squared_norm(rest)
            assert lo(y.c.c[0])>0
            sqrt_y = y**mp.mpf("0.5")
            pair = dot(rest,w)
            slope = gamma*p+w[2]*s
            cubic = dual(jet(iv.mpf(6)/7))
            fp = 3*gamma*slope-cubic*sqrt_y*pair
            fpp = 3*gamma**2-cubic*(sqrt_y*tilt+pair**2/sqrt_y)
        def w1(field):
            return max(upper_abs(field.c[0]),upper_abs(field.c[1]/jac.c[0]))
        deviation = max(deviation,w1(fpp.c-3))
        partial_p = [max(old,w1(fp.g.get(i,jet(0)))) for i,old in enumerate(partial_p)]
        partial_pp = [max(old,w1(fpp.g.get(i,jet(0)))) for i,old in enumerate(partial_pp)]
    return {
        "Fpp_minus_three":cap(iv.mpf(deviation)),
        "Fp_external": [cap(iv.mpf(x)) for x in partial_p],
        "Fpp_all": [cap(iv.mpf(x)) for x in partial_pp],
    }


def calculate():
    fast = json.loads((ROOT/FAST).read_bytes())["details"]
    reference = json.loads((ROOT/REFERENCE).read_bytes())["details"]
    spatial = json.loads((ROOT/SPATIAL).read_bytes())["details"]
    compat = json.loads((ROOT/COMPAT).read_bytes())["details"]
    bound = force_partial_bounds(spatial)
    field_drift = Q(fast["uniform_chart_to_full_strong_field_distance_upper"])
    p_drift = 32*8*(1+200)**3*10**4*(8/Q(compat["clock_input_radius"]))**4*field_drift
    derivative_difference = 2*(11+2*100)*100*(8/Q(compat["clock_positive_branch_box"]))**5*(field_drift+p_drift)

    lower,upper = Q(99,100),Q(101,100)
    spatial_d = Q(1,50)
    fpp_lower,fpp_upper = Q(299,100),Q(301,100)
    lapse_j_lower,lapse_j_upper = Q(5,11)*lower,Q(5,11)*upper
    a_lower,a_upper = lower/(upper*fpp_upper),upper/(lower*fpp_lower)
    a_gradient = Q(2,5)*(2*spatial_d/lower+Q(1,100)/fpp_lower)
    inverse_multiplier = Q(1,1)/Q(3,10)+2*spatial_d/Q(3,10)**2
    cp = Q(5,2)/lower+spatial_d/lower**2
    c = 1/(Q(4,5)*(Q(4,5)+3/Q(1,2)))
    big_c = (2+Q(4,5)*(upper+spatial_d))/Q(1,2)
    speed_factor = Q(8,5)*(3+1/lower)

    # Actual time coefficients from the canonical and metric evolution.
    u = fast["material_U_H2_component_upper"]
    h_rate = u+16*fast["shift_H3_component_upper"]+4*10*u
    psi_rate = fast["clock_configuration_time_rate_H3_upper"]
    q_rate = reference["ordinary_configuration_rate_H2_component_upper"]
    p_rate = 2*fast["clock_momentum_time_rate_H1_upper"]+8*2*(3*h_rate)+3*(9*q_rate+psi_rate)
    fpp_rate = 3*(9*q_rate+psi_rate+2*10**6)
    log_a_rate = Q(2,5)*psi_rate+3*h_rate+7*10**6
    log_j_rate = Q(2,5)*psi_rate
    graph_growth = 2*(2*(Q(9+3*h_rate,2)+4*10**6)
                      +speed_factor*4*14*h_rate+6*4*8*10**6)

    # General weak directional coefficient differential, in the sum
    # of the physical H1 slots, before pulling back the fast variables.
    dp = 2+8*2*3+3
    d_fpp = 3*(1+dp)
    d_log_a = 1+3+d_fpp
    directional = 2*(2*(2+Q(d_log_a,2))+speed_factor*4*14+6*4*d_log_a)
    return {
        "actual_root_force_partial_caps_and_spatial_neighborhood_transfer": (
            bound["Fpp_minus_three"]<SCALE*Q(1,1000)
            and max(bound["Fp_external"]+bound["Fpp_all"])<Q(1,4)*SCALE
            and p_drift<Q(1,10**129) and derivative_difference<Q(1,10000)
        ),
        "reciprocal_graph_norm_equivalence_retains_constant_potentials": (
            Q(2,5)<lapse_j_lower<lapse_j_upper<Q(1,2)
            and Q(3,10)<a_lower<a_upper<Q(2,5) and a_gradient<spatial_d
            and 1/fpp_lower+2*Q(1,100)/fpp_lower**2<1
            and upper*Q(5,11)/lower<Q(4,5)**2
            and lower*Q(5,11)/upper>Q(1,2)**2
            and inverse_multiplier<4 and cp<3 and c>Q(1,6) and big_c<6
            and c/16>Q(1,100)
        ),
        "actual_clock_legendre_and_both_graph_coefficient_time_derivatives": (
            p_rate<2*10**6 and fpp_rate<7*10**6 and log_a_rate<8*10**6
            and log_j_rate<9 and graph_growth<5*10**8
        ),
        "weak_physical_input_directional_bound_is_cutoff_independent": directional<10000,
    }, {
        "scope":"ACTUAL_RECIPROCAL_GRAPH_NORM_AND_BACKGROUND_DRIFT_BEFORE_MIXED_PULLBACK",
        "cap_denominator":SCALE,
        "prepared_force_partial_W1infty_caps_numerators":bound,
        "doubled_energy_over_physical_H1_squared_lower":"1/100",
        "doubled_energy_over_physical_H1_squared_upper":6,
        "actual_reciprocal_relative_energy_rate_upper":500000000,
        "relative_graph_derivative_per_weak_physical_input_upper":10000,
        "full_coupled_energy_and_numerical_duration":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,(
        FAST,REFERENCE,SPATIAL,COMPAT,
        GATE+"RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_REPORT_2026-11-28.md",
        GATE+"RES001_RTAU_LOCAL_ENERGY_AND_BACKGROUND_V1_REPORT_2026-11-29.md",
        GATE+"RES001_RTAU_UNIFORM_FAST_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
        GATE+"RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md",
    ))
