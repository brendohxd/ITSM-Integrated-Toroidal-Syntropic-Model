# CMB acoustic compression and held-out lensing

**Result.** The Gaussian and remapping controls passed. The fixed test requiring both alternatives to exceed 2% RMS lensing change failed for $w=-1.2$ at both numerical resolutions. The receipt is `CONTROL_DISCREPANCY`, with 43 of 45 checks passing. It replayed byte for byte.

## Acoustic matching

The likelihood control uses the three-dimensional mean and covariance of [Lodha et al., v1 equations 18–19](https://arxiv.org/html/2611.33334v1). CAMB's `thetastar` is already in $100\theta_*$ units. The code evaluates the complete correlated Gaussian using Cholesky whitening and compares it with a matrix solve. Converting the first coordinate to radians preserves the quadratic form and changes the normalized log density by the expected Jacobian. A deliberately off-center point gave $\chi^2=3.712402$, with a maximum numerical discrepancy below $2\times10^{-13}$ among those controls.

The fixed-density calculations shoot on $H_0$ to match the exact acoustic angle. They use standard early physics, $\sum m_\nu=0.06$ eV, and CAMB's Recfast recombination. The published compression uses CosmoRec. That difference matters if using the likelihood for precision inference. Here the same numerical convention is applied to all three controls. The acoustic angle differs from the target by at most $1.72\times10^{-6}$ in $100\theta_*$ units. The angle recovered as $100r_*/D_M(z_*)$ agrees with the derived output. The three $H_0$ values are matching solutions, with no cosmological fit or uncertainty implied.

## Held-out response

Higher-resolution comparisons are with the flat LambdaCDM reference, which has $H_0=67.8767$ km/s/Mpc. Numbers in spectral columns are unweighted fractional RMS percentages on the frozen multipole bands.

| GR control | Matched $H_0$ (km/s/Mpc) | Lensing potential PP | Native lensed TT / EE | TT / EE with common lensing kernel | Low-multipole unlensed TT |
|---|---:|---:|---:|---:|---:|
| $w=-0.8$ | 61.9587 | 2.406% | 0.0388% / 0.1143% | 0.00192% / 0.000696% | 1.321% |
| $w=-1.2$ | 74.1478 | 1.532% | 0.0253% / 0.0749% | 0.00106% / 0.000100% | 1.033% |

The common-kernel comparison applies CAMB's external lensing remapping to each model's own unlensed spectra. The LambdaCDM self-remapping agrees with native lensing to within $2.5\times10^{-10}$ relative RMS. The held-out PP differences change by less than $1.2\times10^{-6}$ in fractional RMS on moving from standard to higher resolution. The sub-threshold result therefore survives the registered resolution check.

This is a controlled example of how different GR expansion histories can share the acoustic calibration while changing lensing and the large-angle TT spectrum. Low-multipole TT includes several contributions, so the reported RMS is a diagnostic for the full unlensed spectrum. The calculation does not isolate an ISW likelihood or implement the authors' free lensing spline or observational likelihood. An ITSM fit must first establish the pre-recombination assumptions behind this compression and predict its own late-time Weyl response. Use the acoustic compression in place of its parent CMB likelihood when appropriate, with any shared reconstruction likelihood overlap accounted for.

## Reproduce

Use CAMB 1.6.6 with four OpenMP threads and a fresh receipt path. Run from the repository root.

```powershell
$env:OMP_NUM_THREADS = '4'
python -B Theory/Gates/COS-001/CMB_ACOUSTIC_LENSING_CONTROL_V1_2026-12-12/control.py --output .local/itsm-context/cmb-acoustic-fresh.json
```

[Receipt](results/control.json) · [Frozen contract](CONTRACT.md) · [Inputs](inputs.json)

The first serialization attempt encountered a NumPy boolean that the JSON writer could not encode. Its [partial output](results/attempt_01_partial.txt) is retained. The correction casts check values to standard booleans and serializes before opening the output path. No numerical equations or tolerances were changed. The original local traceback has SHA-256 `35027d1f07909446f00a3cdbb81c5676a620b90610719e7e1c02efecc761b03c`.

Rule 9 deferred. ITSM action closure and joint CMB/BAO/SN inference remain open. `physics_pass=false`, `gate_effect=NONE`.
