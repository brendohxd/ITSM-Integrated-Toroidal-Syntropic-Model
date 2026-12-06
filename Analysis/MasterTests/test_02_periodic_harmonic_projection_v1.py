"""Check harmonic projections on the original R4C1 periodic contrast benchmark."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from test_02_r4c1_periodic_force import TorusGrid, b1_params, minimize_convex, verify_pins


def measure(n, a_coeff, regulator, beta):
    grid = TorusGrid(n, a_coeff, regulator, beta)
    result = minimize_convex(grid, grid.linear_solution())
    assert result.success, result.message
    psi = result.x.reshape((n, n, n))
    grad, _, bilap = grid.fields(psi)
    magnitude = np.sqrt(sum(component**2 for component in grad))
    flux = [magnitude * component for component in grad]
    divergence = grid.inverse(sum(1j * wave * grid.fft(component)
                                  for wave, component in zip(grid.k, flux)))
    terms = {
        "nonlinear_divergence": 3 * a_coeff * divergence,
        "regulator": -regulator * bilap,
        "contrast_source": -beta * grid.delta,
    }
    harmonic_terms = {
        name: [float(grid.inverse(1j * wave * grid.fft(value)).mean()) for wave in grid.k]
        for name, value in terms.items()
    }
    mean_gradient = [float(component.mean()) for component in grad]
    mean_flux = [float(component.mean()) for component in flux]
    residual = np.sqrt(np.mean(sum(terms.values())**2)) / grid.source_scale
    assert residual < 2e-6
    assert max(map(abs, mean_gradient + mean_flux + sum(harmonic_terms.values(), []))) < 1e-12

    # Same samples expressed on the unit-period torus. The metric in turns is (2pi)^2 I.
    transformed_gradient = [
        grid.inverse(1j * (2 * np.pi) * wave * grid.fft(psi)) / (2 * np.pi)
        for wave in grid.k
    ]
    normalized_volume_mean = (2*np.pi)**3 * (1/n)**3 * np.sum(magnitude**2) / (2*np.pi)**3
    radians_volume_mean = (2*np.pi/n)**3 * np.sum(magnitude**2) / (2*np.pi)**3
    error = max(float(np.max(np.abs(first-second))) for first, second in zip(grad, transformed_gradient))
    assert error < 1e-13
    assert abs(normalized_volume_mean-radians_volume_mean) < 1e-14
    return {
        "grid": n,
        "relative_static_residual": float(residual),
        "harmonic_gradient_one_form": mean_gradient,
        "harmonic_nonlinear_flux_one_form": mean_flux,
        "harmonic_spatial_gradient_of_each_static_term": harmonic_terms,
        "radians_turns_gradient_max_error": error,
        "radians_turns_mean_gradient_squared_error": float(abs(normalized_volume_mean-radians_volume_mean)),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    verify_pins()
    params = b1_params()
    source = Path(__file__).with_name("test_02_r4c1_periodic_force.py")
    a_coeff, regulator, beta = (float(params[key]) for key in ("A", "b", "beta"))
    data = {
        "scope": "ORIGINAL_STATIC_CONTRAST_AND_COORDINATE_NORMALIZATION",
        "source_solver_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "grids": [measure(n, a_coeff, regulator, beta) for n in (17, 33)],
        "coupled_velocity_evolution": "UNDETERMINED",
        "physics_pass": False,
        "gate_effect": "NONE",
        "review_status": "DEFERRED",
    }
    payload = (json.dumps(data, sort_keys=True, indent=2) + "\n").encode()
    args.out.parent.mkdir(parents=True, exist_ok=False)
    with args.out.open("xb") as stream:
        stream.write(payload)
    args.out.with_suffix(".json.sha256").write_bytes(hashlib.sha256(payload).hexdigest().encode() + b"\n")
    print(json.dumps(data, sort_keys=True))
