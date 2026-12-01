"""Certify the actual prepared strong source rate from the original fluxes."""
import json
from math import factorial
from pathlib import Path

import mpmath as mp

from r4c1_prepared_operator_factory_v3 import prepare
from rtau_actual_trace_reconstruction_v1 import first_differential_only
from rtau_component_record_v1 import ROOT, run
from rtau_prepared_sobolev_caps_v2 import (
    CENTRE, DYADIC, ORDER, ROOT_DATA, cap, derivative, gradients, hi, lo,
    norm_square, upper_abs,
)


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUTPUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_STRONG_RATE_V1_SPEC_2026-11-30.md"
PARENT = OUTPUT + "rtau_prepared_sobolev_caps_audit_v2_20261130/receipt.json"
CAPS = OUTPUT + "rtau_prepared_sobolev_caps_v2_20261130/receipt.json"
POWERS = (0, 0, -1, 0, -1, -2, 0, 0, 1, 0, 0, 0, 0)


def force_gradient(env, scale, values, proper, slope):
    """Force partials at fixed proper p, spatial slope and frame components."""
    d, jet = env["D"], env["J"]
    iv = mp.iv
    p, s, a, x, y, z = [d.var(v, i) for i, v in enumerate((proper, slope, scale, *values))]
    frame = (x, y, z)
    gamma = (1+a*a*sum(v**2 for v in frame))**mp.mpf("0.5")
    rest = [v*(p+z*s/(gamma+1)) for v in frame]
    rest[2] += s/a**2
    y_norm = a*a*sum(v**2 for v in rest)
    assert lo(y_norm.c.c[0]) > 0
    pars = env["exact"]
    stiffness, nonlinear = [d(jet(iv.mpf(int(pars[name].p))/int(pars[name].q)))
                            for name in ("K_Q", "A")]
    field = stiffness*(gamma*p+z*s)**2/2-nonlinear*y_norm**mp.mpf("1.5")
    return field.c, field.g, field.h[0, 1], y_norm.c.c[0]


def gauge_velocity(jet, forcing, lambda_z, bound):
    value = jet(bound)
    for k in range(ORDER):
        value.c[k+1] = ((forcing-lambda_z*value).c[k])/(k+1)
    return value


