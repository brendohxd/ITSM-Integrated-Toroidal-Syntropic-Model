# Supernova selection-bias and anchor control

**Result.** The public-catalogue calculation recovered the two sample counts, the strong DES-Dovekie sensitivity to removing the bias correction, the weak net Pantheon+ sensitivity, and the DES low-redshift offset under the registered fit. One of 64 checks missed its frozen tolerance. Freeing the DES drift amplitude alone enlarged the matter-density uncertainty by a factor of **1.496**, compared with **1.73** in Holme and Appleby. The numerical receipt replayed byte for byte.

## Inputs and method

The fit uses the light-curve quantities and total covariance from the [Pantheon+ release](https://github.com/PantheonPlusSH0ES/DataRelease) and [DES-Dovekie release](https://github.com/des-science/DES-SN5YR), applying the Tripp model in [Holme and Appleby v1](https://arxiv.org/html/2612.06929v1). Pantheon+ drops four cross-survey aliases after candidate-ID deduplication. The alias pairs have matching coordinates and heliocentric redshifts, and peak epochs within two days. DES metadata are joined in Hubble-diagram order by candidate and survey, with exact redshift agreement. The selected covariance is obtained by solving against the full released precision before retaining the selected rows. A precision submatrix would condition on the discarded observations. DES loses 67 high-variance rows after its redshift cut. The lowest tabulated core-collapse probability among those rows is 0.9999. The [cohort ledger](results/cohort.tsv) records the released row and group for every retained entry.

We fit flat LambdaCDM with independent catalogue nuisance parameters. The fiducial design includes stretch, colour, absolute magnitude and the fixed host-mass split. Whitened QR regression integrates the Gaussian linear nuisance directions at each matter density. The design determinant is constant within each fit. Published broad drift and anchor priors have negligible excluded Gaussian probability on the weighted grid. The matter-density posterior uses deterministic quadrature and an independent finer resolution. These numerical choices replace MCMC for this SN-only problem. The smooth bias uses an unweighted regression spline with equal-count knots. The paper's exact spline implementation was unavailable in the sources inspected.

## Comparison

Shifts are relative to the fiducial matter-density posterior mean, in units of its own standard deviation. Bounds and covariances are held fixed within each catalogue's comparison.

| Quantity | Pantheon+ reproduced | Pantheon+ published | DES-Dovekie reproduced | DES-Dovekie published |
|---|---:|---:|---:|---:|
| Sample size | 1259 | 1259 | 1746 | 1746 |
| Fiducial matter-density mean ± SD | 0.3290 ± 0.0194 | 0.327 ± 0.019 | 0.3314 ± 0.0154 | 0.331 ± 0.015 |
| Full bias removal shift | +0.066 | +0.25 | +4.735 | +4.75 |
| Smooth only removal shift | −1.024 | −1.05 | +3.139 | +3.22 |
| Scatter only removal shift | +1.115 | +1.36 | +1.533 | +1.47 |
| Low-redshift offset, mag | +0.0041 ± 0.0146 | +0.004 ± 0.015 | +0.0367 ± 0.0164 | +0.038 ± 0.018 |
| Drift-only width ratio | 1.001 | 1.00 | 1.496 | 1.73 |
| Width ratio freeing both templates | 1.254 | 1.30 | 1.548 | 1.71 |

The local projected DES bias-off shift is 4.53 fiducial standard deviations, compared with 4.73 in the nonlinear calculation. The opposite-sign Pantheon+ smooth and scatter variations nearly cancel. That cancellation explains the small net shift without requiring either component to vanish. The DES low-redshift offset reduced best-fit chi-square by 5.09 under this nuisance extension. The change in fit quality alone does not determine model evidence.

The DES drift width discrepancy remains after numerical refinement. Quantifying how it depends on spline boundaries, weighting and the authors' exact pipeline is open. This study reproduces the direction and size of the main diagnostic on both samples within the declared tolerances. It does not reproduce the original joint CPL fit or an ITSM likelihood. The official statistical plus systematic covariances already include bias-related effects. Treat the extra freedom as a documented sensitivity test and account for overlap before interpreting a joint likelihood.

## Replay

Download the six public inputs to an ignored local directory using the URLs and names in [inputs.json](inputs.json). The executable verifies their SHA-256 digests and the pinned repository inputs before reading the data. Use four BLAS threads and fresh paths, for example:

```powershell
$env:OPENBLAS_NUM_THREADS = '4'
$env:MKL_NUM_THREADS = '4'
python -B Theory/Gates/COS-001/SN_BIAS_TEMPLATE_V1_2026-12-12/control.py --data .local/itsm-context/sn-bias-2026-12-12 --output .local/itsm-context/sn-replay.json --cohort .local/itsm-context/sn-cohort.tsv
```

[Numerical receipt](results/control.json) · [Frozen contract](CONTRACT.md)

Rule 9 deferred. `physics_pass=false`, `gate_effect=NONE`.
