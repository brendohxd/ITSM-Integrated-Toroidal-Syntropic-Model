"""Integrate the prior support of the cylindrical SPARC comparator."""

import csv
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.special import roots_legendre
from scipy.stats import qmc

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OWNERS = HERE.parent
COHORT = OWNERS / "SPARC_NDGR_COHORT_V1_2026-12-12"
FORWARD = OWNERS / "SPARC_NDGR_CYLINDER_V1_2026-12-12" / "audit.py"
SENTINELS = OWNERS / "SPARC_NDGR_TWO_SENTINELS_V1_2026-12-18" / "receipt.json"
SPEC = importlib.util.spec_from_file_location("ndgr_forward", FORWARD)
forward = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(forward)

SEEDS = (761, 1531, 1877, 2207)
INNER = 1024
OUTER = 48
LIMIT = 0.005
MIN_AMPLITUDE, MAX_AMPLITUDE = 1e-3, 1e3
DIRECT_CASES = ("CamB", "F583-1", "NGC7814", "D512-2", "DDO064", "UGC02885")


def input_data(name):
    radius, observed, error, gas, disc, bulge = np.loadtxt(
        ROOT / "Data" / "SPARC_data" / f"{name}_rotmod.dat", usecols=range(6), ndmin=2
    ).T
    assert len(radius) > 1 and radius[0] > 0 and np.all(np.diff(radius) > 0)
    assert observed[-1] > 0 and np.all(error > 0)
    components = np.stack((gas * abs(gas), disc * abs(disc), bulge * abs(bulge))) / observed[-1]**2
    return radius, components


def mass_from_interval(base, direction):
    boundary = np.divide(-base, direction, out=np.zeros_like(base), where=direction != 0)
    lower = np.maximum(MIN_AMPLITUDE, np.max(np.where(direction > 0, boundary, -np.inf), axis=-1))
    upper = np.minimum(MAX_AMPLITUDE, np.min(np.where(direction < 0, boundary, np.inf), axis=-1))
    valid = (upper >= lower) & ~np.any((direction == 0) & (base < 0), axis=-1)
    width = np.zeros_like(lower)
    width[valid] = (np.log10(upper[valid]) - np.log10(lower[valid])) / 6
    assert np.all((width >= 0) & (width <= 1))
    return width


def conditional_integral(radius, components, coefficient_draws, order):
    nodes, weights = roots_legendre(order)
    length = radius[-1] * 10**((nodes + 1) / 2)
    lengths = np.broadcast_to(length[:, None, None], (order, len(components), 1))
    particular, growing, falling = forward.radial_response(radius, lengths, components)
    total = particular + components
    estimates = []
    for draws in coefficient_draws:
        baryon = total[:, 0:1, :] + 10 * draws[None, :, 0:1] * total[:, 1:2, :]
        baryon += 10 * draws[None, :, 1:2] * total[:, 2:3, :]
        direction = growing[:, :1, :] + (draws[None, :, 2:3] - 1) * falling[:, :1, :]
        interval_mass = mass_from_interval(baryon, direction)
        estimates.append(weights @ interval_mass.mean(axis=1) / 2)
    return np.array(estimates)


def direct_integral(radius, components, seed):
    points = qmc.Sobol(5, scramble=True, seed=seed).random_base2(14)
    ml_disc, ml_bulge, ratio, length, amplitude = points.T[:, :, None]
    baryon = components[0] + 10 * ml_disc * components[1] + 10 * ml_bulge * components[2]
    particular, growing, falling = forward.radial_response(radius, radius[-1] * 10**length, baryon)
    base = baryon + particular
    direction = growing + (ratio - 1) * falling
    explicit = np.all(base + 10**(6 * amplitude - 3) * direction >= 0, axis=1)
    interval = mass_from_interval(base, direction)
    assert abs(explicit.mean() - interval.mean()) < 0.012
    return {"explicit": float(explicit.mean()), "conditional": float(interval.mean())}


def fixture_checks():
    base = np.array([[1., -2., 0.], [1., -2., -1.], [1., 2., 0.], [-1., 1., 0.]])
    direction = np.array([[-0.1, 1., 0.], [-0.1, 1., 0.], [1., 1., 0.], [-1., 1., 0.]])
    exact = np.array([np.log10(5) / 6, 0, 1, 0])
    np.testing.assert_allclose(mass_from_interval(base, direction), exact, atol=1e-15)
    unit = (np.arange(131_072) + 0.5) / 131_072
    explicit = np.mean(np.all(base[:, None, :] + 10**(6 * unit[None, :, None] - 3)
                              * direction[:, None, :] >= 0, axis=-1), axis=1)
    np.testing.assert_allclose(explicit, exact, atol=1 / len(unit))


def main():
    pins = json.loads((COHORT / "inputs.json").read_bytes())["files"]
    for path, digest in pins.items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, path
    registered = json.loads((HERE / "source_pins.json").read_bytes())
    for path, digest in registered.items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, path
    rows = list(csv.DictReader((COHORT / "results" / "coverage.csv").open(encoding="utf-8", newline="")))
    assert len(rows) == 175 and len({r["galaxy"] for r in rows}) == 175
    assert sum(row["cohort_status"] == "published_common_sample" for row in rows) == 143
    fixture_checks()
    fine = [qmc.Sobol(3, scramble=True, seed=seed).random_base2(10) for seed in SEEDS]
    coarse = [draw[:INNER // 2] for draw in fine]
    data = {}
    for row in rows:
        name = row["galaxy"]
        radius, components = input_data(name)
        assert len(radius) == int(row["radial_points"])
        result = conditional_integral(radius, components, fine, OUTER)
        outer_control = conditional_integral(radius, components, fine, OUTER // 2)
        inner_control = conditional_integral(radius, components, coarse, OUTER)
        mass = float(np.mean(result))
        assert 0 < mass <= 1
        error = max(float(np.ptp(result)), float(abs(np.mean(outer_control) - mass)),
                    float(abs(np.mean(inner_control) - mass)))
        data[name] = {"cohort_status": row["cohort_status"], "points": len(radius),
                      "real_speed_prior_mass": mass, "conditional_prior_log_evidence_shift": -np.log(mass),
                      "finest_scrambles": result.tolist(), "coarse_axial": outer_control.tolist(),
                      "coarse_inner": inner_control.tolist(),
                      "resolution_indicator": error, "numerical_gate": bool(error < LIMIT)}
        if name in DIRECT_CASES:
            direct = direct_integral(radius, components, 3091)
            assert abs(direct["conditional"] - mass) < 0.012
            data[name]["independent_direct_check"] = direct
    assert set(DIRECT_CASES) <= data.keys()
    print(json.dumps({"galaxies": data, "physics_pass": False,
                      "gate_effect": "NONE", "Rule9": "DEFERRED"}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
