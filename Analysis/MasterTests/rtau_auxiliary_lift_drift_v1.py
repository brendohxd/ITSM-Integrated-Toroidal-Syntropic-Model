"""Initial auxiliary-rate contributions on the prepared R-tau lifts."""
from fractions import Fraction as Q
import json
from pathlib import Path

import sympy as s

from rtau_component_record_v1 import ROOT, run

SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
BASE = "Analysis/MasterTests/outputs/"
GATE = "Theory/Gates/RES-001/"
SPEC = GATE + "RES001_RTAU_AUXILIARY_LIFT_DRIFT_V1_SPEC_2026-11-27.md"
PARENT = BASE + "rtau_constrained_fast_test_lift_audit_v2_20261127/receipt.json"
MATRIX = BASE + "rtau_density_residual_matrix_v1_20261127/receipt.json"
PIVOT = BASE + "rtau_odd_density_pivot_v2_20261127/receipt.json"
SOLVE = BASE + "rtau_projected_joint_solve_v1_20261125/receipt.json"
ROOT_BOX = BASE + "r4c1_rtau_periodic_inverse_v1_attempt_01/summary.json"
ROOT_CENTRE = BASE + "r4c1_rtau_periodic_numerical_v1_attempt_01/summary.json"
PROFILES = "Analysis/MasterTests/test_01_r4c1_rtau_periodic_numerical_v1.py"
SIGN = GATE + "RES001_RTAU_OBSERVABLE_DRIFT_SIGN_REPAIR_V1_REPORT_2026-11-14.md"
CONTRACT = GATE + "RES001_RTAU_ORDINARY_QUARTIC_PROJECTED_COMPARISON_V2_CONTRACT_2026-11-27.md"


def load(path):
    return json.loads((ROOT / path).read_bytes())


def dyadic(item):
    sign, mantissa, exponent, _ = item
    return (-1)**sign * Q(mantissa) * Q(2)**exponent


def profile_control():
    # Re-evaluate the inherited initial chart rates rather than copying only
    # their documentation. No higher shift derivative is needed here.
    import mpmath as mp
    from r4c1_canonical_density_factory_v1 import prepare

    mp.mp.dps = 85
    mp.iv.dps = 65
    env = prepare()
    interval = mp.iv
    z = interval.mpf(2)*interval.pi*interval.mpf(3)/17
    jet, _ = env["state"](env["J"].variable(z), True, [0, 0, 0])
    tclock = jet[26]
    loga_time = jet[14]/(2*jet[0])
    expected_clock = interval.mpf(1)/5 + interval.cos(3*z)/47000
    expected_clock_z = -3*interval.sin(3*z)/47000
    expected_scale_z = -2*interval.sin(2*z)/31000
    contains_zero = lambda x: x.a <= 0 <= x.b
    return {
        "registered_clock_velocity_and_spatial_derivative_replayed":
            contains_zero(tclock.c[0]-expected_clock) and
            contains_zero(tclock.c[1]-expected_clock_z),
        "registered_spatial_scale_rate_replayed":
            contains_zero(loga_time.c[1]-expected_scale_z),
    }


def exact_controls():
    z, t = s.symbols("z t", real=True)
    F, d, a, H, ps_z, ps_zt = (s.Function(i)(z) for i in ("f", "d", "a", "Lam", "s", "st"))
    D = lambda x: s.diff(x,z)
    v = a**3*(1+3*t*H)
    A = a*(1+t*H)
    B = A  # Equal values and first derivatives at the conformal initial jet.
    ps = ps_z+t*ps_zt
    zeta_map = -(D(B*ps*F)-F*D(A*ps)+D(A*d))/v
    static = zeta_map.subs(t,0)
    coefficient = -(ps_zt*D(F)+D(H)*d)/a**2-2*H*static
    clock_rate_rhs = -D(a*(ps_zt+H*ps_z)*F)+D(a*(ps_zt+H*ps_z))*F-D(a*H*d)
    ordinary = {D(d):-ps_z*D(F)-D(a)*d/a}
    checks = {
        "auxiliary_metric_value_and_first_jet_exact":
            s.expand(s.diff(zeta_map,t).subs(t,0)-coefficient)==0,
        "moving_clock_primitive_source_exact":
            s.simplify((clock_rate_rhs+a*(ps_zt*D(F)+D(H)*d)).subs(ordinary))==0,
        "configuration_free_momentum_partners_have_zero_coefficient_term":
            coefficient.subs({F:0,d:0}).doit()==0,
    }
    # A fixed compatibility direction in the ordinary corrected-density input.
    p, q, r, h = s.symbols("p q r h", nonzero=True)
    ell = s.Matrix([[p,q]])+t*s.Matrix([[r,h]])
    direction = s.Matrix([1,0])
    projected = s.eye(2)-direction*ell/(ell*direction)[0]
    initial = s.Matrix([-q,p])
    derivative = projected.diff(t).subs(t,0)*initial
    checks["resolved_longitudinal_correction_keeps_original_residual_zero"] = (
        s.simplify((ell.subs(t,0)*derivative+ell.diff(t)*initial)[0])==0
    )
    checks["freeze_longitudinal_correction_detected"] = (ell.diff(t)*initial)[0]!=0
    return checks


