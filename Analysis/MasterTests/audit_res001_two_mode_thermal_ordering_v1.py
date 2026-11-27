"""Exact steady covariance and Gaussian correlation ledger controls."""

import argparse
from fractions import Fraction as Q
import json
from math import exp, log
from pathlib import Path

import sympy as s

from res001_two_mode_thermal_ordering_v1 import ROOT, SPEC, digest


PARENT = "Analysis/MasterTests/outputs/res001_two_mode_thermal_ordering_v1_20261127/receipt.json"
SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()


def audit():
    data = json.loads((ROOT/PARENT).read_bytes())
    d = data["details"]
    # Solve the independent three scalar momentum-covariance equations
    # at the frozen parameters. q covariance=P/4; the skew mixed
    # covariance vanishes in the stationary first-moment equations.
    u,v,w = s.symbols("P11 P22 P12")
    exact = s.solve([2*w-2*u+4,-2*w-2*v+2,v-u-2*w],(u,v,w))
    hot,cold,cross = (Q(exact[key]) for key in (u,v,w))
    det = hot*cold-cross**2
    target_ratio = hot/2
    other_ratio = cold
    correlation_ratio = hot*cold/det
    joint_ratio = det/2
    # Entropy changes and mutual information are logarithms of the
    # exact rational ratios, so the ledger and its signs are exact.
    checks = {
        "unique_stationary_scalar_solution":len(exact)==3 and (hot,cold,cross)==(Q(7,4),Q(5,4),-Q(1,4)),
        "positive_stationary_covariance":hot>0 and det>0,
        "local_entropy_down_joint_entropy_up":target_ratio<1<joint_ratio and other_ratio>1,
        "correlation_ledger_with_nonzero_mutual_information":
            target_ratio*other_ratio/correlation_ratio==joint_ratio and correlation_ratio>1,
        "steady_entropy_production_positive_with_balanced_heat":
            (2-hot)+(1-cold)==0 and -(2-hot)/2-(1-cold)==Q(1,8),
        "equilibrium_control_has_higher_coherence_at_zero_throughput":
            1<hot<2 and d["equal_temperature"]["stationary_entropy_production_rate"]==0,
        "independent_steady_phase_observable_matches_receipt":
            abs(exp(-float(hot)/2)-d["driven"]["stationary_phase_coherence"])<1e-12,
        "ordinary_control_matches_candidate":
            data["ordinary_control_reproduces_candidate"] and all(x["passed"] for x in data["checks"]),
    }
    return checks, {
        "target_entropy_ratio":str(target_ratio),"other_entropy_ratio":str(other_ratio),
        "mutual_information_ratio":str(correlation_ratio),"joint_entropy_ratio":str(joint_ratio),
        "target_entropy_change":round(log(float(target_ratio)),12),
        "other_entropy_change":round(log(float(other_ratio)),12),
        "mutual_information_change":round(log(float(correlation_ratio)),12),
        "joint_entropy_change":round(log(float(joint_ratio)),12),
        "entropy_accounting_scope":"GAUSSIAN_MODE_SUBSYSTEMS_FIXED_BATHS",
    }


def main():
    ap = argparse.ArgumentParser()
    command = ap.add_mutually_exclusive_group(required=True)
    command.add_argument("--out",type=Path)
    command.add_argument("--replay",type=Path)
    args = ap.parse_args()
    parent = json.loads((ROOT/PARENT).read_bytes())
    pins = parent["source_pins"]|{name:digest(ROOT/name) for name in (SELF,SPEC,PARENT)}
    snapshot = {}
    for name,expected in pins.items():
        p = ROOT/name
        side = Path(str(p)+".sha256")
        assert digest(p)==expected,name
        if side.exists():
            assert side.read_text().split()[0]==expected,name
        for f in (p,side) if side.exists() else (p,):
            snapshot[f] = digest(f),f.stat().st_mtime_ns
    checks,details = audit()
    checks["all_source_sidecar_bytes_and_timestamps_preserved"] = all(
        saved==(digest(f),f.stat().st_mtime_ns) for f,saved in snapshot.items())
    data = {
        "kind":"RES001_TWO_MODE_THERMAL_ORDERING_AUDIT_V1",
        "scope":"EXACT_STEADY_GAUSSIAN_LEDGER_CONTROL",
        "checks":[{"name":k,"passed":bool(v)} for k,v in checks.items()],
        "details":details,"source_pins":pins,"physics_pass":False,"gate_effect":"NONE",
        "review_status":"DEFERRED","Rule9_cleared":False,
    }
    body = (json.dumps(data,sort_keys=True,indent=2,allow_nan=False)+"\n").encode()
    if args.out:
        args.out.mkdir(parents=True,exist_ok=False)
        p = args.out/"receipt.json"
        p.write_bytes(body)
        Path(str(p)+".sha256").write_bytes(digest(p).encode()+b"\n")
    else:
        assert body==(args.replay/"receipt.json").read_bytes()
    failed = [k for k,v in checks.items() if not v]
    print(json.dumps({"total":len(checks),"failed":failed,"replay":bool(args.replay),"details":details}))
    assert not failed,failed


if __name__=="__main__":
    main()
