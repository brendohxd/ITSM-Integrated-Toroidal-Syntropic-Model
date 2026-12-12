"""Extract published vector controls and check compensated lensing projection."""

import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np
import pymupdf
from scipy.integrate import quad


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
PDF_HASH = "fcbb45b745dcf962c8ec511fdac9df84c676dddf7a3a337f7b44eb276b8d6b57"
MODELS = ("CDM", "elastic_1", "mild_600", "strong_1000")


def polyline(path):
    lines = path["items"]
    assert all(item[0] == "l" for item in lines)
    assert all(a[2] == b[1] for a, b in zip(lines[:-1], lines[1:], strict=True))
    vertices = np.array([tuple(lines[0][1]), *(tuple(item[2]) for item in lines)])
    assert np.all(np.diff(vertices[:, 0]) > 0)
    return vertices


def lensing(page):
    d = page.get_drawings()
    assert len(d) == 67 and "Figure 7." in page.get_text()
    tick = [d[i]["rect"].x0 for i in (3, 4)]
    ytick = [d[i]["rect"].y0 for i in range(21, 28)]
    yslope, yoffset = np.polyfit(ytick, np.arange(20, 81, 10), 1)
    assert np.max(abs(yslope*np.array(ytick)+yoffset-np.arange(20, 81, 10))) < 1e-4
    for i, radius in zip(range(5, 21), (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 2, 3, 4, 5, 6, 7, 8, 9), strict=True):
        assert abs(10**((d[i]["rect"].x0-tick[0]) / (tick[1]-tick[0])) / radius - 1) < 1e-5
    marks = [d[i]["rect"] for i in range(55, 67)]
    bars = [d[i]["rect"] for i in range(43, 55)]
    x = np.array([(mark.x0+mark.x1)/2 for mark in marks])
    y = np.array([(mark.y0+mark.y1)/2 for mark in marks])
    assert np.max(abs(x - [bar.x0 for bar in bars])) < 1e-4
    assert np.max(abs(y - [(bar.y0+bar.y1)/2 for bar in bars])) < 1e-4
    err = -yslope * np.array([bar.height / 2 for bar in bars])
    radius = 10**((x-tick[0]) / (tick[1]-tick[0]))
    data = yslope*y+yoffset
    comparison = {}
    for name, idx in zip(MODELS, range(28, 32), strict=True):
        path = polyline(d[idx])
        covered = (x >= path[0,0]) & (x <= path[-1,0])
        prediction = yslope*np.interp(x, *path.T)+yoffset
        ymin = d[1]["rect"].y0
        covered &= np.interp(x, *path.T) >= ymin
        comparison[name] = np.where(covered, prediction, np.nan)
    common = np.all(np.isfinite(list(comparison.values())), axis=0)
    assert common.sum() == 8
    scores = {}
    for name, prediction in comparison.items():
        residual = (prediction-data)/err
        scores[name] = {
            "shown_bins": int(np.isfinite(prediction).sum()),
            "common_bins_squared_plot_error_residual_sum": float(np.sum(residual[common]**2)),
            "all_shown_squared_plot_error_residual_sum": float(np.nansum(residual**2)),
            "max_abs_shown_plot_error_residual": float(np.nanmax(abs(residual))),
        }
    table_rows = zip(radius, data, err, *comparison.values(), strict=True)
    return scores, int(common.sum()), list(table_rows)


def density(page):
    d = page.get_drawings()
    assert len(d) == 444 and "Figure 5." in page.get_text()
    x0, x1 = (d[i]["rect"].x0 for i in (298, 299))
    y0, y1 = (d[i]["rect"].y0 for i in (325, 326))
    control = polyline(d[327])
    assert np.max(abs(control[:, 1]-y0)) < 1e-4
    output = {}
    for name, index in zip(MODELS[1:], (328, 330, 331), strict=True):
        path = polyline(d[index])
        ratios = {}
        for r in (0.02, 0.05, 0.1, 0.2, 0.5):
            x = x1 + (x1-x0)*np.log10(r)
            assert path[0,0] <= x <= path[-1,0]
            ratios[str(r)] = float(1+(np.interp(x, *path.T)-y0)/(y1-y0))
        output[name] = ratios
    return output


def compensated_control():
    inner, shell_in, shell_out = .15, .4, .9
    shell_volume = (shell_out**3-shell_in**3) * 4*np.pi/3
    # Unit mass transferred, expressed as a combination of uniform spheres.
    spheres = [(inner, 3/(4*np.pi*inner**3)), (shell_in, 1/shell_volume),
               (shell_out, -1/shell_volume)]

    def surface(r):
        return sum(2*rho*np.sqrt(max(0., a*a-r*r)) for a, rho in spheres)

    def cylindrical_mass(r):
        return sum(4*np.pi*rho/3 * (a**3-max(0., a*a-r*r)**1.5) for a, rho in spheres)

    checks = {}
    for radius in (0.1, 0.3, 0.5, 0.8, 1.0):
        enclosed = cylindrical_mass(radius)
        independent = 2*np.pi*quad(lambda r: r*surface(r), 0, radius,
                                   points=[a for a, _ in spheres if a < radius], epsabs=1e-10)[0]
        assert abs(enclosed-independent) < 1e-9
        checks[str(radius)] = {"delta_sigma_local": float(surface(radius)),
                               "delta_excess_surface_density": float(enclosed/(np.pi*radius**2)-surface(radius))}
    assert abs(cylindrical_mass(1)) < 1e-13
    assert checks["0.5"]["delta_sigma_local"] < 0 < checks["0.5"]["delta_excess_surface_density"]
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    assert hashlib.sha256(args.pdf.read_bytes()).hexdigest() == PDF_HASH
    for name, digest in json.loads((PACKAGE / "inputs.json").read_text()).items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    with pymupdf.open(args.pdf) as pdf:
        scores, n_common, rows = lensing(pdf[22])
        density_ratios = density(pdf[18])
    result = {"validation": "PASS_FIGURE_EXTRACTION_AND_PROJECTION_ONLY",
              "common_lens_bins": n_common, "figure7_residuals": scores,
              "figure5_density_ratios_to_cdm": density_ratios,
              "compensated_redistribution_control": compensated_control(),
              "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}
    args.output.mkdir(parents=True, exist_ok=True)
    with (args.output / "figure7.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["R_comoving_Mpc_per_h", "observed_plot", "plotted_error", *MODELS])
        writer.writerows([["" if np.isnan(v) else f"{v:.8g}" for v in row] for row in rows])
    (args.output / "receipt.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