def harmonic_product(trial):
    # sin(3z) cos(nz) = [sin((3+n)z)+sin((3-n)z)]/2.
    terms = {}
    for n, odd, integer in trial:
        assert odd
        for k in (3+n, 3-n):
            if k:
                j = abs(k)
                terms[j] = terms.get(j, Q(0)) + (-1 if k<0 else 1)*n*Q(integer,2*10**12)
    return terms


def scalar_product(left, right, primitive=False):
    return sum((v*right.get(k,Q(0))/(2*k**(2*primitive))
                for k,v in left.items()),Q(0))


def gram_bounds(polynomials, lo, hi, primitive=False):
    left,right = polynomials
    u = scalar_product(left,left,primitive)
    v = scalar_product(right,right,primitive)
    w = scalar_product(left,right,primitive)
    # Cofactor amplitudes have Euclidean norm sqrt(2).
    low, high = lo*lo/2, hi*hi/2
    return u>low and (u-low)*(v-low)>w*w and u<high and (high-u)*(high-v)>w*w


def calculate():
    checks = exact_controls()
    checks.update(profile_control())
    g = Q(1,13000)
    a_max, a_min = 1/(1-g), 1-g
    inverse_metric = 1/(1-2*g)
    s_time, H_z = Q(3,47000), Q(2,31000)
    trace_error = Q(126,100000)
    clock_norm = Q("0.11726")*Q(load(SOLVE)["details"]["rational_constants"]["auxiliary_gradient"])
    polynomials = [
        harmonic_product(c["trial_coefficients_scaled_by_1e12"])
        for c in load(MATRIX)["details"]["columns"] if c["source"] in ("sin3","sin4")
    ]
    prod_lo,prod_hi = Q("0.148"),Q("0.168")
    prim_lo,prim_hi = Q("0.0247"),Q("0.120")
    checks["correlated_actual_trace_product_gram"] = gram_bounds(polynomials,prod_lo,prod_hi)
    checks["correlated_actual_trace_primitive_gram"] = gram_bounds(polynomials,prim_lo,prim_hi,True)
    coefficient_lo = (1-2*g)*(s_time*(prod_lo-trace_error)-H_z*clock_norm)
    coefficient_hi = inverse_metric*(s_time*(prod_hi+trace_error)+H_z*clock_norm)
    checks["actual_ordinary_auxiliary_coefficient_rate_excludes_zero"] = (
        coefficient_lo>Q("0.0000093") and coefficient_hi<Q("0.000011")
    )

    weight_difference = (1+a_max/a_min)*(a_max-1)
    # The input to the normalized weighted primitive has zero mean by parity.
    # Difference from the unweighted trial includes both geometric and field errors.
    primitive_error = (a_max-1)*s_time*prod_hi + a_max*(s_time*trace_error+H_z*clock_norm)
    reconstructed_lo = (1-weight_difference)*s_time*prim_lo - a_max*primitive_error
    reconstructed_hi = (1+weight_difference)*s_time*prim_hi + a_max*primitive_error
    checks["actual_fixed_trace_clock_rate_nonzero"] = (
        reconstructed_lo>Q("0.00000149") and reconstructed_hi<Q("0.00000776")
    )

    centre = Q(str(load(ROOT_CENTRE)["results"][-1]["H"]))
    root_box = load(ROOT_BOX)
    delta = dyadic(root_box["radius_binary"][1])
    lapse_rate_lo, lapse_rate_hi = Q("0.865"),Q("0.868")
    checks["actual_root_scale_rate_interval"] = (
        centre-delta-Q(1,31000)>lapse_rate_lo and centre+delta+Q(1,31000)<lapse_rate_hi
    )
    fast_error = inverse_metric*(s_time*Q("8.4")+H_z)
    fast_lo = 2*lapse_rate_lo*Q("2.9984")-fast_error
    fast_hi = 2*lapse_rate_hi*Q("4.0016")+fast_error
    checks["actual_raw_quartic_coefficient_rate_bounded"] = fast_lo>Q("5.18") and fast_hi<Q("6.95")

    pivot = load(PIVOT)["details"]["odd_columns"]["sin3"]["longitudinal_pivot"]["endpoints"]
    pivot_lower,pivot_upper = map(dyadic,pivot)
    checks["common_density_pivot_positive_and_bounded"] = (
        pivot_lower>Q("0.000002537") and pivot_upper<Q("0.000023423") and
        1/pivot_lower<Q(394100)
    )
    return checks,{
        "prepared_rate_profiles":{"psi_t":"1/5+cos(3z)/47000","lambda_t":"H+cos(2z)/31000"},
        "coefficient_only_auxiliary_rate":"-2*Lambda*zeta-a^-2*(D psi_t * D f + D Lambda * d)",
        "ordinary_auxiliary_norm_interval":["0.0000093","0.000011"],
        "ordinary_fixed_trace_clock_derivative_rate_norm_interval":["0.00000149","0.00000776"],
        "raw_quartic_auxiliary_norm_interval":["5.18","6.95"],
        "common_longitudinal_reference_input":"corrected density sin(3z), zero other free inputs",
        "inverse_longitudinal_pivot_upper":"394100",
        "longitudinal_rate_correction":"-sin(3z)*ell_t(input)/ell(sin(3z)) at a compatible initial vector",
        "complete_constrained_lift_rate":"OPEN",
        "complete_projected_coupling":"OPEN",
    }


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(MATRIX,PIVOT,SOLVE,ROOT_BOX,ROOT_CENTRE,PROFILES,SIGN,CONTRACT))