def calculate():
    iv = mp.iv
    env = prepare(order=ORDER)
    jet, algebra = env["J"], env["j"]
    ordinary = json.loads((ROOT/ROOT_DATA).read_bytes())
    cap_data = json.loads((ROOT/CAPS).read_bytes())["details"]
    centre = json.loads((ROOT/CENTRE).read_bytes())["results"][-1]
    error = iv.mpf(1139)/10**8
    radius = iv.mpf([-1, 1])*error
    old_caps = [iv.mpf(value)/cap_data["cap_denominator"]
                for value in cap_data["shift_component_sup_derivative_caps_dyadic"]]
    h = jet(iv.mpf(centre["H"])+radius)
    omega = jet(iv.mpf(centre["omega"])+radius)
    step = 2*iv.pi/32
    cells = [jet.variable(iv.mpf([lo(i*step), hi((i+1)*step)])) for i in range(32)]
    profiles = [env["sc"]["profiles"](z) for z in cells]
    a_bar = sum(p["scale"].c[0] for p in profiles)/32
    average_cos = sum((p["scale"]*algebra.trig(2*z, True)).c[0]
                      for p, z in zip(profiles, cells))/(32*a_bar)
    scaled_average_cos = jet(average_cos)/31000
    modulus_rate = h+scaled_average_cos
    w_sup = hi(step*32*iv.exp(iv.mpf(2)/13000)*(1+iv.mpf(upper_abs(average_cos)))/31000)
    w_box = iv.mpf([-w_sup, w_sup])
    regulator = jet(iv.mpf(5)/11)
    beta = jet(iv.mpf(2)/5)
    stored = []
    force_gap = mp.inf
    trace_match = True

    for z, profile in zip(cells, profiles):
        q = list(map(jet.cast, profile["q"][:14]))
        dq = list(map(jet.cast, profile["dz"][:14]))
        scale, volume = profile["scale"], profile["volume"]
        lam_t = h+profile["lamdot"]
        lam_z = -algebra.trig(z)/13000
        velocities = [jet(0) for _ in range(14)]
        for i in (0, 3, 5):
            velocities[i] = 2*lam_t*q[i]
        for i in range(3):
            velocities[6+i] = (profile["vt"][i]-lam_t*profile["vv"][i])/scale
        velocities[9:13] = [profile["ud"], omega+profile["vd"], profile["rd"], profile["psd"]]
        shift, shift_z = [], []
        for row in ordinary["parity_center_coefficients"]:
            poly = sum((jet(row[2*n-2])*algebra.trig(n*z, True)
                        +jet(row[2*n-1])*algebra.trig(n*z) for n in range(1, 17)), jet(0))
            d = [factorial(k)*poly.c[k]+radius for k in range(3)]
            d.extend(iv.mpf([-hi(old_caps[k]), hi(old_caps[k])]) for k in (3, 4, 5))
            shift.append(jet(coefficients=[d[k]/factorial(k) for k in range(ORDER+1)]))
            shift_z.append(jet(coefficients=[d[k+1]/factorial(k) for k in range(ORDER+1)]))

        with first_differential_only(env["D"]):
            raw, lapse = gradients(env, q+velocities+dq+shift+shift_z, set(range(42)) | {48, 49})
        zero = jet(0)
        local = [raw.get(i, zero) for i in range(13)]
        flux = [raw.get(28+i, zero) for i in range(13)]
        lapse_z = -beta*lapse*dq[12]
        local[12] = local[12]-beta*lapse*raw[48]-beta*lapse_z*raw[49]
        flux[12] = flux[12]-beta*lapse*raw[49]
        pi = [raw.get(14+i, zero) for i in range(13)]
        pi_t = [m-derivative(g, jet) for m, g in zip(local, flux)]

        psi_t = velocities[12]
        s = dq[12]
        # The registered raw profile supplies explicit jets of the extra derivative.
        dz2_psi_t = -9*algebra.trig(3*z, True)/47000
        dz_psi_t = -3*algebra.trig(3*z)/47000
        dz_lam_t = -2*algebra.trig(2*z)/31000
        auxiliary_t = -2*lam_t*q[13]-(dz2_psi_t+lam_z*dz_psi_t+dz_lam_t*s)/scale**2

        proper = (psi_t-shift[2]*s)/lapse
        f_value, force, f_ps, norm_y = force_gradient(env, scale, q[6:9], proper, s)
        force_gap = min(force_gap, lo(norm_y))
        alpha = -(proper*f_ps+force[1])
        force_q_t = force[2]*scale*lam_t+sum(force[3+i]*velocities[6+i] for i in range(3))
        energy_t = (proper*(pi_t[12]-3*lam_t*pi[12])/volume
                    -force_q_t-force[1]*dz_psi_t)
        kappa = 1/scale**2
        curvature = (lam_t-shift[2]*lam_z+shift_z[2])/lapse
        clock_flux = regulator*lapse*kappa*(q[13]*derivative(proper, jet)
                     +q[13]*curvature*s-proper*dq[13])
        measure = lapse*volume
        density = (raw[48]-derivative(raw[49], jet))/volume
        current = measure*density
        density_t = (derivative(current*shift[2]+measure*clock_flux, jet)/measure
                     -(3*lam_t-beta*psi_t)*density)
        sigma_t = density_t+energy_t+regulator*q[13]*auxiliary_t

        sigma = density+proper*pi[12]/volume-f_value+regulator*q[13]**2/2

        jacobian = scale/jet(a_bar)
        forcing = profile["lamdot"]-scaled_average_cos
        w = gauge_velocity(jet, forcing, lam_z, w_box)
        dw = forcing-lam_z*w
        qp = [jacobian**power*(vel-w*dq[i]+power*dw*q[i])
              for i, (power, vel) in enumerate(zip(POWERS, velocities))]
        qp[5] = 2*jet(a_bar)**2*modulus_rate
        trace_match = trace_match and qp[0] == qp[3] and qp[1] == zero
        pp = [jacobian**(-1-power)*(pi_t[i]-w*derivative(pi[i], jet)+(-1-power)*dw*pi[i])
              for i, power in enumerate(POWERS)]
        auxiliary_ad = auxiliary_t-w*dq[13]
        sigma_ad = sigma_t-w*derivative(sigma, jet)
        c = curvature*s/volume
        xi_old = jacobian*pp[12]
        stored.append((jacobian, qp, pp, auxiliary_ad, sigma_ad, xi_old, c, alpha))

    xi_mean = sum(cell[5].c[0] for cell in stored)/32
    xi_sup = max(upper_abs(cell[5].c[0]) for cell in stored)
    primitive_sup = hi(iv.pi*iv.mpf(xi_sup)/2)
    totals = {}
    for jacobian, qp, pp, auxiliary_ad, sigma_ad, xi_old, c, alpha in stored:
        primitive = jet(coefficients=[iv.mpf([-primitive_sup, primitive_sup]), xi_old.c[0]-xi_mean,
                                      xi_old.c[1]/2, iv.mpf(0), iv.mpf(0)])
        corrected = sigma_ad-c*primitive-alpha*derivative(qp[12], jet)
        groups = {
            "ordinary_q_rate_H3": (qp[:12], 3),
            "ordinary_pi_rate_H2": (pp[:12], 2),
            "clock_rate_H4": ([qp[12]], 4),
            "clock_pi_rate_H3": ([pp[12]], 3),
            "auxiliary_rate_H3": ([auxiliary_ad], 3),
            "corrected_density_rate_H2": ([corrected], 2),
        }
        for name, (vectors, order) in groups.items():
            totals[name] = totals.get(name, iv.mpf(0))+norm_square(vectors, order, jacobian, jet)/32

    caps = {name: cap(iv.sqrt(sq)) for name, sq in totals.items()}
    # The finite ordinary configuration means and moduli cost at most one
    # extra q norm. The eliminated weighted momentum means cost at most
    # two extra pi norms. Low fast Fourier modes are controlled by H3.
    strong = (sum(caps.values())+caps["ordinary_q_rate_H3"]+2*caps["ordinary_pi_rate_H2"])
    return {
        "exact_prepared_cells_retain_positive_force_and_trace_complement": (
            len(stored) == 32 and force_gap > 0 and trace_match
        ),
        "coordinate_drift_periodic_modulus_and_physical_mean_records_are_finite": (
            lo(a_bar) > 0 and upper_abs(average_cos) < 1 and w_sup < mp.mpf(1)/1000
            and all(mp.isfinite(x) for x in (xi_sup, primitive_sup, upper_abs(xi_mean)))
        ),
        "all_strong_rate_groups_and_finite_partner_cap": (
            len(caps) == 6 and all(value > 0 for value in caps.values()) and 0 < strong < 100*DYADIC
        ),
    }, {
        "scope": "EXACT_PREPARED_STRONG_REFERENCE_RATE_WITH_GAUGE_DENSITY_AND_MEANS",
        "cap_denominator": DYADIC,
        "strong_reference_rate_cap_numerator": strong,
        "rate_norm_caps_numerators": caps,
        "physical_clock_momentum_mean_rate_upper_abs": mp.nstr(upper_abs(xi_mean), 18),
        "clock_momentum_primitive_value_upper_abs": mp.nstr(primitive_sup, 18),
        "coordinate_drift_upper_abs": mp.nstr(w_sup, 18),
        "numerical_duration": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        CAPS, "Analysis/MasterTests/rtau_actual_trace_reconstruction_v1.py",
        GATE + "RES001_RTAU_PREPARED_SOBOLEV_CAPS_V1_REPORT_2026-11-30.md",
        GATE + "RES001_R4C1_RTAU_SPATIAL_GAUGE_V1_REPORT_2026-10-31.md",
        GATE + "RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md",
        GATE + "RES001_RTAU_STRONG_DENSITY_NORMAL_FORM_V1_REPORT_2026-11-03.md",
        GATE + "RES001_R4C1_RTAU_CLOCK_FLUX_V1_REPORT_2026-11-01.md",
    ))
