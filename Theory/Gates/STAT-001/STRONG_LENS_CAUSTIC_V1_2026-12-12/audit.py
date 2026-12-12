"""Exact two-image nonlinear control for the lensing caustic screen."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import i0e, logsumexp, roots_legendre


PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
K = 0.8
CRITICAL = (1 - K)**(1 / K)
CAUSTIC = CRITICAL**(1 - K) - CRITICAL
THRESHOLD = 0.15


def radial_map(radius):
    return radius - radius**(1 - K)


def image_radii(beta):
    """Invert on the two monotone outer branches; central image excluded."""
    beta = np.asarray(beta)
    if np.any((beta < 0) | (beta > CAUSTIC)):
        raise ValueError("No selected pair outside the radial caustic.")
    targets = np.stack((beta, -beta), axis=-1)
    low = np.broadcast_to([1.0, CRITICAL], targets.shape).copy()
    high = np.broadcast_to([2.0, 1.0], targets.shape).copy()
    for _ in range(52):
        middle = (low + high) / 2
        right = radial_map(middle) < targets
        low = np.where(right, middle, low)
        high = np.where(right, high, middle)
    return (low + high) / 2


def image_map(image):
    radius = np.linalg.norm(image)
    normal = image / radius
    scale = radius**-K
    jacobian = (1 - scale) * np.eye(2) + K * scale * np.outer(normal, normal)
    return (1 - scale) * image, jacobian


def second_derivative(image, vector):
    radius = np.linalg.norm(image)
    dot = image @ vector
    scaled_image = (vector @ vector - (K + 2) * dot**2 / radius**2) * image
    return K * radius**(-K-2) * (2 * dot * vector + scaled_image)


def source_linearization(images, sigma):
    mapped, jacobians = map(np.array, zip(*(image_map(image) for image in images)))
    inverse = np.linalg.inv(jacobians)
    information = inverse.swapaxes(-1, -2) @ inverse / sigma**2
    gram = information.sum(axis=0)
    beta = np.linalg.solve(gram, np.einsum("ijk,ik->j", information, mapped))
    cov_root = np.linalg.cholesky(np.linalg.inv(gram))
    angle = 2 * np.pi * np.arange(64) / 64
    perturbations = cov_root @ np.vstack((np.cos(angle), np.sin(angle)))
    score = max(np.sqrt(term @ gram @ term)
                for image, block in zip(images, inverse)
                for step in (block @ perturbations).T
                for term in [0.5 * second_derivative(image, step)])
    return beta, float(score)


def profile_chi2(images, sigma, radii):
    aligned = radii @ np.stack((images[0], -images[1]))
    return (np.sum(images**2) + np.sum(radii**2, axis=-1) -
            2 * np.linalg.norm(aligned, axis=-1)) / sigma**2


def image_profile(images, sigma, beta_grid, radius_grid):
    seed = int(np.argmin(profile_chi2(images, sigma, radius_grid)))
    interval = beta_grid[max(0, seed-1)], beta_grid[min(seed+1, len(beta_grid)-1)]
    fit = minimize_scalar(lambda beta: profile_chi2(images, sigma, image_radii(beta)),
                          bounds=interval, method="bounded", options={"xatol": 1e-12})
    assert fit.success
    return float(min(fit.fun, *profile_chi2(images, sigma, radius_grid[[0, -1]])))


def radial_weight(radii, sigma):
    scale = radii**-K
    eig_radial = 1 - (1 - K) * scale
    eig_tangent = 1 - scale
    determinant = eig_radial * eig_tangent
    grad = K * scale / radii * ((1 - K) * eig_tangent + eig_radial)
    floor = np.hypot(determinant, sigma * grad)
    major = np.maximum(abs(eig_radial), abs(eig_tangent))
    small = floor / major
    radial_softened = np.where(abs(eig_radial) < abs(eig_tangent), small, abs(eig_radial))
    tangent_softened = np.where(abs(eig_tangent) <= abs(eig_radial), small, abs(eig_tangent))
    return np.sqrt(np.sum(radial_softened**-2, axis=-1) *
                   np.sum(tangent_softened**-2, axis=-1)) / sigma**2


def marginalize(images, sigma, size):
    nodes, weights = roots_legendre(size)
    # beta approaches the radial caustic quadratically to resolve the fold.
    # On the negative-parity branch the determinant floor switches the
    # singular direction where the two absolute eigenvalues coincide.
    equal_radius = ((2 - K) / 2)**(1 / K)
    equal_beta = -radial_map(equal_radius)
    split = 1 - np.sqrt(1 - equal_beta / CAUSTIC)
    u = np.concatenate((split * (nodes + 1) / 2, split + (1 - split) * (nodes + 1) / 2))
    weights = np.concatenate((weights * split, weights * (1 - split)))
    beta = CAUSTIC * u * (2 - u)
    differential = weights * CAUSTIC * (1 - u)
    radii = image_radii(beta)
    aligned = radii @ np.stack((images[:, 0, :], -images[:, 1, :]), axis=1)
    amplitudes = np.linalg.norm(aligned, axis=-1) / sigma**2
    baseline = -0.5 * (np.sum(images**2, axis=(1, 2))[:, None] +
                       np.sum(radii**2, axis=-1)) / sigma**2
    log_angle_mean = baseline + amplitudes + np.log(i0e(amplitudes))
    measure = np.log(beta * differential * 2 * np.pi)
    log_normal = -2 * np.log(2 * np.pi * sigma**2)
    selection = logsumexp(log_angle_mean + measure, axis=-1) - np.log(np.pi * CAUSTIC**2) + log_normal
    weighted = logsumexp(log_angle_mean + measure + np.log(radial_weight(radii, sigma)), axis=-1) + log_normal
    return np.stack((selection, weighted), axis=-1)


def analytic_checks():
    beta = CAUSTIC * np.array([0.01, 0.4, 0.95, 0.999])
    solutions = image_radii(beta)
    error = np.max(abs(radial_map(solutions) - np.stack((beta, -beta), axis=-1)))
    assert error < 1e-13
    try:
        image_radii(np.nextafter(CAUSTIC, np.inf))
    except ValueError:
        pass
    else:
        raise AssertionError("The image-pair wall accepted a source beyond the caustic.")
    x = np.array([-0.43, 0.3])
    v = np.array([0.31, -0.22])
    step = 1e-5
    exact_hessian = second_derivative(x, v)
    num_hessian = ((image_map(x + step * v)[1] - image_map(x - step * v)[1]) @ v) / (2 * step)
    hessian_error = np.max(abs(exact_hessian - num_hessian))
    assert hessian_error < 1e-8
    trial = solutions[1]
    obs = np.array([[trial[0], 0.012], [-trial[1], 0.017]])
    angles = 2 * np.pi * np.arange(4096) / 4096
    direction = np.stack((np.cos(angles), np.sin(angles)), axis=-1)
    predictions = np.array([trial[0], -trial[1]])[None, :, None] * direction[:, None, :]
    variance = 0.03**2
    sampled_angle_mean = logsumexp(-np.sum((predictions - obs)**2, axis=(1, 2)) / (2 * variance)) - np.log(len(angles))
    amp = np.linalg.norm(trial @ np.stack((obs[0], -obs[1]))) / variance
    analytic = -0.5 * (np.sum(obs**2) + np.sum(trial**2)) / variance + amp + np.log(i0e(amp))
    angle_error = abs(sampled_angle_mean - analytic)
    assert angle_error < 1e-10
    return {"max_root_error": float(error), "hessian_directional_error": float(hessian_error),
            "angular_log_integral_error": float(angle_error)}


def simulate(rng, group, count, sigma, beta_grid, radius_grid):
    beta = CAUSTIC * (np.sqrt(rng.random(count)) if group == "selected_disk"
                       else rng.uniform(0.95, 0.999, count))
    radii = image_radii(beta) * [1, -1]
    angle = rng.uniform(0, 2 * np.pi, count)
    direction = np.column_stack((np.cos(angle), np.sin(angle)))
    y = radii[..., None] * direction[:, None, :] + rng.normal(0, sigma, (count, 2, 2))
    coarse, fine, reference = (marginalize(y, sigma, n) for n in (96, 192, 384))
    medium_error = np.max(abs(fine - reference), axis=0)
    assert np.all(medium_error < 1e-4), medium_error
    classifications = []
    deficits = []
    for images in y:
        estimated, score = source_linearization(images, sigma)
        magnitude = np.linalg.norm(estimated)
        wall = magnitude > CAUSTIC
        if wall:
            deficit = None
        else:
            prediction = image_radii(magnitude)[:, None] * np.array([1, -1])[:, None] * estimated / magnitude
            direct = np.sum((prediction - images)**2) / sigma**2
            minimum = image_profile(images, sigma, beta_grid, radius_grid)
            assert direct + 1e-8 >= minimum
            deficit = max(0.0, (direct - minimum) / 2)
            deficits.append(deficit)
        classifications.append((score, wall, wall or deficit > 2))
    scores, wall, harmful = np.array(classifications).T
    wall, harmful = wall.astype(bool), harmful.astype(bool)
    flagged = scores >= THRESHOLD
    fallback = flagged | wall
    return {"families": count, "flagged": int(flagged.sum()), "wall": int(wall.sum()),
            "harmful": int(harmful.sum()), "flagged_harmful": int((flagged & harmful).sum()),
            "unflagged_harmful": int((~flagged & harmful).sum()),
            "flagged_nonharmful": int((flagged & ~harmful).sum()),
            "unflagged_wall": int((~flagged & wall).sum()),
            "screen_or_wall_fallback": int(fallback.sum()),
            "screen_or_wall_harmful_misses": int((~fallback & harmful).sum()),
            "harmful_miss_indices": np.flatnonzero(~flagged & harmful).tolist(),
            "max_finite_deficit": max(deficits, default=None),
            "max_96_vs_384_log_marginal_error": np.max(abs(coarse-reference), axis=0).tolist(),
            "max_192_vs_384_log_marginal_error": medium_error.tolist()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    for name, digest in json.loads((PACKAGE / "inputs.json").read_text()).items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest
    beta_grid = np.linspace(0, CAUSTIC, 257)
    radius_grid = image_radii(beta_grid)
    rng = np.random.default_rng(20261212)
    controls = analytic_checks()
    runs = {str(sigma): {group: simulate(rng, group, count, sigma, beta_grid, radius_grid)
                         for group, count in (("selected_disk", 256), ("caustic_stress", 128))}
            for sigma in (0.01, 0.03)}
    result = {"validation": "PASS_NUMERICAL_CONTROLS", "controls": controls, "runs": runs,
              "threshold": THRESHOLD, "physics_pass": False, "gate_effect": "NONE", "Rule9_cleared": False}
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "receipt.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
