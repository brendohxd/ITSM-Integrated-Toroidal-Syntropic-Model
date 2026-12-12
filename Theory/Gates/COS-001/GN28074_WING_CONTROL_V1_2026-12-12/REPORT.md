# GN-28074 masked line wings — 12 December 2026

**Result.** Independent exponential scales improve the training fit, but the
shared scale predicts the held-out wings better in all six registered cases.
This diagnostic does not reproduce the published full-profile comparison.

## Data and scope

The DAWN JWST Archive position query selects program 1181, source 28074, at
RA 189.0645893°, Dec 62.2738154°. The DJA v4 medium-grating products have
6127.332 s exposure each. Hβ uses G140M, Hα G235M and Paβ G395M. The contract
and input ledger list masks, source URLs, FITS SHA-256 hashes and assumptions.
Only finite samples with positive errors enter the comparison. The nominal
fit uses 136 training pixels and tests 71 pixels from absolute velocities
3000–4500 km/s, with the outer continuum band still in training.

## Scores

| Profile | Scales | Training χ² | Training BIC | Held-out χ² |
|---|---|---:|---:|---:|
| Exponential | Shared | 425.21 | 474.34 | 163.47 |
| Exponential | Independent | 411.03 | 469.98 | 171.10 |
| Gaussian | Shared | 547.12 | 596.24 | 333.79 |
| Gaussian | Independent | 539.36 | 598.31 | 337.88 |

The nominal exponential scale is 1003 km/s when shared and 1233, 985 and
1141 km/s for Hβ, Hα and Paβ respectively when independent. Changing the core
mask changes the ordering of these estimates. Across the six cases the
exponential held-out penalty for freeing widths is +4.29 to +13.31 in χ².
Each line contributes a positive penalty in the nominal exponential case.

The nominal LSF is Gaussian at R=1000. In the retained exponential tails the
LSF mainly changes amplitude, which is free. The Gaussian control likewise
absorbs much of the resolution change into the intrinsic width. Agreement
across R=700–1400 therefore has limited diagnostic value. Diagonal pixel
weights and rough continua also limit interpretation. The shared exponential
still has held-out χ² of 163.47 for 71 pixels. These scores show a predictive
ranking within this mask and nuisance treatment. Both models leave residuals,
and the restricted comparison cannot establish dominant scattering or overturn
the published result using central and asymmetric features.

## Verification and next dependency

The common-scale synthetic control recovers 850 km/s. The independent audit
compares the analytic LSF convolution with direct quadrature at 36 points,
with maximum absolute discrepancy 2.23e-16. The scientific receipt and audit
replay exactly. The contract specifies the held-out scoring before fits.
The published result was already known, so this is a held-out pixel control
within a known target.

The full spectral interpretation requires line-specific intrinsic broad
profiles, absorption, neighbouring blends, a validated noise model and
instrumental response. A selection-matched abundance and size comparison
also remains open. This package has no ITSM prediction, physical clearance
or gate effect. Rule-9 review is deferred.

- [Primary multi-line analysis](https://arxiv.org/html/2507.08929v1)
- [DJA public NIRSpec extraction documentation](https://dawn-cph.github.io/dja/general/api_summary/)
