# Nonlinear lensing and the caustic fallback

**12 December 2026 · Methods only · Rule-9 deferred**

The published second-order screen at 0.15 missed nine of 46 harmful cases
in 768 circular power-law mock families. Eight misses came from a
source-plane estimate beyond the radial caustic, where the selected outer
pair ceases to exist. Adding an exact image-existence check to the screen
caught those eight. The remaining miss still had two valid images, but
its source-plane estimate was over two log-likelihood units below the
image-plane profile. This makes the image-existence check useful alongside
the curvature screen and shows the limits of both. The benchmark uses
Toy A and the screening rule from [Lombardi v1](https://arxiv.org/html/2612.02902v1).

| Astrometric error / Einstein radius | Population | Families | Harmful | Captured by screen | Captured by screen or wall |
| ---: | --- | ---: | ---: | ---: | ---: |
| 0.01 | Selected disk | 256 | 1 | 0 | 1 |
| 0.01 | Near-caustic stress | 128 | 3 | 2 | 3 |
| 0.03 | Selected disk | 256 | 7 | 6 | 7 |
| 0.03 | Near-caustic stress | 128 | 35 | 29 | 34 |

The stress band was deliberately oversampled. Use the two selected-disk
rows for disk-population rates. Neither group's capture rate is an estimate
for the realistic cluster geometries in the paper.

## Image-plane computation

The circular lens has two monotone outer-image branches on the selected
source disk. The solver bisects each branch and rejects a source beyond
the radial caustic. Profiling optimizes source angle analytically and
refines source radius on a bracket around the scanned minimum. Radial
marginalization compares a normalized uniform source disk with the
determinant-floor-weighted image integral. The weighted integral keeps its
fixed convention and is used for convergence checks here. No evidence
ratio between it and the selection model is reported.

Independent checks gave a maximum lens-equation residual of
1.27e-16 Einstein radii, a directional-Hessian error of 7.42e-12, and an
angular log-integral error of 3.29e-14. Splitting the radial quadrature at
the negative-parity branch's singular-direction switch reduced the maximum
192-versus-384-node log-marginal change below 4e-12 across both integrals.
The [initial unsplit failure](FAILED_UNSPLIT_QUADRATURE.md) is recorded.

## Replay and next boundary

Run `python -B audit.py --output <fresh-directory>` with NumPy 2.3.5,
SciPy 1.16.3 and one OpenBLAS thread. The [receipt](results/receipt.json)
replayed byte for byte and identifies the missed mock indices. The next
nonlinear reproduction requires the RXJ2248 model catalogue and selected
image generator, with the same family matching and astrometric model
across likelihoods. The paper uses multiple redshifts, two halos, three
gas components and 222 cluster members. Neither that cluster posterior
exercise nor held-out VENUS fitting has run. A common physical ITSM metric
solution remains open. `physics_pass=false`, `gate_effect=NONE`.
