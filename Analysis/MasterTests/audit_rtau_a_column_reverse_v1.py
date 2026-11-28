"""Test the differentiated canonical pairing and full reverse map independently."""

from fractions import Fraction as Q
import json
from pathlib import Path

import mpmath as mp
import sympy as s

from rtau_actual_auxiliary_oracle_v1 import endpoint, rational
from rtau_compensated_trace_rate_v2 import decode
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SOURCE = "Analysis/MasterTests/rtau_a_column_reverse_v1.py"
SPEC = "Theory/Gates/RES-001/RES001_RTAU_A_COLUMN_REVERSE_V1_SPEC_2026-11-28.md"
BASE = "Analysis/MasterTests/outputs/"
PARENT = BASE + "rtau_a_column_reverse_v1_20261128/receipt.json"
QCO = BASE + "rtau_quartic_cofactor_v1_20261128/receipt.json"
PAIR = BASE + "rtau_density_symplectic_pair_v2_20261127/receipt.json"
FAST = BASE + "rtau_constrained_fast_test_lift_v2_20261127/receipt.json"
iv = mp.iv


def details(name):
    return json.loads((ROOT/name).read_bytes())["details"]


def moving_fixture():
    J2 = s.Matrix([[0,1],[-1,0]])
    J = s.diag(J2,J2)
    e = s.eye(4)
    O = e[:,0].row_join(2*e[:,1])
    F = e[:,2].row_join(3*e[:,3])
    Hdrift = s.zeros(4)
    Hdrift[0,2] = Hdrift[2,0] = s.Rational(5,7)
    drift = J*Hdrift
    t = s.Symbol("t")
    moving = e+t*drift
    H = s.Matrix([[2,1,3,4],[1,3,5,2],[3,5,6,0],[4,2,0,7]])
    generator = J*H
    forward = F.T*J*(generator*O-drift*O)
    reverse = O.T*J*(generator*F-drift*F)
    Mf = (F.T*J*F).inv()*forward
    Mo = (O.T*J*O).inv()*reverse
    return {
        "fixture_moving_frames_remain_symplectically_orthogonal_exactly":
            s.expand((moving*F).T*J*(moving*O))==s.zeros(2)
            and s.expand(moving.T*J*moving)==J,
        "reverse_pairing_transposes_with_first_jet_drift":reverse==forward.T,
        "freezing_only_reverse_projection_breaks_pairing_reciprocity":
            O.T*J*generator*F!=forward.T,
        "freezing_both_projections_still_changes_the_actual_entries":F.T*J*generator*O!=forward,
        "correct_rate_weights_reject_naive_reverse_transpose":
            Mo!=Mf.T and (O.T*J*O)*Mo==((F.T*J*F)*Mf).T,
    }


def cofactor_and_support_controls():
    p,q,pt,qt = s.symbols("p q pt qt", real=True)
    ell,ell_t = s.Matrix([p,q]),s.Matrix([pt,qt])
    shift = s.Matrix([q,-p])
    unscaled = s.Matrix([qt,-pt])-ell.dot(ell_t)*shift/ell.dot(ell)
    derivative = -ell_t.dot(shift)*ell/ell.dot(ell)
    b,c,d = s.symbols("b c d")
    assert len({0,3,12}&{2,4,5})==0
    P = s.zeros(13,1)
    P[2],P[4],P[5] = b,c,d
    R = s.zeros(13,1)
    R[0],R[3],R[12] = b,c,d
    return {
        "actual_configuration_and_eliminated_momentum_slot_disjointness":P.dot(R)==0,
        "normalized_quartic_cofactor_cancels_mean_to_first_order":
            all(s.cancel(v)==0 for v in unscaled-derivative)
            and s.cancel(shift.dot(derivative))==0
            and s.cancel(ell_t.dot(shift)+ell.dot(derivative))==0,
    }


def get_interval(obj):
    return decode(obj["endpoints"])


def inside(inside, outside):
    return endpoint(outside,0)<=endpoint(inside,0) and endpoint(inside,1)<=endpoint(outside,1)


def calculate():
    mp.mp.dps,iv.dps=100,60
    data = details(PARENT)
    forward = [[get_interval(value) for value in row] for row in data["forward_pairing"]]
    reverse = [[get_interval(value) for value in row] for row in data["reverse_pairing"]]
    os = [iv.mpf(x) for x in details(PAIR)["symplectic_pairing_interval"]]
    fs = [iv.mpf(x) for x in details(FAST)["ordinary_orthogonalized_pairing_interval"]]
    w = iv.mpf([endpoint(os[0],0),endpoint(os[1],1)])
    k = iv.mpf([endpoint(fs[0],0),endpoint(fs[1],1)])
    recalc = {
        "forward": [[-x/k for x in forward[1]],[x/k for x in forward[0]]],
        "reverse": [[-x/w for x in reverse[1]],[x/w for x in reverse[0]]],
    }
    rounding = iv.mpf("1e-60")*iv.mpf([-1,1])
    expected = {key:[[get_interval(x)+rounding for x in row]
                     for row in data[key+"_projected_coordinates"]] for key in recalc}
    caps = data["first_jet_caps"]
    co = details(QCO)
    lo = endpoint(get_interval(co["quartic_probe_columns"]["cos3"]["longitudinal_mean"]),0)
    derivative = iv.mpf(caps["F_mean_rate_before_cofactor_abs"])/(iv.sqrt(2)*iv.mpf(lo))
    checks = moving_fixture() | cofactor_and_support_controls()
    checks.update(
        reported_reverse_canonical_intervals_are_exact_forward_transpose=(
            data["reverse_pairing"]==list(map(list,zip(*data["forward_pairing"])))),
        actual_rate_coordinate_enclosures_match_separate_symplectic_forms=all(
            inside(value,expected[key][i][j])
            for key,mat in recalc.items() for i,row in enumerate(mat) for j,value in enumerate(row)),
        quartic_first_jet_corrects_nontrivial_actual_cofactor=(
            lo>0 and endpoint(derivative,1)<
            mp.mpf(caps["F_normalized_clock_gradient_L2_rate"])+mp.mpf("1e-6")),
        certified_nonzero_canonical_entry_reciprocates_in_same_prepared_scope=(
            endpoint(forward[0][1],0)>0 and endpoint(reverse[1][0],0)>0),
        physical_time_domain_not_inferred=(
            data["off_plane_and_evolving_domain"]==data["full_cross_block"]=="OPEN"),
    )
    return checks,{"scope":"ACTUAL_PREPARED_PROJECTION_AND_MOVING_REVERSE_IDENTITY",
                   "finite_time_domain":"OPEN"}


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,(SOURCE,QCO,PAIR,FAST))
