# Strong-lensing likelihood controls on matched mocks

**12 December 2026 · Methods only · Rule-9 deferred**

The contrast likelihood passed the registered affine-mock calibration.
Across 2,500 independently generated catalogues in three configurations from
[Lombardi's Appendix E.2](https://arxiv.org/html/2612.02902v1), central
68% intervals covered truth 64.5–70.2% of the time across both parameters.
The broad independent source prior yielded systematic upward shifts in
the lens parameter p, with only 4.2% coverage in the most sensitive fixture.
That is a controlled example of a likelihood convention inducing an apparent
lens constraint even on the same images.

## Matched results

The shifts below are mean standardized errors in posterior half-widths for
p. The contrast likelihood uses a fixed image-noise whitening convention.
The exact Gaussian calculation includes the known lens-dependent source
distribution and uses the full image vector.

| Source population and noise | Contrast | Broad source prior | Harville | Exact Gaussian |
| --- | ---: | ---: | ---: | ---: |
| Gaussian, equal | +0.036 | +0.69 | +0.036 | −0.020 |
| Gaussian, unequal | +0.094 | +2.45 | +0.40 | +0.022 |
| Disk, unequal | +0.178 | +14.75 | +1.71 | — |

The three configurations reproduce the bias and coverage pattern. Exact
means vary across simulations. For example, the published disk-unequal
contrast mean for p is +0.02. Our +0.178 lies inside the frozen acceptance
band but above that published realization's mean. In the unequal Gaussian
case the paired contrast-minus-exact shifts are +0.142 and −0.096 in the exact
posterior half-widths for p and q. The unweighted Harville control agrees with
contrast for equal errors and shows a measurable shift for unequal errors.
The GLS quadratic form and Gaussian marginalization were independently
checked by QR whitening and completing the source square, respectively.

## Independent same-redshift SIS test

For the simulated double, a mass-sheet transformation of factor s leaves
image positions and the contrast likelihood fixed. Signed magnifications
scale as 1/s². The Fermat-potential difference scales as s, so the same delay
is obtained under H0 → sH0 in this fixed-distance-ratio fixture. The broad
flat source-density limit weights each family by s². With six families it
weights s=1.2 by 8.92 relative to s=1, despite unchanged contrast and elapsed
delay in the matched models. This is a likelihood effect in the mock. Its size
and sign as a physical H0 bias depend on the lens family, source redshifts,
external data and priors.

## Replay and next boundary

Run `python -B reproduce.py --output <fresh-directory>` with NumPy 2.3.5
and one OpenBLAS thread. The [receipt](results/receipt.json) replayed byte for
byte. Continue with the nonlinear matched cluster controls from sections 7
and 9, including the near-caustic image-plane fallback, before a held-out
VENUS fit. A common ITSM lensing, dynamics and redshift solution remains a
separate physical prerequisite. `physics_pass=false`, `gate_effect=NONE`.
