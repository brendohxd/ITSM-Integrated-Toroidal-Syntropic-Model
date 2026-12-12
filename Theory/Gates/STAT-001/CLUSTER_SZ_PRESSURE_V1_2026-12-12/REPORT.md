# Cluster pressure and SZ aperture control

**12 December 2026 · Methods only · Rule-9 deferred**

I recovered the 61 rows of [Melin & Pratt Appendix E.1](https://arxiv.org/pdf/2304.09041v2)
for the full 461-cluster Planck+SPT stack. Projecting the rounded Table 1
gNFW coefficients reproduces the tabulated 3D pressure and 2D Compton
profiles within 2.56% and 1.63%, respectively, through twice the scaling
radius. Across the full table the largest differences are 3.19% and
3.26%. Two independent Compton integrations agree to 3.87e-13 in the
scaled y normalization. The tabulation contains outputs of one fitted
model and its marginal envelopes. It supplies neither the raw profiles'
covariance nor two independent likelihoods.

## Transferring pressure slopes to the SZ observable

[Baraldi et al.](https://arxiv.org/html/2611.34405v1) measured X-ray pressure
profiles for an SZ-selected sample of 92 clusters. I propagated their
published piecewise pressure slopes through the integrated thermal SZ
signal while restricting the contributing gas to r ≤ R500. This is an
aperture sensitivity calculation using the printed central coefficients.
The integration uses the fraction of each spherical shell falling into
the projected aperture. It agrees with independent nested LOS integration
within the frozen 1e-6 relative tolerance. The derivative with respect to
mass or E(z) is the pressure-weighted exponent in the aperture. The
self-similar exponents for distance-corrected integrated Y are 5/3 for
mass and 2/3 for E(z) at fixed aperture in R500 units.

| Projected aperture | Signal from r < 0.2 R500 | Mass exponent at pivot | E(z) exponent at pivot |
| ---: | ---: | ---: | ---: |
| 0.2 R500 | 75.5% | 1.841 | −0.086 |
| 0.5 R500 | 41.0% | 1.825 | +0.234 |
| R500 | 31.0% | 1.779 | +0.320 |

The R500 aperture contains the entire truncated sphere. A smaller
aperture gives more weight to the core slope, which is why a near
self-similar outer pressure profile can produce a different small-aperture
evolution. No uncertainty on these exponents is inferred from separate
bin errors. Propagating the joint pressure and slope covariance and the
beam and selection response is required for observational inference.
The central pencil beam diverges for the quoted uncored inner slope
1.34. All evaluated apertures remain finite. In the smallest aperture,
excising r < 0.02 R500 removes about 7% of the signal and leaves a
negative local E(z) exponent for these coefficients.

## Provenance and scope

- [Melin & Pratt PDF](https://arxiv.org/pdf/2304.09041v2) SHA-256
  `32eed004a1e4fbfef410e7d2cc11670c03cb2d25aba6464a3ce26311ce80676f`.
- [Baraldi et al. PDF](https://arxiv.org/pdf/2611.34405v1) SHA-256
  `547a921941b42e37772a119b48efa057b6446775a72f72ae6e9f5edf0bcc17d3`.

Run `python -B audit.py <melin-pdf> <baraldi-pdf> --output <fresh-directory>`
with NumPy, SciPy and a configured `pdftotext`. The [profile table](results/melin_pratt_appendix_e1.csv)
and [receipt](results/receipt.json) replayed byte for byte. The sandbox
could not initialize MiKTeX's PDF extractor. The replay used the existing
Windows installation.

A matched cluster likelihood still needs the measurement covariance,
observational selection, explicit latent mass calibration including
mass and redshift dependence, feedback and nonthermal support, and a
physical ITSM gas solution. Outside-R500 pressure is deliberately excluded
from the Baraldi calculation. Next advance the independent dissipative-SIDM
comparison, with an ITSM energy-loss or redistribution law still needed
for a same-conditions collapse prediction. `physics_pass=false`,
`gate_effect=NONE`.
