"""Enclose the prepared initial clock gradient and one original range defect."""

from fractions import Fraction
from pathlib import Path
import json

import mpmath as mp
import sympy as sp

from r4c1_canonical_density_factory_v1 import prepare
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ACTUAL_AUXILIARY_ORACLE_V1_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_projected_joint_solve_v1_20261125/receipt.json"
PROFILE = "Analysis/MasterTests/test_01_r4c1_rtau_periodic_numerical_v1.py"
FACTORY = "Analysis/MasterTests/r4c1_canonical_density_factory_v1.py"
WEAK_OWNER = "Theory/Gates/RES-001/RES001_RTAU_WEAK_JOINT_RANGE_V2_REPORT_2026-11-25.md"
DENSITY_OWNER = "Theory/Gates/RES-001/RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md"
iv = mp.iv


def rational(numerator, denominator):
    return iv.mpf(numerator) / denominator


def endpoint(value, index):
    return mp.mpf(value._mpi_[index])


def upper_abs(value):
    return iv.mpf(max(abs(endpoint(value, 0)), abs(endpoint(value, 1))))


def interval_hull(values):
    return iv.mpf([min(endpoint(x, 0) for x in values), max(endpoint(x, 1) for x in values)])


def contains(interval, value):
    return endpoint(interval, 0) <= endpoint(value, 0) and endpoint(value, 1) <= endpoint(interval, 1)


def bytes_for_interval(value):
    return [list(x) for x in value._mpi_]


def coefficients(z):
    """Use the fixed configuration profiles in the original periodic chart."""
    lam = iv.cos(z) / 13000
    lam_z = -iv.sin(z) / 13000
    psi = (iv.cos(z) / 29 + iv.cos(2*z) / 31) / 1000
    psi_z = (-iv.sin(z) / 29 - 2*iv.sin(2*z) / 31) / 1000
    psi_zz = (-iv.cos(z) / 29 - 4*iv.cos(2*z) / 31) / 1000
    a = iv.exp(lam)
    v = iv.exp(3*lam)
    lap = iv.exp(-2*lam) * (psi_zz + lam_z*psi_z)
    lapse = iv.exp(-rational(2, 5)*psi)
    nz_integrand = -lapse*iv.exp(-2*lam)*psi_z*(rational(2, 5)*psi_z + 3*lam_z)
    return a, v, lap, a*psi_z, lapse, nz_integrand


def cell_grid(count):
    for index in range(count):
        start = 2*iv.pi*index/count
        stop = 2*iv.pi*(index+1)/count
        yield iv.mpf([endpoint(start, 0), endpoint(stop, 1)])


def mean_enclosure(intervals):
    return sum(intervals, iv.mpf(0))/len(intervals)


def projected_gradient(sources, inverse_flux_coefficients):
    """Integrate from z=0, then impose the zero mean of the clock gradient."""
    count = len(sources)
    mean = mean_enclosure(sources)
    step = 2*iv.pi/count
    partial_step = iv.mpf([0, endpoint(step, 1)])
    accumulated = iv.mpf(0)
    primitive_cells = []
    for source in sources:
        projected = source - mean
        primitive_cells.append(accumulated + partial_step*projected)
        accumulated += step*projected
    weighted_primitive = [u*p for u, p in zip(inverse_flux_coefficients, primitive_cells)]
    constant = -mean_enclosure(weighted_primitive)/mean_enclosure(inverse_flux_coefficients)
    return mean, constant, [u*(p+constant) for u, p in zip(inverse_flux_coefficients, primitive_cells)]


