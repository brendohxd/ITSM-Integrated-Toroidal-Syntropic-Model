import argparse
import configparser
import hashlib
import io
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import quad

FILES = {
    "parameters_results.txt": "b68197d689c0bee740f0a5dfaf6c0f8ac55cc380cfa19154e2fbbdfb977599c6",
    "covariance_matrix.txt": "287e5355dd12b859c722a47f8a2682e8aa545c1e09b1cf7108d9505a31901313",
    "Jhat_values.ini": "e5b2e87efd201b1f8ef78a13ffa9ff107ae61e126c4364d87cde1f01187d7dc8",
}
COMMIT = "e296dcefe9b4033d97942bf912e336395afe2a54"


def amplitude(y, covariance, template):
    precision_times_template = np.linalg.solve(covariance, template)
    information = template @ precision_times_template
    estimate = y @ precision_times_template / information
    factor = np.linalg.cholesky(covariance)
    white_y = np.linalg.solve(factor, y)
    white_template = np.linalg.solve(factor, template)
    fitted = np.linalg.lstsq(white_template[:, None], white_y, rcond=None)[0][0]
    assert abs(fitted - estimate) < 1e-12
    null_residual = white_y - white_template
    fit_residual = white_y - fitted * white_template
    return {"amplitude": float(estimate), "standard_error": float(information**-0.5),
            "chi2_reference": float(null_residual @ null_residual),
            "chi2_fitted": float(fit_residual @ fit_residual)}


def growth_reference(redshift):
    matter = 0.315
    sigma8 = 0.811

    def expansion(a):
        return np.sqrt(matter / a**3 + (1 - matter))

    def growth(a):
        integral = quad(lambda t: (t * expansion(t))**-3, 0, a, epsabs=1e-11)[0]
        return expansion(a) * integral

    scales = 1 / (1 + redshift)
    return np.array([matter * a**-3 / expansion(a)**2 * sigma8 * growth(a) / growth(1)
                     for a in scales])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("inputs", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = {}
    for name, digest in FILES.items():
        raw = (args.inputs / name).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest, name
        data[name] = raw.decode()
    table = "\n".join(line.rstrip("\t") for line in data["parameters_results.txt"].splitlines())
    params = pd.read_csv(io.StringIO(table), sep="\t", comment="#")
    covariance = pd.read_csv(io.StringIO(data["covariance_matrix.txt"]), sep="\t", comment="#", index_col=0)
    assert list(covariance.index) == list(covariance.columns) == list(params["param"])
    params = params.set_index("param")
    labels = [f"J_bin_bias--jhat{i}" for i in range(1, 9)]
    y = params.loc[labels, "mean"].to_numpy()
    matrix = covariance.loc[labels, labels].to_numpy()
    errors = np.sqrt(matrix.diagonal())
    assert np.allclose(matrix, matrix.T, atol=1e-14)
    assert np.allclose(errors, params.loc[labels, "std"], rtol=2e-3)
    conf = configparser.ConfigParser()
    conf.read_string(data["Jhat_values.ini"])
    fiducial = np.array([float(conf["J_bin_bias"][f"Jhat{i}"].split()[1]) for i in range(1, 9)])
    redshift = np.array([0.16, 0.32, 0.47, 0.63, 0.79, 0.92, 1.59, 2.71])
    keep = np.arange(8) != 2
    results = {}
    for name, ref in (("release_ini", fiducial), ("fixed_flat_gr", growth_reference(redshift))):
        results[name] = {
            "template": ref.tolist(),
            "marginal_bin_residual_sigmas": ((y - ref) / errors).tolist(),
            "full": amplitude(y, matrix, ref),
            "diagonal": amplitude(y, np.diag(matrix.diagonal()), ref),
            "without_lrg1": amplitude(y[keep], matrix[np.ix_(keep, keep)], ref[keep]),
        }
    payload = {"source_commit": COMMIT, "external_sha256": FILES,
               "redshifts": redshift.tolist(), "fits": results,
               "physics_pass": False, "gate_effect": "NONE", "Rule9": "DEFERRED"}
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
