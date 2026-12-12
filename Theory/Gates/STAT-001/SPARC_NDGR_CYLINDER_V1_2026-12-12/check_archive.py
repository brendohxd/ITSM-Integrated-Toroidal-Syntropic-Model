"""Verify the author-cited SPARC ZIP without extracting its members."""

import argparse
import hashlib
import json
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    payload = args.archive.read_bytes()
    md5 = hashlib.md5(payload).hexdigest()
    assert md5 == "e4c8b92766026770ed35e5889064e12b"
    with zipfile.ZipFile(args.archive) as archive:
        members = [name for name in archive.namelist() if name.endswith("_rotmod.dat")]
        curves = {Path(name).name: archive.read(name) for name in members}
    local = {path.name: path.read_bytes() for path in (ROOT / "Data/SPARC_data").glob("*_rotmod.dat")}
    assert len(members) == len(curves) == len(local) == 175
    assert local == curves
    result = {"archive_url": "https://zenodo.org/records/16284118/files/Rotmod_LTG.zip",
              "archive_md5_as_published": md5, "archive_sha256": hashlib.sha256(payload).hexdigest(),
              "byte_identical_rotation_curves": len(local),
              "camb_sha256": hashlib.sha256(curves["CamB_rotmod.dat"]).hexdigest()}
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "archive_receipt.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
