"""Verify individual range-read simulation members and compare collapse clocks."""

import argparse
import hashlib
import io
import json
import re
import struct
import zipfile
import zlib
from collections import deque
from pathlib import Path

import numpy as np
from scipy.integrate import quad


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
REFERENCE = {
    "fel": ("fixed_energy_loss_sims.zip", "sidm", "fixed_energy_loss_sims.zip.tail", 41637101087),
    "fermion": ("dark_fermion_sims.zip", "fermion", "dark_fermion_sims.zip.tail", 28314225106),
    "atomic": ("atomic_sims.zip", "adm", "atomic.range", 18513264813),
}
LOCAL_HEADER = struct.Struct("<IHHHHHIIIHH")
GAMMA, P = 2.2, 0.28
EXPONENT = (3 * GAMMA - 2) / (GAMMA - 2)
ELASTIC_CLOCK = 150 / (0.75 * 0.1)


class ZipTail(io.BytesIO):
    """Expose the original offsets without materializing the archive."""

    def __init__(self, raw_tail, archive_size):
        super().__init__(raw_tail)
        self.offset = archive_size - len(raw_tail)

    def seek(self, position, whence=0):
        return super().seek(position - self.offset if whence == 0 else position, whence) + self.offset

    def tell(self):
        return super().tell() + self.offset


def read_member(data, info):
    signature, _, _, method, _, _, _, _, _, name_size, extra_size = LOCAL_HEADER.unpack_from(data)
    assert signature == 0x04034B50 and method == zipfile.ZIP_DEFLATED
    start = LOCAL_HEADER.size
    assert data[start:start+name_size].decode("ascii") == info.filename
    start += name_size + extra_size
    compressed = memoryview(data)[start:start+info.compress_size]
    assert len(compressed) == info.compress_size
    decompressor = zlib.decompressobj(-zlib.MAX_WBITS)
    last_lines = deque(maxlen=6)
    tail = b""
    size = crc = 0
    for offset in range(0, len(compressed), 32768):
        chunk = decompressor.decompress(compressed[offset:offset+32768])
        size += len(chunk)
        crc = zlib.crc32(chunk, crc)
        *lines, tail = (tail + chunk).split(b"\n")
        last_lines.extend(lines)
    if tail:
        last_lines.append(tail)
    assert decompressor.eof and not decompressor.flush()
    assert (size, crc) == (info.file_size, info.CRC)
    assert [len(line.split()) for line in last_lines] == [2, 150, 150, 150, 150, 150]
    time, step = last_lines[0].split()
    density = float(last_lines[2].split()[8])
    variance = 2 * float(last_lines[4].split()[8]) / 3
    return float(time), int(step), hashlib.sha256(compressed).hexdigest(), density, variance


def archive_fixture(directory, model, strength):
    archive, tag, tail_name, size = REFERENCE[model]
    sigma = 0.0125 if strength == "low" else 0.0375
    name = f"{archive[:-4]}/result_{tag}_sigmam_0.1_beta_0.75_sigma_diss_{sigma}_vloss_0.2.txt"
    tail = (directory / tail_name).read_bytes()
    with zipfile.ZipFile(ZipTail(tail, size)) as zipped:
        info = zipped.getinfo(name)
    name_stem = f"{model}_{strength}"
    paths = [directory / f"{name_stem}.range"]
    if name_stem == "atomic_low":
        paths.extend(directory / f"{name_stem}_{i}.range" for i in (1, 2, 3))
    pos = info.header_offset
    payloads = []
    for path in paths:
        headers = path.with_suffix(".headers").read_text(encoding="ascii")
        match = re.search(r"content-range:\s*bytes (\d+)-(\d+)/(\d+)", headers, re.I)
        assert match is not None
        first, last, reported_size = map(int, match.groups())
        payload = path.read_bytes()
        assert first == pos and reported_size == size
        assert last - first + 1 >= len(payload)
        pos += len(payload)
        payloads.append(payload)
    assert pos == info.header_offset + info.compress_size + 512
    terminal_time, step, digest, core_density, core_variance = read_member(b"".join(payloads), info)
    return {"model": model, "sigma_diss": sigma, "archive": archive, "member": name,
            "member_crc32": f"{info.CRC:08x}", "compressed_member_sha256": digest,
            "terminal_time": terminal_time, "terminal_step": step, "ratio": terminal_time / ELASTIC_CLOCK,
            "terminal_knudsen_shell_8": 1 / (0.1 * np.sqrt(core_density * core_variance))}


