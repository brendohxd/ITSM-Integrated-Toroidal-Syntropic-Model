"""Measure matched event clocks in the six pinned dissipative SIDM archives."""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import zipfile
import zlib

import numpy as np

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parent / "SIDM_COOLING_CONTROL_V1_2026-12-12"
SHELLS = (4, 8, 12)
KNUDSEN_TARGETS = (3.0, 1.0, 0.3, 0.1)
DENSITY_TARGETS = (100.0, 1000.0)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require_pins():
    pins = json.loads((HERE / "source_pins.json").read_bytes())
    for name, expected in pins.items():
        assert digest((PRIOR / name).read_bytes()) == expected, name
    spec = importlib.util.spec_from_file_location("sidm_cooling", PRIOR / "audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def member_data(archive, directory, model, strength):
    name, tag, tail_name, size = archive.REFERENCE[model]
    strength_value = 0.0125 if strength == "low" else 0.0375
    member = f"{name[:-4]}/result_{tag}_sigmam_0.1_beta_0.75_sigma_diss_{strength_value}_vloss_0.2.txt"
    with zipfile.ZipFile(archive.ZipTail((directory / tail_name).read_bytes(), size)) as zipped:
        info = zipped.getinfo(member)
    prefix = f"{model}_{strength}"
    ranges = [directory / f"{prefix}.range"]
    if prefix == "atomic_low":
        ranges.extend(directory / f"{prefix}_{i}.range" for i in (1, 2, 3))
    buffer = b"".join(path.read_bytes() for path in ranges)
    fields = archive.LOCAL_HEADER.unpack_from(buffer)
    assert fields[0] == 0x04034B50 and fields[3] == zipfile.ZIP_DEFLATED
    head = archive.LOCAL_HEADER.size
    name_size, extra_size = fields[-2:]
    assert buffer[head:head + name_size].decode("ascii") == info.filename
    first = head + name_size + extra_size
    payload = memoryview(buffer)[first:first + info.compress_size]
    assert len(payload) == info.compress_size
    return info, payload


def snapshots(payload, info):
    decoder = zlib.decompressobj(-zlib.MAX_WBITS)
    count = 0
    remainder = b""
    crc = length = 0
    in_header = True
    times, steps, densities, variances = [], [], [], []
    for offset in range(0, len(payload), 32768):
        data = decoder.decompress(payload[offset:offset + 32768])
        length += len(data)
        crc = zlib.crc32(data, crc)
        rows = (remainder + data).split(b"\n")
        remainder = rows.pop()
        for line in rows:
            if in_header:
                in_header = not line.startswith(b"time, step, SIDM radius, SIDM density")
                continue
            if count % 6 == 0:
                time, step = line.split()
                times.append(float(time))
                steps.append(int(step))
            else:
                values = line.split()
                assert len(values) == 150
                if count % 6 == 2:
                    densities.append([float(values[i]) for i in SHELLS])
                if count % 6 == 4:
                    variances.append([2 * float(values[i]) / 3 for i in SHELLS])
            count += 1
    if remainder:
        assert count % 6 == 5 and len(remainder.split()) == 150
        count += 1
    assert not in_header and decoder.eof and not decoder.flush()
    assert (length, crc) == (info.file_size, info.CRC) and count % 6 == 0
    times, steps, densities, variances = map(np.array, (times, steps, densities, variances))
    assert len(times) == len(steps) == len(densities) == len(variances) > 1
    assert np.all(np.diff(times) >= 0) and np.all(np.diff(steps) > 0)
    assert np.all(densities > 0) and np.all(variances > 0)
    return times, steps, densities, 1 / (0.1 * np.sqrt(densities * variances))


def event(times, path, target, descending):
    inside = path <= target if descending else path >= target
    indices = np.flatnonzero(inside)
    if not len(indices):
        return {"status": "not_reached"}
    index = indices[0]
    if not index:
        return {"status": "initially_beyond", "initial_time": float(times[0])}
    a, b = path[index - 1:index + 1]
    ta, tb = times[index - 1:index + 1]
    linear = (target - a) / (b - a)
    logscale = (np.log(target) - np.log(a)) / (np.log(b) - np.log(a))
    assert 0 <= linear <= 1 and 0 <= logscale <= 1
    return {"status": "bracketed", "snapshot_values": [float(a), float(b)],
            "time_bracket": [float(ta), float(tb)],
            "linear_threshold_time": float(ta + linear * (tb - ta)),
            "log_threshold_time": float(ta + logscale * (tb - ta))}


def run(directory):
    archive = require_pins()
    source = json.loads((PRIOR / "range_sources.json").read_bytes())
    for name, item in source["ranges"].items():
        raw = (directory / name).read_bytes()
        assert len(raw) == item["last_byte"] - item["first_byte"] + 1
        assert digest(raw) == item["sha256"]
    previous = json.loads((PRIOR / "results" / "receipt.json").read_bytes())["fixtures"]
    summary = {}
    for row in previous:
        model = row["model"]
        strength = "low" if row["sigma_diss"] == 0.0125 else "high"
        info, payload = member_data(archive, directory, model, strength)
        assert info.filename == row["member"] and digest(payload) == row["compressed_member_sha256"]
        times, steps, densities, knudsen = snapshots(payload, info)
        assert times[-1] == row["terminal_time"] and steps[-1] == row["terminal_step"]
        np.testing.assert_allclose(knudsen[-1, 1], row["terminal_knudsen_shell_8"], atol=1e-15)
        states = {}
        for column, shell in enumerate(SHELLS):
            states[str(shell)] = {
                "initial_density": float(densities[0, column]),
                "terminal_density": float(densities[-1, column]),
                "initial_knudsen": float(knudsen[0, column]),
                "terminal_knudsen": float(knudsen[-1, column]),
                "knudsen": {str(k): event(times, knudsen[:, column], k, True) for k in KNUDSEN_TARGETS},
                "density": {str(d): event(times, densities[:, column], d, False) for d in DENSITY_TARGETS},
            }
        summary[f"{model}_{strength}"] = {
            "saved_snapshots": len(times), "terminal_time": float(times[-1]),
            "repeated_printed_times": int(np.count_nonzero(np.diff(times) == 0)),
            "terminal_ratio": row["ratio"], "unchanged_model_total_ratio": row["predicted_ratio"],
            "shells": states,
        }
    return {"clocks": summary, "elastic_clock": archive.ELASTIC_CLOCK, "Rule9": "DEFERRED",
            "physics_pass": False, "gate_effect": "NONE"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_dir", type=Path)
    args = parser.parse_args()
    exact = event(np.array([0., 2., 7.]), np.array([8., 2., 1.]), 4., True)
    assert exact["time_bracket"] == [0., 2.]
    np.testing.assert_allclose([exact["linear_threshold_time"], exact["log_threshold_time"]], [4 / 3, 1.])
    print(json.dumps(run(args.data_dir), indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
