# A12.1 · Cylindrical ND-GR prior support and evidence normalization

Use the 175 exact SPARC rotation curves and the frozen 143 retained
objects, preserving all reasons for exclusions. Reuse the published
cylindrical forward solver and nominal catalogue geometry. Preserve
signed gas, disc and bulge squared-speed contributions and the published
nominal priors, including the last measured speed scale. An absent
baryon component integrates to unit mass in its unused prior coordinate.

At fixed disc and bulge M/L, logarithmic axial length and mode ratio,
intersect the nonnegative-speed inequalities at every measured radius
with the declared amplitude interval. Integrate the logarithmic
amplitude prior on that interval analytically. Independently check
the conditional interval against explicit amplitude samples, and
cross-check selected objects against direct integration over all active
prior coordinates. Use four fixed Sobol scrambles with nested inner
resolution and independent axial quadrature refinement. Report per-object
resolution uncertainty and separately retain any missed numerical gate.

As a likelihood-free diagnostic over the observed radial grid, calculate
the prior mass on nonnegative squared speeds and the change in evidence
normalization if one conditions the declared prior on that support.
Propagate the shift to the two already verified sentinel likelihoods.
Compare with their published evidence without fitting either quantity or
proceeding with the held production inference. Distinguish prior mass
from prior density, and rejection from assigning zero speed to a negative
squared-speed prediction.

[Published model](https://arxiv.org/pdf/2612.15602v1) ·
[Source-cohort audit](../SPARC_NDGR_COHORT_V1_2026-12-12/REPORT.md) ·
[Two sentinel results](../SPARC_NDGR_TWO_SENTINELS_V1_2026-12-18/REPORT.md)
