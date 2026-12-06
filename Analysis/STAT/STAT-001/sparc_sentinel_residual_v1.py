"""Describe residuals of saved sentinel representatives without sampling."""

import argparse
import json
from pathlib import Path

import sparc_real_mcmc_v3 as base
import numpy as np


HERE = Path(__file__).resolve().parent
GATES = base.ROOT / "Theory/Gates/STAT-001"
CONTRACT = GATES / "SPARC_SENTINEL_RESIDUAL_V1_CONTRACT_2026-12-04.md"
PARENT = HERE / "outputs/sparc_ridge_sentinel_v1_20261204"


def verify(path, expected):
    if base.digest(path) != expected:
        raise ValueError(f"Hash mismatch: {path}")


def representative(folder, config, pins, data):
    best = None
    for end in range(1000, config["steps"] + 1, 1000):
        path = folder / f"block_{end:06d}.npz"
        verify(path, pins[path.relative_to(PARENT).as_posix()])
        if end <= config["burn"]:
            continue
        with np.load(path, allow_pickle=False) as block:
            logp = block["log_probability"]
            chain = block["chain"]
            assert int(block["end"]) == end and logp.shape == (1000, 64)
            assert chain.shape == (*logp.shape, len(config["center"]))
            assert np.isfinite(logp).all() and np.isfinite(chain).all()
            step, walker = np.unravel_index(logp.argmax(), logp.shape)
            score = float(logp[step, walker])
            if best is None or score > best["log_density"]:
                best = dict(step=int(end - 999 + step), walker=int(walker),
                            log_density=score, theta=chain[step, walker].tolist())

    theta = best["theta"]
    score_error = abs(float(base.logpost(theta, data)[0]) - best["log_density"])
    assert score_error <= 1e-10
    model, inward = base.prediction(theta, data)
    assert inward[0]
    residual = (data["v"] - model[0]) / data["error"]
    assert residual.size >= 3 and np.isfinite(residual).all()
    total = float(residual @ residual)
    nuisance = [(theta[0] - np.log10(.5)) / .1,
                (theta[1] - 1) / data["d_sigma"],
                (theta[2] - data["i0"]) / data["i_sigma"]]
    if len(theta) == 4:
        nuisance.append((theta[3] - np.log10(.7)) / .1)
    gaussian_total = (-2 * best["log_density"] -
                      np.log(2 * np.pi * data["error"]**2).sum() -
                      np.dot(nuisance, nuisance))
    assert abs(gaussian_total - total) <= 2e-10

    groups = []
    for indices in np.array_split(np.arange(residual.size), 3):
        values = residual[indices]
        squares = float(values @ values)
        groups.append(dict(n=len(values), radius_kpc=data["r"][indices].tolist(),
                           mean=float(values.mean()), positive=int((values > 0).sum()),
                           negative=int((values < 0).sum()), squares=squares,
                           share=squares / total if total else None))
    assert sum(group["n"] for group in groups) == residual.size
    assert abs(sum(group["squares"] for group in groups) - total) <= 1e-10
    return dict(**best, score_error=score_error, residual=residual.tolist(),
                squared_total=total, radial_groups=groups)


def calculate():
    receipt_path = PARENT / "receipt.json"
    verify(receipt_path, receipt_path.with_suffix(".json.sha256").read_text().split()[0])
    parent = json.loads(receipt_path.read_bytes())
    config_path = PARENT / "run_contract.json"
    verify(config_path, parent["config_sha256"])
    config = json.loads(config_path.read_bytes())
    assert set(config["cases"]) == {"UGC00128", "UGC02953"}
    assert config["arms"] == ["stretch", "ridge_mixture"]
    assert (config["steps"], config["burn"]) == (12000, 2000)
    verify(HERE / "sparc_ridge_sentinel_v1.py", config["source_sha256"])
    verify(GATES / "SPARC_RIDGE_SENTINEL_V1_CONTRACT_2026-12-04.md", config["contract_sha256"])
    pins = parent["artifact_pins"]
    assert len(pins) == 192
    results = {}
    for path, expected in config["input_pins"].items():
        verify(base.ROOT / path, expected)
    for name, case in config["cases"].items():
        assert case["row"]["Name"] == name
        data = base.load(case["row"])
        results[name] = {
            arm: [representative(PARENT / name / arm / str(index),
                                 dict(config, center=case["center"]), pins, data)
                  for index in range(4)]
            for arm in config["arms"]
        }
    verify(CONTRACT, CONTRACT.with_suffix(".md.sha256").read_text().split()[0])
    return dict(scope="METHODS_ONLY", physics_pass=False, gate_effect="NONE",
                review_status="DEFERRED", raw_block_count=len(pins),
                input_pins={path.relative_to(base.ROOT).as_posix(): base.digest(path)
                            for path in (Path(__file__), CONTRACT, receipt_path, config_path)},
                results=results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out", type=Path)
    mode.add_argument("--replay", type=Path)
    args = parser.parse_args()
    result = calculate()
    body = (json.dumps(result, indent=2, allow_nan=False) + "\n").encode()
    if args.replay:
        assert (args.replay / "receipt.json").read_bytes() == body
    else:
        args.out.mkdir(parents=True)
        path = args.out / "receipt.json"
        path.write_bytes(body)
        (args.out / "receipt.json.sha256").write_bytes((base.digest(path) + "\n").encode())
    for name, arms in result["results"].items():
        for arm, samples in arms.items():
            print(name, arm, "squared totals", [round(s["squared_total"], 4) for s in samples],
                  "group means", [[round(g["mean"], 4) for g in s["radial_groups"]] for s in samples],
                  "group shares", [[round(g["share"], 4) for g in s["radial_groups"]] for s in samples])
    print(f"Verified {result['raw_block_count']} blocks. Exact replay: {bool(args.replay)}")