def cooling_shape(x, model, *, printed_atomic=False):
    cutoff = np.exp(-1/x**2)
    if model == "fel":
        return cutoff / x**2 * (1 + 1/x**2)
    if model == "fermion":
        return cutoff
    z = 100 * x
    shielding = 1 / (1 + z / np.sqrt(1e5))
    base_recomb = 1.774 / z * (1 + z / 1.774)**-0.252 * (1 + z / 838.81)**-1.748
    ion_rate = z * shielding * np.exp(-157809.1 / z**2)
    ionized = ion_rate / (ion_rate + base_recomb / 0.733)
    excitation = 2.03e8 * shielding * np.exp(-118348 / z**2)
    ionization = 3.45e5 * ion_rate
    recombination_factor = 1 if printed_atomic else 7.982e-11 * z**2
    recombination = 2.8e10 * base_recomb * recombination_factor
    return 6.5e-5 / x**3 * ((z + recombination) * ionized**2 +
                            (excitation + ionization) * ionized * (1-ionized))


def collapse(model, sigma, vloss, *, check=False, printed_atomic=False):
    ratio = sigma / (0.75 * 0.1)
    scale = (8 / (9*np.sqrt(np.pi)*2.27)) / 0.00232
    x0 = 0.3 / vloss

    def eta(x):
        return scale * ratio * cooling_shape(x, model, printed_atomic=printed_atomic)

    initial_clock = (1 + eta(x0))**-P
    transformed = quad(lambda u: 1 / (1 + eta(x0*u**(-1/EXPONENT))), 0, 1,
                       epsabs=2e-12, epsrel=2e-12)[0] * initial_clock
    if check:
        direct = EXPONENT * initial_clock * quad(
            lambda v: v**(-1-EXPONENT)/(1+eta(x0*v)), 1, np.inf,
            epsabs=2e-12, epsrel=2e-12)[0]
        assert abs(direct - transformed) < 1e-9
    return transformed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ranges", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    for name, digest in json.loads((PACKAGE / "inputs.json").read_text()).items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    for name, metadata in json.loads((PACKAGE / "range_sources.json").read_text())["ranges"].items():
        assert hashlib.sha256((args.ranges / name).read_bytes()).hexdigest() == metadata["sha256"], name
    results = []
    limit = {}
    for model in REFERENCE:
        assert abs(collapse(model, 0, 0.2, check=True)-1) < 1e-10
        assert abs(collapse(model, 0.0125, 1e3)-1) < 1e-7
        limit[model] = collapse(model, 0.0125, 1e-5)
        for strength in ("low", "high"):
            fixture = archive_fixture(args.ranges, model, strength)
            prediction = collapse(model, fixture["sigma_diss"], 0.2, check=True)
            fixture["predicted_ratio"] = prediction
            fixture["relative_residual"] = prediction / fixture["ratio"] - 1
            fixture["initial_cooling_to_scattering_time"] = (
                3*np.sqrt(np.pi)*0.1 / (8*fixture["sigma_diss"]*cooling_shape(1.5, model)))
            if model == "atomic":
                fixture["ratio_literal_printed_recombination"] = collapse(
                    model, fixture["sigma_diss"], 0.2, printed_atomic=True)
            results.append(fixture)
    assert abs(limit["fel"]-1) < 1e-6 and abs(limit["atomic"]-1) < 1e-6 and limit["fermion"] < 0.9
    output = {"validation": "PASS_ARCHIVE_AND_NUMERICAL_CONTROLS",
              "fixtures": results, "fits_within_twenty_percent": int(sum(abs(row["relative_residual"]) <= 0.2 for row in results)),
              "low_threshold_ratio_control": limit, "physics_pass": False,
              "Rule9_cleared": False, "gate_effect": "NONE"}
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "receipt.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
