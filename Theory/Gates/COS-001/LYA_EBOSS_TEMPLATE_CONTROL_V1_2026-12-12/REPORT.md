# eBOSS Lyα template replay and covariance masking

**Result.** We reproduced the released observed-data-vector Fisher result at **S/N = 4.71154068**, matching 4.711541 to its printed precision, and matched each of the 13 redshift slices. The first replay, using the current upstream low-wavenumber rule with the older covariance, gave **5.15058438**. Both results are retained. The final receipt passes 11 numerical checks and replays byte for byte.

## Source version explains the mismatch

The [released analysis branch](https://github.com/garciaeh77/lya_emulator/tree/b98b655558998c3d4f12ea2a1fe79003709353ff/dde_analysis) bundles the eBOSS DR14 flux inputs and digitized Union3 ratios. The [historical Fisher summary](https://github.com/garciaeh77/lya_emulator/blob/cb6c73d100f40728af68b1b352b4ceda29a4e319/dde_analysis/results/fisher_data_vector/fisher_data_vector_all_z.txt) uses measured flux as the fiducial. It predates the [December template change](https://github.com/garciaeh77/lya_emulator/commit/e5226b11722f67ef18044aa3df87fb000e0d369d), which switched the response below the sampled wavenumber support from zero to the value at the boundary. The whitened score with the older response reproduces the reference. The two responses agree inside the wavenumber support. The [first receipt](results/current_template_attempt.json) preserves the failed comparison.

This is the source archive's data-vector diagnostic, distinct from the emulator-MAP forecast and the marginalized $\epsilon<0.572$ reported by [García Escudero et al.](https://arxiv.org/html/2612.15935v1). It uses the measured flux and its published covariance, with no emulator prediction, fit to the residual vector or IGM marginalization.

## Boosting errors and deleting bins

For $2.6\le z\le4.0$, the low-$k$ boundary selects 32 of 280 bins. These comparisons all use the current clamped response, with the same measured-flux fiducial.

| Treatment | Fisher information | S/N |
|---|---:|---:|
| Unmodified covariance | 20.82682 | 4.56364 |
| Published 1000-fold variance boost | 17.73431 | 4.21121 |
| Exact deletion | 17.20976 | 4.14846 |
| Infinite-boost limit | 17.83512 | 4.22316 |

Write $H$ for supported bins, $L$ for low-$k$ bins, $s$ for the flux response and $C$ for its data covariance. For a boost $b$ applied by congruence, the score is

$$
s_H^T C_{HH}^{-1}s_H
+ \left(s_L/\sqrt b-C_{LH}C_{HH}^{-1}s_H\right)^T
\left(C_{LL}-C_{LH}C_{HH}^{-1}C_{HL}\right)^{-1}
\left(s_L/\sqrt b-C_{LH}C_{HH}^{-1}s_H\right).
$$

Exact deletion leaves the first term. As $b$ tends to infinity the other term retains the cross-covariance contribution, **0.62536** for this fixture. The effect vanishes in the diagonal covariance control. This is a direct distinction between the two likelihood operations. Its impact on the paper's posterior requires rerunning its emulator likelihood with nuisance parameters.

## Response specificity

In the exact-deletion covariance, multiplying the Union3 signal by $\ln(k/0.009)$ leaves 96.9% of the tilted response's squared norm orthogonal to the Union3 template. An equal-norm response obtained from that residual has zero template amplitude to the tested precision. These constructed shapes demonstrate what a single template amplitude measures. An ITSM constraint still needs its own flux response, verified against hydrodynamic simulations and marginalized over the IGM and observational corrections.

## Replay

Retrieve the files listed in [inputs.json](inputs.json) from its pinned upstream base and keep the specified basenames in an ignored directory. The executable checks their SHA-256 digests before use.

```powershell
$env:OPENBLAS_NUM_THREADS = '4'
$env:MKL_NUM_THREADS = '4'
python -B Theory/Gates/COS-001/LYA_EBOSS_TEMPLATE_CONTROL_V1_2026-12-12/control.py --data .local/itsm-context/lya-2026-12-12 --output .local/itsm-context/lya-fresh.json
```

[Frozen contract](CONTRACT.md) · [Receipt](results/control.json)

Advance the independent DESI DR1 shape control. The full PRIYA posterior reproduction and the action-derived ITSM flux response remain open. Rule 9 deferred. `physics_pass=false`, `gate_effect=NONE`.
