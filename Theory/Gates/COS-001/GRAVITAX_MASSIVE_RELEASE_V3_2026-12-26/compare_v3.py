"""Compare all four release pairs at the frozen massive-neutrino grid."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
V2 = HERE.parent / "GRAVITAX_MASSIVE_GR_V2_2026-12-26"
MASSES = ("0", "0.06", "0.15")
CAMB = ("1.6.6", "2.0.5")
GRAV = ("1.0.0", "1.1.0")
FIELDS = ("cb", "total")


def read(path):
    return json.loads(path.read_bytes())


def location(values, z, k):
    i, j = np.unravel_index(np.argmax(abs(values)), values.shape)
    return {"max_abs": float(abs(values[i, j])),
            "signed": float(values[i, j]), "z": z[i], "k_Mpc_inverse": k[j]}


def compare(directory):
    for name, digest in read(HERE / "v2_pins.json").items():
        assert hashlib.sha256((V2 / name).read_bytes()).hexdigest() == digest, name
    grid = read(V2 / "results" / "comparison.json")
    z, k = grid["reference_z"], grid["k_Mpc_inverse"]
    matches, release_changes = {}, {}
    for mass in MASSES:
        rows, release_changes[mass] = {}, {}
        for solver, versions in (("camb", CAMB), ("gravitax", GRAV)):
            for tag, data_dir in zip(versions, (V2 / "results", directory)):
                value = read(data_dir / f"{solver}_{mass}.json")
                anchor = read(data_dir / f"{solver}_0.json")
                reported = value["metadata"]
                stamp = reported["camb"] if solver == "camb" else reported["versions"]["gravitax"]
                assert stamp == tag, (reported, tag)
                power = {f: np.asarray(value["P_Mpc3"][f]) for f in FIELDS}
                assert all(v.shape == (len(z), len(k)) and np.all(v > 0) for v in power.values())
                rows[solver, tag] = {
                    "P": power,
                    "R": {f: np.log(power[f] / anchor["P_Mpc3"][f]) for f in FIELDS},
                    "H": np.asarray(value["H_km_s_Mpc"]),
                    "omega_m_h2": value["omega_m_h2"],
                    "r_drag_Mpc": value["r_drag_Mpc"],
                }
            old, new = (rows[solver, v] for v in versions)
            release_changes[mass][solver] = {
                f: location(new["R"][f] - old["R"][f], z, k) for f in FIELDS
            }
        for g in GRAV:
            for c in CAMB:
                g_row, c_row = rows["gravitax", g], rows["camb", c]
                entry = {"absolute_power": {}, "mass_response": {}}
                for f in FIELDS:
                    entry["absolute_power"][f] = location(g_row["P"][f] / c_row["P"][f] - 1, z, k)
                    entry["mass_response"][f] = location(g_row["R"][f] - c_row["R"][f], z, k)
                g_field = np.log(g_row["P"]["cb"] / g_row["P"]["total"])
                c_field = np.log(c_row["P"]["cb"] / c_row["P"]["total"])
                entry["cb_to_total_log_difference"] = location(g_field - c_field, z, k)
                entry["H_max_fraction"] = float(np.max(abs(g_row["H"] / c_row["H"] - 1)))
                entry["omega_m_h2"] = [g_row["omega_m_h2"], c_row["omega_m_h2"]]
                entry["drag_grav_minus_camb_Mpc"] = g_row["r_drag_Mpc"] - c_row["r_drag_Mpc"]
                entry["comparison_criteria_met"] = (
                    max(v["max_abs"] for v in entry["absolute_power"].values()) < .02
                    and max(v["max_abs"] for v in entry["mass_response"].values()) < .005
                    and entry["cb_to_total_log_difference"]["max_abs"] < .001
                    and entry["H_max_fraction"] < .002
                )
                matches.setdefault(f"gravitax_{g}__camb_{c}", {})[mass] = entry
        for f in FIELDS:
            ga, gb = (rows["gravitax", v]["R"][f] for v in GRAV)
            ca, cb = (rows["camb", v]["R"][f] for v in CAMB)
            np.testing.assert_allclose((gb - cb) - (ga - ca), (gb - ga) - (cb - ca),
                                       atol=1e-15, rtol=0)
        refined = read(directory / f"camb_refined_{mass}.json")
        assert refined["metadata"]["camb"] == CAMB[-1]
        release_changes[mass]["new_CAMB_accuracy_check"] = {
            f: location(np.log(rows["camb", CAMB[-1]]["P"][f] / refined["P_Mpc3"][f]), z, k)
            for f in FIELDS
        }
    return {"pairs": matches, "within_solver_release_shifts": release_changes,
            "physics_pass": False, "gate_effect": "NONE", "Rule9": "DEFERRED"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(args.results), indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