def calculate():
    mp.mp.dps = 100
    iv.dps = 60
    b = rational(5, 11)
    parent = json.loads((ROOT/PARENT).read_text(encoding="utf-8"))
    bounds = parent["details"]["rational_constants"]
    checks = {"parent_checks_verified": all(x["passed"] for x in parent["checks"])}

    def bound(name):
        value = Fraction(bounds[name])
        return rational(value.numerator, value.denominator)

    # Verify the trace/volume derivative and the periodic correction formula
    # independently of the interval evaluator.
    z, t = sp.symbols("z t", real=True)
    lam, psi, f = [sp.Function(name)(z) for name in ("lam", "psi", "f")]
    a, v = sp.exp(lam), sp.exp(3*lam)
    lap_t = sp.diff(a*(1+t*f)*sp.diff(psi, z), z)/(v*(1+t*f))
    trace = sp.diff(a*f*sp.diff(psi, z), z)/v - f*lap_t.subs(t, 0)
    checks["exact_auxiliary_trace_identity"] = sp.simplify(sp.diff(lap_t, t).subs(t, 0)-trace) == 0
    weight = sp.exp(-2*lam-sp.Rational(2, 5)*psi)
    direct = -weight*(sp.diff(psi,z,2)+sp.diff(lam,z)*sp.diff(psi,z))
    integrated = -weight*sp.diff(psi,z)*(sp.Rational(2, 5)*sp.diff(psi,z)+3*sp.diff(lam,z))
    checks["exact_off_range_charge_integrand"] = sp.simplify(direct-integrated+sp.diff(weight*sp.diff(psi,z),z)) == 0

    env = prepare()
    for numerator in (2, 5, 8, 13):
        angle = rational(numerator, 7)
        y, _ = env["state"](env["J"].variable(angle), True, [0, 0, 0])
        lapse, volume, _, inverse_metric, _ = env["geometry"](y[:14], y[28:42])
        flux_coefficient = volume*inverse_metric[2][2]
        measured = (flux_coefficient.c[0], volume.c[0],
                    (flux_coefficient*y[40]).c[1]/volume.c[0],
                    (flux_coefficient*y[40]).c[0], lapse.c[0])
        explicit = coefficients(angle)[:5]
        checks[f"canonical_geometry_point_{numerator}_over_7"] = all(
            endpoint(x-y, 0) <= 0 <= endpoint(x-y, 1)
            and endpoint(upper_abs(x-y), 1) < mp.mpf("1e-44")
            for x,y in zip(measured, explicit))
        checks[f"canonical_auxiliary_background_point_{numerator}_over_7"] = (
            endpoint(upper_abs(y[13].c[0]+explicit[2]), 1) < mp.mpf("1e-44"))

    flat_z = list(cell_grid(512))
    flat_mean, flat_k, flat_gradient = projected_gradient(
        [-rational(1, 4)-iv.sin(3*x) for x in flat_z], [iv.mpf(1)]*512)
    checks["flat_exact_mean_and_nonzero_primitive_constant"] = (
        contains(flat_mean, -rational(1,4)) and contains(flat_k, rational(1,3))
        and not contains(flat_k, iv.mpf(0)))
    checks["flat_exact_gradient_all_cells"] = all(
        contains(estimate, iv.cos(3*angle)/3)
        for estimate, angle in zip(flat_gradient, flat_z))
    checks["flat_omitted_constant_would_shift_mean_gradient"] = endpoint(flat_k, 0) > 0

    lam_bound = rational(1, 13000)
    volume_max = iv.exp(3*lam_bound)
    inverse_a = iv.exp(lam_bound)
    a_min = iv.exp(-lam_bound)
    dz_bound = (rational(1, 29)+rational(2,31))/1000
    dzz_bound = (rational(1, 29)+rational(4,31))/1000
    lap_abs = iv.exp(2*lam_bound)*(dzz_bound+lam_bound*dz_bound)
    source_l2 = rational(3,4)  # sqrt((1/4)^2 + mean(cos(3z)^2))
    rw_hminus1 = b*lap_abs*source_l2
    external_gradient = inverse_a*volume_max*source_l2

    # Explicit safe factors for conversion of the scalar H1, scalar L2
    # gradients and H^-1 source between the original and adapted charts.
    chart = iv.mpf(2)
    checks["chart_transport_factors_cover_both_directions"] = endpoint(
        iv.exp(4*lam_bound)*(1+lam_bound), 1) < 2
    trace_h1 = chart*bound("joint_green")*(
        chart*rw_hminus1 + bound("clock_feedback")*chart*external_gradient)
    mean_correction = volume_max*lap_abs*trace_h1
    radius = endpoint(mean_correction, 1)
    correction = iv.mpf([-radius,radius])
    resolutions = {}
    for count in (256,512):
        angles = list(cell_grid(count))
        profiles = [coefficients(angle) for angle in angles]
        sources = [-profile[1]*(rational(1,4)+iv.cos(3*angle))
                   for angle, profile in zip(angles, profiles)]
        g_mean, k, gradient = projected_gradient(sources, [1*p[0]**-1 for p in profiles])
        original_mean = g_mean+correction
        nz_mean = mean_enclosure([p[5] for p in profiles])
        original_i_correction = -b*original_mean*nz_mean
        checks[f"original_auxiliary_row_excludes_zero_{count}"] = endpoint(original_mean,1) < 0
        checks[f"projected_gradient_zero_mean_enclosed_{count}"] = contains(
            mean_enclosure(gradient), iv.mpf(0))
        checks[f"original_I_correction_is_nonzero_{count}"] = endpoint(original_i_correction,1) < 0
        resolutions[str(count)] = {
            "source_mean": bytes_for_interval(g_mean),
            "clock_flux_constant_at_zero_trace": bytes_for_interval(k),
            "clock_gradient_at_zero_trace_hull": bytes_for_interval(interval_hull(gradient)),
            "original_auxiliary_mean": bytes_for_interval(original_mean),
            "original_auxiliary_mean_display": str(original_mean),
            "original_local_auxiliary_row_positive_lower_bound": str(
                endpoint(-original_mean/volume_max,0)),
            "off_range_correction_to_mean_original_I": bytes_for_interval(original_i_correction),
            "off_range_correction_to_mean_original_I_display": str(original_i_correction),
        }
    checks["strictly_positive_flux_coefficient"] = endpoint(a_min,0) > 0
    return checks, {
        "analysis": "ACTUAL_INITIAL_AUXILIARY_SECTOR",
        "frozen_zeta_original_chart": "1/4 + cos(3*z)",
        "datum_disposition": "REJECTED_BY_ORIGINAL_AUXILIARY_ROW",
        "trace_h1_upper": str(endpoint(trace_h1,1)),
        "unknown_trace_mean_contribution_upper": str(radius),
        "rows_evaluated": ["auxiliary"],
        "other_five_total_residuals": "OPEN",
        "full_coefficient_oracle": "OPEN",
        "resolutions": resolutions,
    }


if __name__ == "__main__":
    run(calculate, SELF, SPEC, PARENT, (PROFILE, FACTORY, WEAK_OWNER, DENSITY_OWNER))
