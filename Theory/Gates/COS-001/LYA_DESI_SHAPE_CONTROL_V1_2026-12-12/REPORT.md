# DESI DR1 Lyα shape information after nuisance projection

**Result.** In a tree-order control weighted by the DESI DR1 high-SNR QMLE covariance, the two amplitude-and-slope directions captured over 99.8% of the fixed-nuisance squared response for the three tested matter-power steps. After projecting out the six flux nuisance directions, they retained **48.4%** and **87.2%** of the nonzero information in the intermediate and published step fixtures, respectively. The broad step was almost entirely absorbed by the nuisance directions. All nine checks passed and the receipt replayed byte for byte.

## Data and scope

The [DESI DR1 QMLE measurement paper](https://arxiv.org/html/2505.07974v2) identifies the [public release](https://zenodo.org/records/16943723). We used the high-SNR continuum-corrected FITS file pinned in the [collaboration cosmology code](https://github.com/igmhub/cup1d/tree/f3636cd74e5c16126b94bc01b92ccc7a50f30984/data/p1d_measurements/Karacayli2025). The direct Zenodo archive download timed out and its partial bytes remain in the ignored cache. The FITS file provides 1,020 rows. Applying the forecast paper's velocity-wavenumber and redshift cuts selects 324 observations in six redshift slices. The selected total covariance agrees with the sum of its statistical and systematic components, and with the tabulated diagonal errors. Only the bin coordinates and covariance enter. The blinded flux measurements are unused.

The control uses equations 5 and 22–27 and the printed fiducial biases of the [DESI DR1 shape forecast](https://arxiv.org/html/2612.02564v1). The linear matter power comes from CAMB instead of CLASS, with one 0.06 eV massive neutrino as a declared fixture. In the growth-normalized linear velocity convention, the tree integrand contains the factor $(1+\beta k_\parallel^2/q^2)^2$. We retain the radial thermal damping and the additive projection counterterm. The 1D power transforms to velocity units with a single factor $H(z)/(1+z)$ when using comoving Mpc. Direct velocity and comoving quadratures agree. The upper integration endpoint is six times the published transverse damping wavenumber, where the damping factor is $e^{-36}$. The physical importance of varying the transverse damping prescription is outside this fixed-regulator check.

## Full response and compressed directions

The two directions are the flux responses to uniform log matter-power amplitude and a global log slope at the pivot. Both the signal and nuisance derivatives are whitened with the same covariance. The squared component in the span of the two directions is divided by the full squared response. The profiled calculation removes all six linear nuisance directions from both the response and the compression before taking that ratio. It is a local uninformative-nuisance calculation, without the paper's contaminant model or its moderate and aggressive priors.

| Step scale in h/Mpc | Fixed-nuisance Fisher S/N | Profiled Fisher S/N | Profiled squared response retained |
|---:|---:|---:|---:|
| 0.05 | 66.58 | 0.0000052 | Near-null |
| 0.5 | 66.49 | 0.799 | 48.4% |
| 2.0 (published shape) | 61.83 | 5.261 | 87.2% |

The uniform-rescaling check gives zero response after profiling to numerical precision. At tree order, the amplitude direction is a linear combination of the flux normalization and counterterm derivatives. The profiled two-direction span therefore has rank one in this control. The broad step has a plateau in matter power throughout the pivot window, so its large fixed-nuisance response also largely disappears. For the 2 h/Mpc fixture, doubling the integration resolution changes the profiled S/N by $4.48\times10^{-6}$. The receipt also records the pivot-window matter log-amplitude and slope changes for all three steps.

The numbers quantify response geometry in this scoped control. They are not exclusion limits, detection significances from DESI flux residuals, or a reproduction of the full one-loop forecast. A transfer response in ITSM could change both the density and velocity kernels and the gas dynamics. It needs a same-action prediction, independently validated hydrodynamic anchors and IGM and contaminant marginalization before a physical Lyα likelihood is justified.

## Replay

Fetch the pinned FITS URL in [inputs.json](inputs.json) to the ignored evidence directory. The executable verifies the input digests first. Run with four computation threads and a fresh output path.

```powershell
$env:OMP_NUM_THREADS = '4'
$env:OPENBLAS_NUM_THREADS = '4'
$env:MKL_NUM_THREADS = '4'
python -B Theory/Gates/COS-001/LYA_DESI_SHAPE_CONTROL_V1_2026-12-12/control.py --data .local/itsm-context/lya-desi-2026-12-12/desi_snr3.fits --output .local/itsm-context/lya-desi-fresh.json
```

[Frozen contract](CONTRACT.md) · [Receipt](results/control.json)

The complete one-loop DESI forecast, the PRIYA posterior and the ITSM scale- and redshift-dependent flux response remain open. Rule 9 deferred. `physics_pass=false`, `gate_effect=NONE`.
