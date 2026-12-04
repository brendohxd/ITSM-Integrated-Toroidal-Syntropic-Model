"""Run the frozen two-galaxy SPARC sampler comparison on the original target."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing as mp
from pathlib import Path
import shutil

import sparc_diagnose_18_v1 as archived

base = archived.base
np, emcee = base.np, base.emcee
NAMES = ("UGC00128", "UGC02953")
ARMS = ("stretch", "ridge_mixture")
WALKERS, STEPS, BURN = 64, 12000, 2000
CONTRACT = base.ROOT / "Theory/Gates/STAT-001/SPARC_RIDGE_SENTINEL_V1_CONTRACT_2026-12-04.md"


def initial_ensemble(data, seed, center, scales):
    """The pinned V3 support-aware initializer, with the same RNG calls."""
    rng = np.random.default_rng(seed)
    disk2 = data["disk"] * np.abs(data["disk"])
    archived.require(np.all(disk2 > 0), "Unsupported disk template")
    good = []
    for _ in range(100):
        proposed = center+rng.normal(size=(128, len(center)))*scales
        proposed[:, 1] = base.truncnorm.rvs(-1/scales[1], np.inf, loc=1, scale=scales[1], size=128, random_state=rng)
        proposed[:, 2] = base.truncnorm.rvs(-center[2]/scales[2], (90-center[2])/scales[2], loc=center[2], scale=scales[2], size=128, random_state=rng)
        ub = 10**proposed[:, 3] if len(center) == 4 else np.zeros(128)
        lower = np.max((-data["gas"]*np.abs(data["gas"])-ub[:, None]*data["bulge"]*np.abs(data["bulge"]))/disk2, axis=1)
        loglower = np.full(128, -np.inf)
        loglower[lower > 0] = np.log10(lower[lower > 0])
        proposed[:, 0] = base.truncnorm.rvs((loglower-center[0])/scales[0], np.inf, loc=center[0], scale=scales[0], random_state=rng)
        good.extend(proposed[np.isfinite(base.logpost(proposed, data))].tolist())
        if len(good) >= WALKERS:
            return np.array(good[:WALKERS])
    raise ValueError("Insufficient support in the original initializer")


def prepare(output):
    parent, parent_hash = archived.open_archive(archived.PARENT)
    continued, continued_hash = archived.open_archive(archived.CONTINUED)
    link = json.loads(archived.verified_file(archived.CONTINUED, continued, "continuation_contract.json").read_text())
    archived.require(link["parent_manifest_sha256"] == parent_hash and link["unchanged_target"], "Archive linkage mismatch")
    cfg = json.loads(archived.verified_file(archived.PARENT, parent, "run_contract.json").read_text())
    for path, expected in cfg["pins"].items():
        archived.require(base.digest(base.ROOT / path) == expected, f"Original target pin mismatch: {path}")
    for path in (CONTRACT, Path(__file__), Path(archived.__file__)):
        archived.require(base.digest(path) == Path(str(path)+".sha256").read_text().split()[0], f"Pin mismatch: {path}")
    rows = {row["Name"]: row for row in cfg["rows"]}
    archives = [(archived.PARENT, parent), (archived.CONTINUED, continued)]
    cases = {}
    for name in NAMES:
        row = rows[name]
        data = base.load(row)
        has_bulge = bool(np.any(data["bulge"] != 0))
        center = np.array([np.log10(.5), 1., data["i0"]]+([np.log10(.7)] if has_bulge else []))
        scales = np.array([.1, data["d_sigma"], data["i_sigma"]]+([.1] if has_bulge else []))
        draws, seeds, starts, best_differences = [], [], [], []
        for index in range(4):
            _, windows, best, saved = archived.load_ensemble(name, index, archives, len(center))
            difference = float(base.logpost(best, data)[0])-saved
            archived.require(abs(difference) <= 1e-10, f"Saved target mismatch: {name}/{index}")
            best_differences.append(difference)
            draws.extend(windows)
            result = archived.verified_file(archived.PARENT, parent, f"{name}/{index}/result.json")
            seed = json.loads(result.read_text())["seed"]
            seeds.append(seed)
            start = initial_ensemble(data, seed, center, scales)
            archived.require(np.isfinite(base.logpost(start, data)).all(), "Nonfinite initial target")
            starts.append(start.tolist())
        standardized = (np.concatenate(draws)-center)/scales
        covariance = np.cov(standardized, rowvar=False)
        eigenvalues, axes = np.linalg.eigh(covariance)
        proposal = (covariance+1e-6*np.eye(len(center)))*(2.38**2/len(center))*np.outer(scales, scales)
        archived.require(eigenvalues[0] > 0 and np.linalg.eigvalsh(proposal)[0] > 0, f"Degenerate covariance: {name}")
        cases[name] = dict(row=row, seeds=seeds, starts=starts, center=center.tolist(), scales=scales.tolist(),
                           proposal=proposal.tolist(), axes=axes[:, [0, -1]].tolist(),
                           best_logpost_differences=best_differences)
    config = dict(cases=cases, archives=[parent_hash, continued_hash], contract_sha256=base.digest(CONTRACT),
                  source_sha256=base.digest(Path(__file__)), arms=ARMS, steps=STEPS, burn=BURN,
                  proposals_per_ensemble=STEPS*WALKERS, initialization_positions=WALKERS,
                  input_pins=cfg["pins"],
                  versions=dict(numpy=np.__version__, scipy=base.scipy.__version__, emcee=emcee.__version__))
    output.mkdir(parents=True, exist_ok=False)
    (output/".gitignore").write_text("*.npz\n")
    base.write_new(output/"run_contract.json", config)
    (output/"run_contract.json.sha256").write_text(base.digest(output/"run_contract.json")+"\n")
    return config


def sample(task):
    output, name, case, index, arm = task
    folder = output/name/arm/str(index)
    folder.mkdir(parents=True, exist_ok=True)
    start = np.array(case["starts"][index])
    data = base.load(case["row"])
    move = emcee.moves.StretchMove()
    if arm == "ridge_mixture":
        move = [(move, .8), (emcee.moves.GaussianMove(np.array(case["proposal"]), mode="vector"), .2)]
    sampler = emcee.EnsembleSampler(WALKERS, start.shape[1], base.logpost, args=(data,), moves=move, vectorize=True)
    sampler.random_state = np.random.RandomState(case["seeds"][index]).get_state()
    blocks = sorted(folder.glob("block_*.npz"))
    archived.require([p.name for p in blocks] == [f"block_{end:06d}.npz" for end in range(1000, 1000*(len(blocks)+1), 1000)], "Noncontiguous run blocks")
    start_step = 0
    if blocks:
        with np.load(blocks[-1], allow_pickle=False) as previous:
            random = ('MT19937', previous["random_keys"], int(previous["random_pos"]),
                      int(previous["has_gauss"]), float(previous["cached_gauss"]))
            start = emcee.State(previous["positions"], log_prob=previous["last_lp"], random_state=random)
            start_step = int(previous["end"])
    for end in range(start_step+1000, STEPS+1, 1000):
        state = sampler.run_mcmc(start, 1000, progress=False)
        chain, lp = sampler.get_chain(), sampler.get_log_prob()
        if arm == "stretch" and end == 1000:
            manifest, _ = archived.open_archive(archived.PARENT)
            old = archived.verified_file(archived.PARENT, manifest, f"{name}/{index}/block_001000.npz")
            with np.load(old, allow_pickle=False) as prior:
                archived.require(np.array_equal(chain, prior["chain"]) and np.array_equal(lp, prior["log_probability"]),
                                 f"Baseline does not reproduce original initialization and first block: {name}/{index}")
        random = state.random_state
        path = folder/f"block_{end:06d}.npz"
        temporary = path.with_suffix(".partial.npz")
        with temporary.open("xb") as stream:
            np.savez_compressed(stream, chain=chain, log_probability=lp, positions=state.coords,
                                last_lp=state.log_prob, random_keys=random[1], random_pos=random[2],
                                has_gauss=random[3], cached_gauss=random[4], acceptance=sampler.acceptance_fraction, end=end)
        temporary.rename(path)
        sampler.reset()
        start = state
    return f"{name}/{arm}/{index}"


def diagnostics(chains):
    rhat = base.rhat(chains)
    taus = np.array([emcee.autocorr.integrated_time(c[:, None, :], tol=0, quiet=True) for c in chains])
    length = chains.shape[1]
    archived.require(np.all(np.isfinite(taus)) and np.all(taus > 0), "Invalid sampling autocorrelation estimate")
    ess = np.sum(length/taus, axis=0)
    passed_length = bool(np.all(length >= 50*taus))
    return dict(rhat=rhat.tolist(), ess=ess.tolist(), length_ok=passed_length,
                passed=bool(np.all(rhat < 1.01) and np.all(ess >= 400) and passed_length))


def summarize(output, config):
    results = {}
    artifact_pins = {}
    for name, case in config["cases"].items():
        results[name] = {}
        for arm in ARMS:
            walkers, accepts = [], []
            for index in range(4):
                blocks, rates = [], []
                for end in range(1000, STEPS+1, 1000):
                    path = output/name/arm/str(index)/f"block_{end:06d}.npz"
                    artifact_pins[path.relative_to(output).as_posix()] = base.digest(path)
                    with np.load(path, allow_pickle=False) as block:
                        archived.require(int(block["end"]) == end and np.isfinite(block["log_probability"]).all(), "Invalid retained block")
                        blocks.append(block["chain"][:, 0, :].copy())
                        rates.append(block["acceptance"])
                walkers.append(np.concatenate(blocks)[BURN:])
                accepts.append(float(np.mean(rates)))
            chains = np.stack(walkers)
            axes = ((chains-case["center"])/case["scales"])@case["axes"]
            results[name][arm] = dict(registered=diagnostics(chains),
                                      smallest_then_largest_axis=diagnostics(axes), acceptance=accepts)
    return dict(results=results, artifact_pins=artifact_pins,
                config_sha256=base.digest(output/"run_contract.json"), scope="METHODS_ONLY",
                physics_pass=False, review_status="DEFERRED", gate_effect="NONE")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mode", choices=("run", "resume", "replay"), default="run")
    args = parser.parse_args()
    output = args.output.resolve()
    if args.mode == "run":
        archived.require(shutil.disk_usage(output.parent).free > 4*1024**3, "Insufficient disk space")
        config = prepare(output)
    else:
        path = output/"run_contract.json"
        archived.require(base.digest(path) == (output/"run_contract.json.sha256").read_text().strip(), "Run contract changed")
        config = json.loads(path.read_text())
        archived.require(config["source_sha256"] == base.digest(Path(__file__)), "Run source changed")
        archived.require(config["contract_sha256"] == base.digest(CONTRACT), "Specification changed")
        for relative, expected in config["input_pins"].items():
            archived.require(base.digest(base.ROOT/relative) == expected, f"Original target pin mismatch: {relative}")
    if args.mode != "replay":
        cases = config["cases"]
        tasks = [(output, name, case, index, arm) for name, case in cases.items() for index in range(4) for arm in ARMS]
        with ProcessPoolExecutor(max_workers=16, mp_context=mp.get_context("spawn")) as pool:
            for completed in pool.map(sample, tasks):
                print(f"Finished {completed}", flush=True)
    receipt = summarize(output, config)
    encoded = (json.dumps(receipt, indent=2, allow_nan=False)+"\n").encode()
    path = output/"receipt.json"
    if args.mode == "replay":
        archived.require(path.read_bytes() == encoded, "Receipt replay differs")
    else:
        with path.open("xb") as stream:
            stream.write(encoded)
        Path(str(path)+".sha256").write_text(base.digest(path)+"\n")
    print(json.dumps(receipt["results"]), flush=True)


if __name__ == "__main__":
    main()
