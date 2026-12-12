"""Compare published pressure and Compton profiles with aperture integrals."""

import argparse
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path

import numpy as np
from scipy.integrate import quad


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
MELIN_PDF = "32eed004a1e4fbfef410e7d2cc11670c03cb2d25aba6464a3ce26311ce80676f"
BARALDI_PDF = "547a921941b42e37772a119b48efa057b6446775a72f72ae6e9f5edf0bcc17d3"
MELIN = (10**0.23, 0.61, 1.05, 6.32, 0.71)
BARALDI = (np.exp(2.24), 2.39, 0.34, 3.60, 1.34)
EDGES = np.linspace(0, 1, 6)
MASS_SLOPES = np.array([0.17, 0.23, 0.11, 0.01, -0.11])
EVOLUTION_SLOPES = np.array([-0.97, -0.11, 0.02, 0.01, -0.20])


def pressure(x, profile):
    norm, concentration, alpha, outer, inner = profile
    t = concentration * x
    return norm / (t**inner * (1 + t**alpha)**((outer - inner) / alpha))


def extract_reference(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == MELIN_PDF
    contents = subprocess.check_output(["pdftotext", "-enc", "UTF-8", "-layout", str(path), "-"],
                                       encoding="utf-8")
    tables = contents.split("Table E.1:")
    assert len(tables) == 2
    appendix = tables[1].split("Table E.2:", 1)[0]
    values = []
    for line in appendix.splitlines():
        tokens = line.split()
        if len(tokens) == 18 and all(re.fullmatch(r"[\d.]+e[+-]\d+", value) for value in tokens):
            values.append(tokens)
    assert len(values) == 61
    return values


def compton(b, profile):
    # y500 includes 2 R500, giving a one-sided integral for y/y500.
    return quad(lambda z: pressure(np.hypot(b, z), profile), 0, np.inf, epsabs=1e-11)[0]


def compare_reference(values):
    table = np.asarray(values, dtype=float)
    r, p_obs, b, y_obs = table[:, [0, 1, 6, 7]].T
    p_model = pressure(r, MELIN)
    y_model = np.array([compton(radius, MELIN) for radius in b])
    core_and_middle = b <= 2
    discrepancies = {}
    for name, observed, prediction in (("pressure", p_obs, p_model), ("compton", y_obs, y_model)):
        error = prediction / observed - 1
        discrepancies[name] = {
            "max_relative_difference_to_2R500": float(np.max(abs(error[core_and_middle]))),
            "max_relative_difference_full_table": float(np.max(abs(error))),
            "comparison_at_outermost_radius": float(error[-1]),
        }
    # Test the independent z integral against the u=asinh(z/b) form.
    cross_check = max(abs(compton(b, MELIN) - quad(
        lambda t: b * np.cosh(t) * pressure(b * np.cosh(t), MELIN),
        0, 24, epsabs=1e-12)[0]) for b in (0.01, 0.05, 0.5, 1., 5., 10.))
    assert cross_check < 1e-9
    assert discrepancies["pressure"]["max_relative_difference_to_2R500"] < 0.08
    assert discrepancies["compton"]["max_relative_difference_to_2R500"] < 0.08
    return {"rows": len(values), "max_projection_absolute_control_difference": cross_check,
            "rounded_parameter_comparison": discrepancies}


def shell_fraction(radius, aperture):
    if radius <= aperture:
        return 1.0
    t = (aperture / radius)**2
    return t / (1 + np.sqrt(1 - t))


def aperture_weights(aperture, inner=0):
    def integrand(r):
        return r**2 * pressure(r, BARALDI) * shell_fraction(r, aperture)
    edges = EDGES.copy()
    edges[0] = inner
    return np.array([quad(integrand, a, b, points=[aperture] if a < aperture < b else None,
                          epsabs=1e-11)[0] for a, b in zip(edges[:-1], edges[1:], strict=True)])


def independent_cylinder(aperture):
    def projected(b):
        limit = np.sqrt((1-b)*(1+b))
        return quad(lambda z: pressure(np.hypot(b, z), BARALDI), 0, limit,
                    epsabs=1e-8, epsrel=1e-8)[0]
    return quad(lambda b: b * projected(b), 0, aperture, epsabs=1e-8)[0]


def aperture_control():
    result = {}
    for b in (0.2, 0.5, 1.0):
        weights = aperture_weights(b)
        normalized = weights / weights.sum()
        independent = independent_cylinder(b)
        assert abs(independent/weights.sum() - 1) < 1e-6
        excised = aperture_weights(b, inner=0.02)
        excised_normalized = excised / excised.sum()

        def full_ratio(mass, evolution):
            return (mass**(5/3) * evolution**(2/3) *
                    (normalized @ (mass**MASS_SLOPES * evolution**EVOLUTION_SLOPES)))

        step = 1e-4
        slope_mass = 5/3 + normalized @ MASS_SLOPES
        slope_evolution = 2/3 + normalized @ EVOLUTION_SLOPES
        numeric = [(np.log(full_ratio(np.exp(step), 1)) - np.log(full_ratio(np.exp(-step), 1))) / (2 * step),
                   (np.log(full_ratio(1, np.exp(step))) - np.log(full_ratio(1, np.exp(-step)))) / (2 * step)]
        assert np.max(abs(np.array(numeric) - [slope_mass, slope_evolution])) < 1e-8
        result[str(b)] = {"pressure_integral_without_4pi": float(weights.sum()),
                          "fraction_in_0p2R500_core": float(normalized[0]),
                          "fraction_in_0p02R500_core": float(1 - excised.sum() / weights.sum()),
                          "evolution_slope_excising_innermost_0p02R500": float(2/3 + excised_normalized @ EVOLUTION_SLOPES),
                          "local_mass_slope_at_pivot": float(slope_mass),
                          "local_evolution_slope_at_pivot": float(slope_evolution),
                          "finite_difference_slopes": numeric,
                          "ratio_to_self_similar": {
                              f"M={mass},E={evolution}": float(full_ratio(mass, evolution) /
                                                              (mass**(5/3)*evolution**(2/3)))
                              for mass in (0.1, 1, 4) for evolution in (1, 1.5, 2)}}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("melin_pdf", type=Path)
    parser.add_argument("baraldi_pdf", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    for name, digest in json.loads((PACKAGE / "inputs.json").read_text()).items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    assert hashlib.sha256(args.baraldi_pdf.read_bytes()).hexdigest() == BARALDI_PDF
    values = extract_reference(args.melin_pdf)
    comparison = compare_reference(values)
    controls = aperture_control()
    result = {"validation": "PASS_APERTURE_AND_PUBLISHED_PROFILE_CONTROL",
              "melin_pratt": comparison, "baraldi_apertures": controls,
              "baraldi_centerline_converges_for_uncored_gnfw": bool(BARALDI[-1] < 1),
              "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}
    args.output.mkdir(parents=True, exist_ok=True)
    with (args.output / "melin_pratt_appendix_e1.csv").open("w", encoding="utf-8", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow([f"{group}_{column}" for group in ("p", "y", "harmonic") for column in
                         ("coordinate", "best", "lo68", "hi68", "lo95", "hi95")])
        writer.writerows(values)
    (args.output / "receipt.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
