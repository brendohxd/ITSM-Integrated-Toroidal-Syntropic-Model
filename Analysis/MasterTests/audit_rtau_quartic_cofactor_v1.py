"""Independent exact cofactor extrema and signed action pairing audit."""

from fractions import Fraction as Q
import json
from pathlib import Path

import mpmath as mp
import sympy as s

from rtau_actual_auxiliary_oracle_v1 import endpoint, rational
from rtau_actual_trace_reconstruction_v1 import radius, report
from rtau_compensated_trace_rate_v2 import decode
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
BASE = "Analysis/MasterTests/outputs/"
SPEC = "Theory/Gates/RES-001/RES001_RTAU_QUARTIC_COFACTOR_V1_SPEC_2026-11-28.md"
PARENT = BASE + "rtau_quartic_cofactor_v1_20261128/receipt.json"
SOURCE = "Analysis/MasterTests/rtau_quartic_cofactor_v1.py"
PIVOT = BASE + "rtau_odd_density_pivot_v2_20261127/receipt.json"
SOLVE = BASE + "rtau_projected_joint_solve_v1_20261125/receipt.json"
ACTION = BASE + "rtau_b_action_column_audit_v2_20261127/receipt.json"
iv = mp.iv


def details(name):
    return json.loads((ROOT/name).read_bytes())["details"]


def fraction(bits):
    sign, mantissa, exponent, _ = bits
    return (-1 if sign else 1)*Q(mantissa)*Q(2)**exponent


def qbounds(obj):
    return tuple(map(fraction,obj["endpoints"]))


def interval(obj):
    return decode(obj["endpoints"])


def frac(x):
    return rational(x.numerator,x.denominator)


def enclosure(bounds):
    left,right = map(frac,bounds)
    return iv.mpf([endpoint(left,0),endpoint(right,1)])


def candidate_extrema(x_bounds,y_bounds):
    """All edge stationary points and the only possible interior one."""
    candidates = [(x,y) for x in x_bounds for y in y_bounds]
    for y in y_bounds:
        x = Q(4,3)*y
        if x_bounds[0]<=x<=x_bounds[1]:
            candidates.append((x,y))
    for x in x_bounds:
        y = Q(4,3)*x
        if y_bounds[0]<=y<=y_bounds[1]:
            candidates.append((x,y))
    if x_bounds[0]<=0<=x_bounds[1] and y_bounds[0]<=0<=y_bounds[1]:
        candidates.append((Q(0),Q(0)))
    return candidates


def extremal_overlap(ordinary, quartic):
    x = qbounds(ordinary["sin3"]["longitudinal_pivot"])
    y = qbounds(quartic["cos3"]["longitudinal_mean"])
    assert x[0]>0 and y[0]>0
    a = qbounds(ordinary["sin4"]["longitudinal_pivot"])
    b = qbounds(quartic["cos4"]["longitudinal_mean"])
    ratios = [(min(a0/u for a0 in r for u in v),max(a0/u for a0 in r for u in v))
              for r,v in ((a,x),(b,y))]
    candidates = candidate_extrema(*ratios)
    vals = [frac(Q(1,4)+x*y/3)/iv.sqrt(frac((1+x*x)*(1+y*y))) for x,y in candidates]
    return iv.mpf([min(endpoint(z,0) for z in vals),max(endpoint(z,1) for z in vals)]),len(vals)


def calculate():
    mp.mp.dps,iv.dps = 100,60
    run_parent = details(PARENT)
    qcols = run_parent["quartic_probe_columns"]
    old = details(PIVOT)["odd_columns"]
    F, n = extremal_overlap(old,qcols)
    f_l2 = iv.mpf(run_parent["actual_quartic_trace_L2_upper"])
    aux = frac(Q(details(SOLVE)["rational_constants"]["auxiliary_gradient"]))
    correction = rational(13000,12999)*f_l2*aux*iv.mpf(".11726")/iv.mpf(".0573")
    overlap = F+radius(correction)
    action = iv.mpf(details(ACTION)["clock_overlap_coefficient"])*overlap
    action += radius(iv.mpf(run_parent["B_configuration_remainder_upper"]))
    primary_sign = interval(run_parent["B_configuration_pairing"])
    z = s.Symbol("z",real=True)
    p, a, f = [s.Function(name)(z) for name in ("P","a","f")]
    R = (a.diff(z)*p-a*p.diff(z))/2
    check_ibp = s.expand(R*f + (a*p*f).diff(z)/2 -
                       (a.diff(z)*p*f + a*p*f.diff(z)/2)) == 0
    x,y = s.symbols("x y",real=True)
    metric = (s.Rational(1,4)+x*y/3)/s.sqrt((1+x*x)*(1+y*y))
    edge = s.simplify(s.diff(metric,x)*(1+x*x)**s.Rational(3,2)*s.sqrt(1+y*y))
    edge_y = s.simplify(s.diff(metric,y)*(1+y*y)**s.Rational(3,2)*s.sqrt(1+x*x))
    source = s.cos(3*z) + s.cos(4*z)
    chi = s.sin(3*z)/3 + s.sin(4*z)/4
    symbolic = s.expand(chi.diff(z)-source)==0 and s.integrate(chi,(z,-s.pi,s.pi))==0

    # Independently evaluate the error transfer and the two rational trace
    # trial norms. The tiny slack covers outward decimal displays only.
    gain = frac(Q(details(SOLVE)["rational_constants"]["normalized_projected_green"]))
    factor = iv.exp(rational(4,13000))*(1+rational(1,13000))
    norm_sq = iv.mpf(0)
    transport = []
    for data in qcols.values():
        coeff = [Q(x,10**12) for x in data["trial_scaled_by_1e12"]]
        error = iv.mpf(data["trace_H1_error_upper"])
        transferred = factor*gain*iv.mpf(data["projected_defect_L2_upper"])/iv.sqrt(2)
        transport.append(endpoint(transferred,1) < endpoint(error+iv.mpf("1e-12"),0))
        size2 = sum((1+n*n)*c*c/2 for n,c in enumerate(coeff,1))
        norm_sq += (iv.sqrt(frac(size2))+error)**2
    checks = {
        "exact_edge_stationary_equations":edge==y/3-x/4 and edge_y==x/3-y/4,
        "independent_periodic_longitudinal_mean_identity":check_ibp,
        "retained_constant_clock_term_has_exact_primitive":symbolic,
        "same_positive_orientation_for_both_cofactors":endpoint(F,0)>0,
        "trace_residual_transfer_and_combined_H1_cap":all(transport) and
            endpoint(iv.sqrt(2*norm_sq),1)<mp.mpf(run_parent["actual_quartic_trace_H1_upper"])+mp.mpf("1e-12"),
        "exact_extrema_keep_signed_B_lower_bound_positive":endpoint(action,0)>0,
        "independent_signed_interval_overlaps_primary":
            max(endpoint(action,0),endpoint(primary_sign,0))<=min(endpoint(action,1),endpoint(primary_sign,1)),
        "full_cross_block_kept_open":run_parent["full_cross_block"]=="OPEN",
    }
    return checks,{
        "candidate_extrema_checked":n,"clock_overlap":report(overlap),
        "B_config_signed_canonical_pairing":report(action),
        "full_cross_block":"OPEN",
    }


if __name__ == "__main__":
    run(calculate,SELF,SPEC,PARENT,(SOURCE,PIVOT,SOLVE,ACTION))
