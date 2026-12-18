# A12.6 GRAGAS free-nuisance cluster control — 18 December 2026

The 5,000-member tight no-GRS fits on GRS-injected catalogues give
virial masses **1.659 ± 0.577% above the fixture truth** on average.
With the same tight bounds and the same mock, turning the GRS injection
on changes that mass by **+0.045 ± 0.035%**. The comparison against
truth therefore includes effects distinct from the gravitational
redshift injection. This independent equilibrium fixture leaves
the paper's roughly 5% example unresolved.
[Maraboli et al., section 6.2.1](https://arxiv.org/html/2612.15641v1)

## Matched mass comparisons

The calculation uses 24 paired mocks at each sample size, the
published broad and tight ranges, and free mass, Hernquist scale,
tracer scale and both anisotropy parameters. The fitted reference
radius for the GRS model is profiled as a bounded velocity offset.
Catalogue depth is the previously registered finite spherical
selection. Velocity measurement errors use the published 15/100 km/s
square aperture, with a physical half-width of 0.14764 Mpc from the
declared angular-distance approximation. Each entry below is a mean
mass difference and Monte Carlo standard error, in percent.

| Comparison | 1,000 members | 5,000 members |
|---|---:|---:|
| Broad null vs broad GRS fit, same shifted mock | −0.617 ± 0.384 | +0.272 ± 0.456 |
| Tight null vs broad GRS fit, same shifted mock | −0.582 ± 0.580 | −0.246 ± 0.492 |
| Tight null, injection on vs paired injection off | +0.139 ± 0.047 | +0.045 ± 0.035 |
| Broad null, injection on vs paired injection off | +0.190 ± 0.126 | −0.117 ± 0.119 |
| Tight null on shifted mock vs truth | −0.212 ± 1.688 | +1.659 ± 0.577 |

An expected-likelihood population check gives a matched broad
omission shift of +0.010%. Its tight-null injection contrast is
−0.608%, whereas the finite paired mocks give positive mean values
for that contrast. This disagreement and the boundary contacts
below limit the precision of interpreting the tight-nuisance optimum.
The population calculation uses conditional mean and variance,
including scatter of the shift along the line of sight, with a
deterministic cluster-mean redshift reference.

## Likelihood comparison

With 5,000 members, the GRS fit gains an average 1.927 ± 0.295
log-likelihood units over the null **evaluated at truth**, and
0.355 ± 0.201 over the **refitted null**. In the injection-off
catalogues, the same fit gains 1.444 ± 0.275 over the null at
truth, and −0.137 ± 0.157 against the refitted null. In all 24
1,000-member injection-off mocks, the GRS fit also beats the
null at truth, while only 17 beat the refitted null. This exercise
shows how the choice of null comparison can create an advantage
even in mocks containing no GRS. The GRS reference-radius
constraint makes these models non-nested, so a negative fitted
difference is admissible.

## Verification and scope

The maximum relative kernel errors are \(8.67\times10^{-5}\)
against the earlier fixed-shape implementation and
\(1.34\times10^{-4}\) against independent integral evaluations.
The projection-grid refinement difference is
\(1.09\times10^{-4}\). Refitting the first mock at each size
changes the paired tight-null injection mass contrast by at most
0.0012 percentage points. All 288 selected finite-mock optimizers
reported success. Of these, 282 touched a parameter bound on at
least one axis, usually tracer scale or inner anisotropy. The
largest difference between the two start results was
\(8.97\times10^{-5}\) log-likelihood units per member. At 5,000
members the maximum was \(5.63\times10^{-5}\) per member. These
are profiled fits within ranges, distinct from a posterior over
the nuisance parameters.

The initial serial implementation was stopped after timing
showed repeated projection work would dominate. Its source and
logs were preserved locally. The parallel implementation retained
the sample seed, physical inputs and fit comparisons, with kernel
accuracy checked after changing the numerical grid. Run
`python -B control_v1.py NEW_RECEIPT.json --workers 8` with one
OpenBLAS thread, NumPy 2.3.5 and SciPy 1.16.3. The 12-worker
original and 8-worker replay receipts match byte for byte.

The original GRAGAS catalogues and posterior implementation, matched
selection, a realistic interloper treatment and a common physical
ITSM metric remain open. Rule-9 is deferred,
`physics_pass=false` and `gate_effect=NONE`.
