# A12.6 O19/O28 gravity-selected cluster control — 18 December 2026

O19's low X-ray temperature persists after accounting for its low
luminosity in the Weighing the Giants (WtG) covariance model. O28's
temperature lies much closer to that model's conditional reference.
The clusters were selected from the same weak-lensing parent for
different gas-observable follow-up criteria, so these are individual
comparisons to a reference population.
[Tang et al., Tables 1–3](https://arxiv.org/html/2612.27103v1) ·
[WtG V, equations 2–6 and Table 3](https://arxiv.org/pdf/1606.03407)

## X-ray comparison with a shared mass uncertainty

The model uses the luminosity band, temperature aperture, and
fixed-cosmology scaling parameters listed in the contract. Both
expected observables depend on the same log M500 estimate. Their
covariance includes the corresponding shared mass uncertainty,
intrinsic WtG covariance and approximate measurement errors.

| Observable | O19 | O28 |
|---|---:|---:|
| Measured luminosity, \(10^{43}\,\mathrm{erg\,s^{-1}}\) | 16.57 | 7.36 |
| Reference median luminosity at weak-lensing mass | 62.50 | 16.56 |
| Measured core-excised temperature | 2.10 keV | 3.20 keV |
| Reference median temperature at weak-lensing mass | 8.51 keV | 4.71 keV |
| Reference median temperature given measured luminosity | 5.71 keV | 3.60 keV |
| Conditional temperature residual in model standard deviations | −4.41 | −0.46 |

Across the declared mass-prior, extra lensing scatter and measurement
covariance controls, O19's conditional temperature residual ranges
from −4.45 to −3.84 standard deviations at the native WtG scatter, or
−3.30 to −2.86 with doubled intrinsic scatter. O28 remains within
0.52 conditional standard deviations across the full grid. These are
residual scales in specified reference models. An abundance estimate
requires the original selection and full predictive distributions.

## Pressure and positional controls

The central observed \(Y_{200,\mathrm{O19}}/Y_{200,\mathrm{O28}}\)
is 0.288. The ratio under a common \(E^{2/3}M_{200}^{5/3}\) control at
the central masses is 4.66. In linear units the signed difference is
\(-135.0\times10^{-6}\,\mathrm{Mpc^2}\) at central values. Its
measurement-propagation probability of being negative is 0.992 under
the stated independent-error approximation and 0.987–0.995 when
varying between-cluster mass correlation by ±0.5. Negative measured-Y
draws remain in the calculation, including about 25% for O19 under
the Gaussian approximation. This is a pairwise contrast anchored on
O28. It supplies neither a population tail probability nor a fit to
the \(Y_{500}\) relation shown by Tang et al. [ACT and lensing
summaries, Andreon and Radovich, Table 1](https://arxiv.org/html/2511.08693v1)

| Projected centroid separation | O19 | O28 |
|---|---:|---:|
| X-ray peak to weak-lensing centre | 16.30 arcsec / 90.4 kpc | 26.57 arcsec / 121.9 kpc |
| X-ray peak to galaxy barycentre | 35.96 arcsec / 199.5 kpc | 26.57 arcsec / 121.9 kpc |

The X-ray-to-galaxy offsets are 0.165 and 0.130 times the reported
\(r_{500}\). O28's lensing and galaxy positions coincide to the
published precision. Position covariances are required to assign
uncertainties to these offsets. Both quantities use the X-ray peak
coordinate, rather than a gas-mass centroid.

## Verification and scope

Cholesky whitening and conditional-Gaussian elimination agree.
Adaptive integration and 64-node Gauss–Hermite integration agree
for the SZ sign probability to within \(6.7\times10^{-12}\).
Great-circle angles agree with the tangent-plane calculation at the
specified angular tolerance. Radii independently computed from the
rounded masses are within 0.4% of the source radii.
Run `python -B control_v1.py NEW_RECEIPT.json` with the pinned
transcription, NumPy 2.3.5 and SciPy 1.16.3. The receipt replayed byte
for byte.

O19 was targeted as an SZ–mass outlier. O28 was targeted as a possible
X-ray luminosity–mass outlier. Recovering the joint shear-peak and
gas-observable selection, shared aperture/mass/SZ covariance, and
projected gas profiles is required for a population comparison.
A matched merger forward model and action-derived ITSM predictions
for shear and gas observables remain open. Rule-9 is deferred,
`physics_pass=false` and `gate_effect=NONE`.
