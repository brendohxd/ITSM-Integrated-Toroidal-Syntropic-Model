"""Outward spatial jet and Sobolev caps on the exact prepared root."""
import json
from math import comb, factorial
from pathlib import Path

import mpmath as mp

from r4c1_prepared_operator_factory_v3 import SOURCE, prepare
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).relative_to(ROOT).as_posix()
GATE = "Theory/Gates/RES-001/"
OUT = "Analysis/MasterTests/outputs/"
SPEC = GATE + "RES001_RTAU_PREPARED_SOBOLEV_CAPS_V1_SPEC_2026-11-30.md"
PARENT = OUT + "rtau_planar_variational_limit_audit_v2_20261130/receipt.json"
ROOT_DATA = OUT + "r4c1_rtau_periodic_inverse_v1_attempt_01/summary.json"
CENTRE = OUT + "r4c1_rtau_periodic_numerical_v1_attempt_01/summary.json"
FACTORY = "Analysis/MasterTests/r4c1_prepared_operator_factory_v3.py"
THIRD = OUT + "r4c1_rtau_clock_density_v3_attempt_01/summary.json"
ORDER = 4
DYADIC = 2**24


def lo(value):
    return mp.mpf(value._mpi_[0])


def hi(value):
    return mp.mpf(value._mpi_[1])


def upper_abs(value):
    return max(abs(lo(value)), abs(hi(value)))


def cap(value):
    return int(mp.ceil(hi(value)*DYADIC))


def derivative(jet, jet_type):
    return jet_type(coefficients=[k*jet.c[k] for k in range(1, ORDER+1)]+[mp.iv.mpf(0)])


def gradients(env, values, slots):
    j, d = env["J"], env["D"]
    lapse = env["j"].exp(-env["beta"]*values[12])
    lapse_z = -env["beta"]*lapse*values[40]
    raw = values+[lapse, lapse_z]
    variables = [d.var(q, i) if i in slots else d(j.cast(q)) for i, q in enumerate(raw)]
    y = variables
    lifted = y[:14]+[0, 0]+y[14:28]+[1, 0]+y[28:42]+[0, 0]+y[42:50]
    result = env["density"](lifted)[0]
    return result.g, lapse


def norm_square(fields, order, jacobian, jet_type):
    v = mp.iv.mpf(0)
    for field in fields:
        for k in range(order+1):
            v += comb(order, k)*mp.iv.mpf(upper_abs(field.c[0]))**2
            if k < order:
                field = derivative(field, jet_type)/jacobian
    return v*mp.iv.mpf(hi(jacobian.c[0]))


