"""Repeat the frozen odd pivot calculation at twice the spatial resolution."""

from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from pathlib import Path
import json

import mpmath as mp

import rtau_odd_density_pivot_v1 as previous
from rtau_actual_auxiliary_oracle_v1 import cell_grid, endpoint, rational
from rtau_actual_trace_reconstruction_v1 import report
from rtau_component_record_v1 import ROOT, run


SELF = Path(__file__).resolve().relative_to(ROOT).as_posix()
SPEC = "Theory/Gates/RES-001/RES001_RTAU_ODD_DENSITY_PIVOT_V2_SPEC_2026-11-27.md"
PARENT = "Analysis/MasterTests/outputs/rtau_odd_density_pivot_v1_20261127/receipt.json"
COUNT = 128


def batch(indices):
    old = previous.COUNT
    try:
        previous.COUNT = COUNT
        return previous.batch(indices)
    finally:
        previous.COUNT = old


def calculate():
    mp.mp.dps = 100
    iv = mp.iv
    iv.dps = 60
    parts = [list(range(j,COUNT,12)) for j in range(12)]
    with ProcessPoolExecutor(max_workers=12) as pool:
        data = sorted(item for chunk in pool.map(batch,parts) for item in chunk)
    checks = {"all_half_circle_cells": [i for i,_ in data] == list(range(COUNT))}
    rows = [{k:tuple(map(previous.raw_interval,x)) if k=="rate" else previous.raw_interval(x)
             for k,x in row.items()} for _,row in data]
    checks["positive_force_on_closed_cells"] = all(endpoint(row["Y"],0)>0 for row in rows)
    grid = list(cell_grid(COUNT*2))[:COUNT]
    matrix = json.loads((ROOT/previous.MATRIX).read_bytes())["details"]["columns"]
    p1 = json.loads((ROOT/PARENT).read_bytes())["details"]["odd_columns"]
    bound = Fraction(json.loads((ROOT/previous.SOLVE).read_bytes())["details"]["rational_constants"]["joint_green"])
    gain = rational(bound.numerator,bound.denominator)
    odd = {}
    pivots = {}
    old_count = previous.COUNT
    previous.COUNT = COUNT
    try:
        for record in matrix:
            label = record["source"]
            if not label.startswith("sin"):
                continue
            err,new,direct,ibp = previous.verify_source(rows,grid,record,gain)
            old = previous.raw_interval(p1[label]["longitudinal_pivot"]["endpoints"])
            common = previous.intersection(new,old)
            checks[label+"_trace_radius_tightened"] = endpoint(err,1)<mp.mpf(p1[label]["trace_H1_error_upper"])
            checks[label+"_longitudinal_interval_tightened"] = (
                endpoint(common,1)-endpoint(common,0)<endpoint(old,1)-endpoint(old,0))
            odd[label] = {"longitudinal_pivot":report(common),
                          "direct_trial_functional":report(direct),
                          "by_parts_trial_functional":report(ibp),
                          "trace_H1_error_upper":str(endpoint(err,1))}
            pivots[label] = common
    finally:
        previous.COUNT = old_count
    ratio = None
    for label,pivot in pivots.items():
        if endpoint(pivot,0)>0 or endpoint(pivot,1)<0:
            other = next(key for key in pivots if key!=label)
            ratio = {"denominator":label,"numerator":other,"interval":report(pivots[other]/pivot)}
            break
    return checks,{"half_cells":COUNT,"odd_columns":odd,"odd_rank":1 if ratio else "UNRESOLVED",
                   "certified_nonzero_pivot_ratio":ratio,"same_inputs_and_whole_root_ball":True}


if __name__=="__main__":
    run(calculate,SELF,SPEC,PARENT,("Analysis/MasterTests/rtau_odd_density_pivot_v1.py",))
