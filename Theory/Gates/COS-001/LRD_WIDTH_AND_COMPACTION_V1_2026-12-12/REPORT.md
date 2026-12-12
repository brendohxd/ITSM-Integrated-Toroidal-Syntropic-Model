# Little-red-dot widths and merger compaction

**Result.** The independent regression reproduces the published median width–luminosity slope **0.170** and intrinsic scatter **0.054 dex** for the 29-object LRD sample. The controlled merger and envelope calculations reproduce their published normalizations and distinguish the part tested by each observation. All 14 checks passed and the receipt replayed byte for byte.

## Observed width relation

We used the [Wang catalogue and full per-source covariance release](https://github.com/NianSi-AI/lrd-width-luminosity/tree/8e892e19b58189b239cc9d4a5fb0d813072e4b37), reproducing [Wang's equations 1–2](https://arxiv.org/html/2611.24217v1) by direct grid integration with an analytical Gaussian intercept integral. The two catalogue representations agree for the 29 LRDs and 15 comparison objects. The CSV calls the comparison class “other” and the regression archive calls it “non-LRD”. Their source IDs, luminosities, widths and log covariances match.

| Fit | Median width–luminosity slope | Intrinsic scatter, dex | Constant-width penalty, $\Delta(-2\ln L)$ |
|---|---:|---:|---:|
| LRD, full formal covariance | 0.170 | 0.054 | 28.77 |
| LRD, 0.060 dex repeat floor | 0.172 | 0.018 | 27.59 |
| LRD, three most luminous omitted | 0.088 | 0.040 | 4.46 |
| Other broad-line sources | 0.039 | 0.154 | 0.15 |

The slope persists under the repeat floor, while the inferred intrinsic scatter shrinks. The three brightest sources drive much of the constant-width penalty. A constant virial mass also fits poorly in the full LRD sample, with a penalty of 66.33 under the same residual model. A population in which virial mass and luminosity covary can still give a positive width slope. An envelope population may also have temperature or optical depth that varies systematically. These conditional fit penalties discriminate the fixed slope prescriptions, with no evidence calculation or population-mechanism verdict.

## Envelope and compaction controls

Using [Urrutia et al., equations 27 and 39–41](https://arxiv.org/html/2612.04417v1), the constant-$T_e$, constant-$\tau$ scattering coefficient is **615–763 km/s per unit optical depth** over the stated temperature range. The endpoints at depths 2.4–3 give 1,477–2,290 km/s. Twenty-one of 29 Gaussian widths fall in that interval in a direct numerical comparison. The eight outside are retained in the receipt, and different line-profile definitions prevent treating this band check as a fit.

The same Hα luminosities give a median $\log_{10}(M/M_\odot)$ of **7.29** from the virial estimator and **5.82–5.94** from the fixed Eddington-envelope Hα yield of 0.020–0.026. These are two conversions of the same data. Discriminating them needs independent dynamics or a radiative-transfer model with constrained temperature and optical depth.

The Gaussian low-spin calculation reproduces a maximum mean size offset of **−0.53 to −0.45 dex** at the published 1–3% abundance and 0.20 dex parent scatter. That parent distribution cannot explain the published −0.86 dex mean by selecting its smallest galaxies alone. The two-Plummer size equation at the model's $\xi^2=0.05$ gives $R_{1/2}/R_{\rm disc}=0.710$, **0.224**, and **0.070** for core-light fractions 0.25, 0.50 and 0.75. Direct projected-light root finding agrees with the closed form. The rapid size change is a property of redistributing light between two scales. The merger rates and the full redshift-dependent population fit were beyond this checkpoint.

## Discrimination to carry forward

In the independent **Rosetta Stone** [multi-line comparison](https://arxiv.org/html/2507.08929v1), fixing all three hydrogen profiles to shared intrinsic and scattering parameters costs **ΔBIC = 321** relative to shared scattering with line-specific intrinsic widths. That is a replay of reported fit statistics from one object. It supplies a check against a universal scattering-only explanation alongside the measured population slope. [Resolved QSO1 dynamics](https://doi.org/10.1038/s41586-026-10579-4) provide a separate mass observable outside this 44-object sample.

Freeze a future held-out test using the **joint** distribution of UV and optical sizes, disturbance or close-pair rate, multi-line profile shapes and independent dynamical-to-virial mass ratio at fixed luminosity and redshift. Compare a merger-driven population, a matched SIDM population and any physically admitted ITSM prediction with identical selection and resolution. This specifies observables for a future discriminating test. It does not yet supply a distinguishing ITSM prediction.

## Replay and scope

Use the exact archive files and digests in [inputs.json](inputs.json), with fresh output.

```powershell
python -B Theory/Gates/COS-001/LRD_WIDTH_AND_COMPACTION_V1_2026-12-12/control.py --data .local/itsm-context/lrd-2026-12-12 --output .local/itsm-context/lrd-fresh.json
```

The first two preflight runs are retained in the ignored optimizer cache. One exposed the catalogue label difference (SHA-256 `e146f3cebb4b8500ac534d9213a8e91d384689dd4d7fbe03fa6962769a456752`). The next exposed NumPy boolean JSON serialization (SHA-256 `a9e2daa99753451bed22db016722b95369ae7d5872575ee3d50f5c284382e87d`). The corrections map documented labels and serialize native booleans, with no change to the source data or acceptance rules.

[Frozen contract](CONTRACT.md) · [Receipt](results/control.json)

The 44-object replay is a summary-level population regression. A new simultaneous spectral-pixel fit, the sample-selection reconstruction, the full merger/SIDM population controls and a physically predicted ITSM abundance and morphology remain open. Rule 9 deferred. `physics_pass=false`, `gate_effect=NONE`.