def calculate():
    env = prepare(order=ORDER)
    iv, jet, algebra = mp.iv, env["J"], env["j"]
    root = json.loads((ROOT/ROOT_DATA).read_bytes())
    clock = json.loads((ROOT/THIRD).read_bytes())
    centre = json.loads((ROOT/CENTRE).read_bytes())["results"][-1]
    error = iv.mpf(1139)/10**8
    root_bound = iv.mpf(mp.mpf(tuple(root["eta_binary"][1]))) / (
        1-iv.mpf(mp.mpf(tuple(root["q_binary"][1])))
    )
    assert hi(root_bound) < lo(error)
    radius = iv.mpf([-1, 1])*error
    third_ceiling = mp.mpf(tuple(clock["whole_circle_third_shift_bound"][1]))
    h = jet(iv.mpf(centre["H"])+radius)
    omega = jet(iv.mpf(centre["omega"])+radius)
    lam = iv.mpf(1)/13000
    normalization = jet(iv.exp(iv.mpf([-hi(lam), hi(lam)])))
    data = []
    sums = {}
    max_derivatives = [mp.mpf(0) for _ in range(6)]
    minimum_force = mp.inf
    minimum_density = mp.inf
    zero_aux = True
    lapse_flux_present = False
    cells = root["cell_enclosures"]
    for index, cell in enumerate(cells):
        assert index == cell["index"] and cell["force_domain_verified"]
        step = 2*iv.pi/len(cells)
        z = jet.variable(iv.mpf([lo(index*step), hi((index+1)*step)]))
        profile = env["sc"]["profiles"](z)
        q = list(map(jet.cast, profile["q"][:14]))
        dq = list(map(jet.cast, profile["dz"][:14]))
        ht = h+profile["lamdot"]
        velocity = [jet(0) for _ in range(14)]
        for k in (0, 3, 5):
            velocity[k] = 2*ht*q[k]
        for k in range(3):
            velocity[6+k] = (profile["vt"][k]-ht*profile["vv"][k])/profile["scale"]
        velocity[9:13] = [profile["ud"], omega+profile["vd"], profile["rd"], profile["psd"]]

        shift_derivatives = []
        for row in root["parity_center_coefficients"]:
            shift_centre = sum((jet(row[2*n-2])*algebra.trig(n*z, True)
                                +jet(row[2*n-1])*algebra.trig(n*z)
                                for n in range(1, 17)), jet(0))
            shift_derivatives.append([factorial(k)*shift_centre.c[k]+radius for k in range(3)]
                                     +[iv.mpf(0) for _ in range(3)])

        def state():
            shift = [jet(coefficients=[row[k]/factorial(k) for k in range(ORDER+1)])
                     for row in shift_derivatives]
            shift_z = [jet(coefficients=[row[k+1]/factorial(k) for k in range(ORDER+1)])
                       for row in shift_derivatives]
            return q+velocity+dq+shift+shift_z

        defect = max(mp.mpf(tuple(row[1])) for row in cell["shift_rows_binary"])
        inverse_error = (15*iv.mpf(defect))/(1-15*iv.mpf(defect))
        for order in (3, 4, 5):
            grad, _ = gradients(env, state(), set(range(42, 48)))
            k = order-2
            force = [factorial(k)*grad.get(42+i, jet(0)).c[k]
                     -factorial(k+1)*grad.get(45+i, jet(0)).c[k+1] for i in range(3)]
            nominal = [diag*f for diag, f in zip((2, 2, -15), force)]
            correction = hi(inverse_error*iv.mpf(max(map(upper_abs, nominal))))
            for row, value in zip(shift_derivatives, nominal):
                enclosure = value+iv.mpf([-correction, correction])
                if order == 3:
                    enclosure = iv.mpf([max(lo(enclosure), -third_ceiling), min(hi(enclosure), third_ceiling)])
                row[order] = enclosure
        for k in range(6):
            max_derivatives[k] = max(max_derivatives[k], *(upper_abs(row[k]) for row in shift_derivatives))

        active = set(range(14, 28)) | {48, 49}
        grad, lapse = gradients(env, state(), active)
        zero_aux = zero_aux and grad.get(27, jet(0)) == jet(0)
        minimum_force = min(minimum_force, lo(env["lastY"][0].c.c[0]))
        pi = [grad.get(14+i, jet(0)) for i in range(13)]
        e_n = grad[48]-derivative(grad[49], jet)
        lapse_flux_present = lapse_flux_present or upper_abs(derivative(grad[49], jet).c[0]) > 0
        rho = e_n/profile["volume"]
        minimum_density = min(minimum_density, lo(rho.c[0]))
        jacobian = profile["scale"]/normalization
        powers = (0, 0, -1, 0, -1, -2, 0, 0, 1, 0, 0, 0, 0)
        aq = [f*jacobian**k for f, k in zip(q, powers)]
        ap = [f*jacobian**(-1-k) for f, k in zip(pi, powers)]
        fields = {
            "ordinary_q_H3": (aq[:12], 3),
            "ordinary_pi_H2": (ap[:12], 2),
            "clock_q_H4": ([q[12]], 4),
            "clock_pi_H3": ([ap[12]], 3),
            "auxiliary_Z_H3": ([q[13]], 3),
            "raw_reconstructed_dust_rho_H2": ([rho], 2),
            "clock_lapse_density_H2": ([lapse*e_n/jacobian], 2),
        }
        cell_norms = {}
        for label, (columns, order) in fields.items():
            sq = norm_square(columns, order, jacobian, jet)
            sums[label] = sums.get(label, iv.mpf(0))+sq/len(cells)
            cell_norms[label] = cap(iv.sqrt(sq))
        data.append({"cell": index, "upper_norm_caps_dyadic": cell_norms})

    caps = {label: cap(iv.sqrt(sq)) for label, sq in sums.items()}
    return {
        "all_original_spatial_cells_and_prior_domain_covered": len(data) == 32 and minimum_force > 0,
        "whole_root_shift_through_five_and_known_third_cap": (
            len(max_derivatives) == 6 and all(mp.isfinite(x) for x in max_derivatives)
            and max_derivatives[3] <= third_ceiling
        ),
        "raw_lapse_flux_is_retained_and_auxiliary_momentum_vanishes": zero_aux and lapse_flux_present,
        "all_adapted_sobolev_caps_finite": len(caps) == 7 and all(v > 0 for v in caps.values()),
    }, {
        "scope": "EXACT_PREPARED_ROOT_ADAPTED_SPATIAL_SOBOLEV_CAPS",
        "cap_denominator": DYADIC,
        "whole_circle_norm_caps_dyadic": caps,
        "shift_component_sup_derivative_caps_dyadic": [cap(iv.mpf(x)) for x in max_derivatives],
        "cell_caps": data,
        "rounded_force_Y_lower": mp.nstr(minimum_force, 16),
        "rounded_rho_interval_minimum": mp.nstr(minimum_density, 16),
        "quantified_time_interval": "OPEN",
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (
        ROOT_DATA, CENTRE, THIRD, SOURCE, FACTORY,
        GATE + "RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_REPORT_2026-11-30.md",
        GATE + "RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_REPORT_2026-11-25.md",
        GATE + "RES001_RTAU_PLANAR_VARIATIONAL_LIMIT_V1_REPORT_2026-11-30.md",
    ))
