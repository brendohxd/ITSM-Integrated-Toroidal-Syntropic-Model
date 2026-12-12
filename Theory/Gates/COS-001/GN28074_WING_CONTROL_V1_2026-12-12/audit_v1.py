import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad

from wing_control_v1 import C_KMS, PACKAGE, profile

receipt = PACKAGE / "results/control.json"
record = json.loads(receipt.read_bytes())
nominal = record["cases"][0]
assert nominal["pixel_counts_train_heldout"] == {"Hbeta": [48, 27], "Halpha": [41, 20], "Pabeta": [47, 24]}
max_error = 0.0
for resolving_power in (700, 1000, 1400):
    sigma = C_KMS / (2 * np.sqrt(2 * np.log(2)) * resolving_power)
    for width in (200, 850, 5000):
        for velocity in (0, 1200, 3000, 5500):
            integrand = lambda z: np.exp(-0.5 * z**2 - abs(velocity - sigma * z) / width) / np.sqrt(2 * np.pi)
            knots = [velocity / sigma] if velocity / sigma < 12 else []
            expected, _ = quad(integrand, -12, 12, points=knots, epsabs=1e-13)
            max_error = max(max_error, abs(profile(velocity, width, sigma, "exponential") - expected))
assert max_error < 1e-11
deltas = {}
for shape in ("exponential", "gaussian"):
    deltas[shape] = []
    for case in record["cases"]:
        pair = case["fits"][shape]
        totals = []
        for field, index in (("training_chi2", 0), ("heldout_chi2", 1)):
            terms = [sum(line[index] for line in result["per_line_train_heldout_amplitude"].values())
                     for result in pair.values()]
            assert np.allclose(terms, [result[field] for result in pair.values()], atol=1e-12)
            totals.append(terms[1] - terms[0])
        deltas[shape].append(totals)
    assert all(train < 0 < held for train, held in deltas[shape])
print(json.dumps({"source_receipt_sha256": hashlib.sha256(receipt.read_bytes()).hexdigest(),
                  "quadrature_points": 36, "max_profile_error": max_error,
                  "delta_train_heldout": deltas}, indent=2))
