"""Cross-check canonical correlations and Fisher bounds without whitening."""

import argparse
import json
from pathlib import Path
import sys

import h5py
import numpy as np
from scipy.linalg import eigvalsh

from control_v1 import HERE, names, source_inventory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_dir", type=Path)
    args = parser.parse_args()
    assert source_inventory(args.data_dir) == json.loads((HERE / "inputs.json").read_bytes())
    saved = json.loads((HERE / "receipt.json").read_bytes())["bins"]
    result = {}
    for tag, name, _ in names():
        with h5py.File(args.data_dir / name) as product:
            count = product["observable/baorecon/labels_values"].size
            original = product["covariance/value"][:]
        cov = (original + original.T) / 2
        diagonal = cov.copy()
        diagonal[:-count, -count:] = 0
        diagonal[-count:, :-count] = 0
        scale = np.sqrt(np.diag(diagonal))
        units = np.outer(scale, scale)
        eigenvalues = eigvalsh(cov / units, diagonal / units)
        expected = saved[tag]
        correlations = np.array(expected["canonical_correlations"])
        np.testing.assert_allclose(1 - eigenvalues[:count], correlations, atol=1e-12)
        np.testing.assert_allclose(eigenvalues[-count:] - 1, correlations[::-1], atol=1e-12)
        np.testing.assert_allclose(eigenvalues[count:-count], 1, atol=1e-12)
        ratios = 1 / np.sqrt(eigenvalues[[-1, 0]])
        np.testing.assert_allclose(ratios, [
            expected["directions"]["in_phase"]["diagonal_to_joint_sigma"],
            expected["directions"]["opposite_phase"]["diagonal_to_joint_sigma"],
        ], atol=1e-12)
        np.testing.assert_allclose(eigvalsh(diagonal / units, diagonal / units), 1, atol=1e-12)
        result[tag] = dict(
            lowest=float(eigenvalues[0]),
            highest=float(eigenvalues[-1]),
            diagonal_to_joint_sigma_bounds=ratios.tolist(),
        )
    json.dump({"generalized_eigenvalue_cross_check": result}, sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    main()
