# A12.5 BAO phase-diagram control — 18 December 2026

An independent fit to the same six DESI anisotropic distance pairs
returns \(c_1=1.489^{+0.487}_{-0.475}\) under a flat measure in
the four coefficients and latent transverse angles. This differs
from the published \(1.173^{+0.079}_{-0.077}\). The independent
fit is resolved numerically. The difference remains open and
the published approximately \(2.4\sigma\) result is unreproduced
under this specification. [Phase-diagram paper](https://arxiv.org/html/2612.26687v1)

## Six-bin likelihood

The analysis excludes the isotropic bright-galaxy bin, as in
Lin's Eq. (4). It replaces the original \(z=2.33\) Ly-alpha pair
with \(D_M/r_d=39.32\pm0.33\), \(D_H/r_d=8.600\pm0.066\),
and their +0.225 correlation. The two measurements occupy one
covariance block. The updated block is independent of the five
lower-redshift blocks in this implementation.
[DESI Ly-alpha full shape, Eq. 26](https://arxiv.org/pdf/2607.27410)

| Likelihood or diagnostic | Median \(c_1\) | 16th to 84th percentiles |
|---|---:|---:|
| Updated Ly-alpha, four free coefficients | 1.489 | 1.015 to 1.976 |
| Exact transverse inversion, conditional radial delta method | 1.481 | 1.008 to 1.968 |
| Original Ly-alpha BAO block | 1.502 | 1.021 to 1.997 |
| Updated Ly-alpha with diagonal distance covariance | 1.468 | 1.054 to 1.892 |
| Omit updated Ly-alpha at \(z=2.33\) | 0.792 | −0.287 to 1.984 |
| Fix \(c_3,c_4\) to the GR curve, updated Ly-alpha | 1.009 | 0.981 to 1.037 |

Integrating the linear coefficient likelihood at each latent
transverse coordinate produces a Gaussian mixture for \(c_1\).
The baseline final quantiles change by less than \(9\times10^{-5}\)
across the two resolutions and four scrambles. Separate whitened
least squares agrees with the conditional coefficient calculation.
An ideal synthetic vector constructed with the model-predicted
curvature and its known \(c_1=0.99065\) gives a free-fit median
of 1.002 and includes the input slope in the 68% interval.
The fixed-curvature diagnostic was run after the baseline to probe
coefficient flexibility. It produces a much narrower constraint
but the central result moves toward GR. It does not explain the
published constraint. The exact coefficient priors, latent-coordinate
bounds and original inference outputs remain needed to compare
implementations.

## Acoustic-anchor backgrounds

With the registered angular acoustic anchor and drag-to-recombination
sound-horizon correction, flat GR gives \(c_1=0.9902\)–\(0.9911\)
over the three matter fractions, using a fit uniform in target
angle. This agrees with the near invariance and lies about 0.003
below the article's coefficient values. Both at-the-same-redshift
distance control scores use the same updated six bins and covariance.
\(\chi^2\) is 12.816 for the profiled flat \(\Lambda\)CDM fixture
and 13.103 for the fixed CPL shape, with only the matter fraction
profiled in each case. These conditional scores do not compare full
model families. Independent adaptive distance integration and the
small-redshift limit verify the background implementation.

## Replay and disposition

Run `python -B control_v1.py NEW_RECEIPT.json` and
`python -B shape_diagnostic_v1.py NEW_RECEIPT.json NEW_SHAPE_RECEIPT.json`.
The executable consumes the two existing pinned DR2 files and
the published replacement covariance block. The conditional
Gaussian analysis uses NumPy 2.3.5, SciPy 1.16.3 and one OpenBLAS
thread. Replay validates exact bytes. This is a control of the
acoustic-anchor comparison, with no supernova likelihood or full
CMB spectrum. The ITSM arm requires the same action to predict
distances and both sound horizons before comparison. Rule-9 remains
deferred, `physics_pass=false` and `gate_effect=NONE`.
