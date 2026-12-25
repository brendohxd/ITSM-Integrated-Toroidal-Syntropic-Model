"""Independently check the four-start zero-residual tail in real quadratures."""

import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def main():
    primary = json.loads((HERE / "receipt.json").read_bytes())
    rng = np.random.default_rng(443427)
    result = {}
    for key in ("Lev3_template_Lev4_injection", "Lev4_template_Lev3_injection"):
        case = primary[key]
        real = np.array(case["projection_gram_real"])
        imag = np.array(case["projection_gram_imaginary"])
        quadrature_cov = np.block([[real, -imag], [imag, real]])
        eigenvalues, eigenvectors = np.linalg.eigh(quadrature_cov)
        assert np.min(eigenvalues) > 0
        sample = (rng.standard_normal((200_000, 8)) * np.sqrt(eigenvalues)) @ eigenvectors.T
        amplitude = sample[:, :4]**2 + sample[:, 4:]**2
        threshold = case["threshold_squared_amplitude"]
        family = float(np.mean(np.max(amplitude, axis=1) > threshold))
        assert abs(family - 0.01) < 0.0015
        marginal = np.mean(amplitude > threshold, axis=0)
        np.testing.assert_allclose(marginal, np.exp(-threshold / 2), atol=0.0005, rtol=0)
        result[key] = {"family_rate": family, "window_rates": marginal.tolist()}
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
