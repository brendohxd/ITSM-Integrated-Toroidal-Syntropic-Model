"""Two-way sourced portal response at the old B1 injection event."""

import argparse
import json
from pathlib import Path

import sympy as s

from r4c1_portal_probe_lift_v1 import ROOT, BASE, FINITE, digest, load, snapshot, clean


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_R4C1_PORTAL_RETARDED_JET_V1_SPEC_2026-11-28.md"
LIFT_SOURCE = "Analysis/MasterTests/r4c1_portal_probe_lift_v1.py"
LIFT = BASE + "r4c1_portal_probe_lift_v1_20261127/receipt.json"


def event():
    import test_01_r4c1_g3n5_nonzero_characteristic_v1 as parent

    old = parent.old
    checks = old.common.Checks()
    op = old.Operator(checks)
    seed = dict(op.initial_sub)
    seed[op.bg[1]] = s.sqrt(s.Rational(3469,4620))
    return parent,op,checks,seed


def readouts(op,names):
    u,v = op.bg[2],op.bg[4]
    sigma = s.sqrt(u*u+v*v)
    R = s.zeros(2,len(names))
    R[0,names.index("du")] = u/sigma
    R[0,names.index("dv")] = v/sigma
    R[1,names.index("dr")] = 1
    return sigma,R


def record(calculate,source,parent,extra):
    parser = argparse.ArgumentParser()
    options = parser.add_mutually_exclusive_group(required=True)
    options.add_argument("--out",type=Path)
    options.add_argument("--replay",type=Path)
    args = parser.parse_args()
    pins = dict(load(parent)["source_pins"])
    for rel in (parent,source,SPEC,LIFT_SOURCE,*extra):
        found = digest(ROOT/rel)
        assert rel not in pins or pins[rel]==found,rel
        pins[rel] = found
    preimage = snapshot(pins)
    checks,details = calculate()
    checks["pinned_inputs_sidecars_and_mtimes_preserved"] = snapshot(pins)==preimage
    results = {
        "checks":[{"name":key,"passed":bool(value)} for key,value in checks.items()],
        "details":details,"source_pins":pins,
        "scope":"OLD_B1_CONDITIONAL_RETARDED_INJECTION_EVENT_ELL4",
        "finite_time_kernel":"OPEN","physical_response_window":"OPEN",
        "physics_pass":False,"gate_effect":"NONE","review_status":"DEFERRED",
    }
    raw = (json.dumps(results,sort_keys=True,indent=2)+"\n").encode("utf-8")
    if args.out:
        args.out.mkdir(parents=True,exist_ok=False)
        path = args.out/"receipt.json"
        path.write_bytes(raw)
        Path(str(path)+".sha256").write_text(digest(path)+"\n",encoding="ascii")
    else:
        assert (args.replay/"receipt.json").read_bytes()==raw,"Replay differs"
    failed = [name for name,passed in checks.items() if not passed]
    print(json.dumps({"checks":len(checks),"failed":failed,"pins":len(pins),"replay":bool(args.replay),
                      "finite_time_kernel":"OPEN"}))
    assert not failed,failed


def encode(matrix):
    return [[str(x) for x in row] for row in matrix.tolist()]


def calculate():
    parent,op,checks,seed = event()
    lift = load(LIFT)["details"]
    names = lift["reduced_coordinate_order"]
    rg = s.Symbol("ell",positive=True)
    loc = {**op.sy,"ell":rg,"sqrt":s.sqrt,"I":s.I}
    archived = load(FINITE+"matrices.json")
    M = parent.import_matrix(archived["full_generator"],loc).subs(rg,4)
    n = len(names)
    assert n==10
    action_q,action_v = M[n:,:n],M[n:,n:]
    kick = s.Matrix([[s.sympify(v) for v in row[:2]] for row in lift["reduced_acceleration_columns"]])
    q0 = s.zeros(n,2)
    v0 = kick

    def at(x):
        return clean(x.subs(seed))

    sigma,R = readouts(op,names)
    R0,R1 = at(R),at(op.dtm(R))
    R2 = at(op.dtm(op.dtm(R)))
    A,E = at(action_q),at(action_v)
    E1v = at(op.dtm(action_v*v0))
    q2 = clean(E*v0)
    q3 = clean(A*v0+E1v+E*q2)
    jets = [
        R0*q0, clean(R0*v0),
        clean(R0*q2+2*R1*v0),
        clean(R0*q3+3*R1*q2+3*R2*v0),
    ]
    gamma = s.Rational(3,7)*sigma*op.bg[6]
    g0 = s.simplify(gamma.subs(seed))
    g1 = s.simplify(op.dt(gamma).subs(seed))
    # All lower derivatives of the difference vanish because the only
    # changed block is E0 and its initial value is matched. At order
    # four the original acceleration equation gives 2*A_dot*v0.
    cross = s.Matrix([[0,1],[1,0]])
    inv_displacement = R0*kick
    d4 = clean(-2*g1*inv_displacement*cross*inv_displacement)
    source_n = s.Matrix(lift["clock_current_density_rate_columns"]).applyfunc(s.sympify)[:,:2]
    source_f = s.Matrix(lift["clock_current_flux_rate_columns"]).applyfunc(s.sympify)[:,:2]
    return {
        "original_general_mode_generator_is_position_velocity":M[:n,:]==s.zeros(n).row_join(s.eye(n)),
        "verified_relational_unit_impulses_in_same_basis":inv_displacement==s.eye(2),
        "moving_radial_map_actually_changes_at_injection":R1!=s.zeros(2,n),
        "retarded_same_event_displacement_zero_and_cross_velocity_zero":
            jets[0]==s.zeros(2) and jets[1]==s.eye(2),
        "shared_sourced_clock_ledger_retained_at_injection":
            source_n==s.Matrix([[0,-s.Rational(5,4)]]) and source_f==s.zeros(1,2),
        "bare_portal_value_and_same_action_rate":g0==s.Rational(3,7) and g1==s.Rational(3,28),
        "matched_strength_control_first_difference_is_fourth_derivative":
            d4==-s.Rational(3,14)*cross,
    },{
        "observation_time_retarded_jets_order_0_to_3":list(map(encode,jets)),
        "moving_radial_readout_gradient_at_event":encode(R1),
        "frozen_radial_map_third_derivative":encode(clean(R0*q3)),
        "initial_sourced_number_rate":encode(source_n),"initial_sourced_flux_rate":encode(source_f),
        "bare_portal_strength":str(g0),"bare_portal_strength_rate":str(g1),
        "candidate_minus_constant_control_derivative4":encode(d4),
        "continued_ledger_work_and_diagonal_matching":"OPEN",
    }


if __name__=="__main__":
    record(calculate,SELF,LIFT,(FINITE+"matrices.json",))
