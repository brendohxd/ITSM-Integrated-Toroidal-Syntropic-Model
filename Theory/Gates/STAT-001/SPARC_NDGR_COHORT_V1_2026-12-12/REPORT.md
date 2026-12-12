# ND-GR SPARC cohort and published-statistic audit

**12 December 2026 · Methods only · Rule-9 deferred**

The exact common cohort in [Kumar, Enzi & Bacon, v1](https://arxiv.org/pdf/2612.15602v1) is reproduced by name. The 175 local rotation curves yield 10 with fewer than six radial points. Appendix D reports 24 failed model fits across another 22 galaxies using a maximum rank-normalized split R-hat threshold of 1.04. Removing both groups gives the same 143 galaxies independently extracted from each of Tables 9 and 10. The [full ledger](results/coverage.csv) records all three groups, nominal inclinations, quality flags and the failed fits. Nine retained galaxies are quality 3 and nine have inclination below 30 degrees. Applying either additional cut changes the cohort.

## What the published statistics reproduce

The medians recomputed from the four rounded Table 9 columns are 1.38 (spherical plus tidal), 1.03 (cylindrical), 2.42 (MOND), and 1.25 (SHMR NFW). These are posterior averages of chi-square divided by the number of radial points, per Eqs. 80–81. The summary table reports more precision and gives 1.242 for SHMR NFW while Appendix D gives 1.25. The individual rounded rows alone cannot reproduce 1.242 by rounding their median to the nearest hundredth. Keep the discrepancy open pending unrounded outputs or an explanation of the aggregation.

All six Table 10 sums recomputed from the printed rows agree within 0.6 log units, inside the worst-case 7.2-log-unit rounding bound. Over the full cohort the reported cylindrical log Bayes factor versus SHMR NFW is about −3,852. The paper reports about +579 on its 121-galaxy goodness-of-fit-selected subset. The full cohort and the selected subset address different questions. In the cylindrical versus SHMR NFW column, 96 printed values are strictly positive while the table reports 97. NGC5907 is the sole printed zero, so rounding can account for the one-count difference. The unrounded sign remains unverified.

## Frozen reproduction boundary

The paper gives a Gaussian radial likelihood, nominal catalogue geometry, uniform disc and bulge mass-to-light priors on [0, 10], and model-specific priors in Tables 3–4. For cylindrical ND-GR it specifies `log10(L_ax/R_max)` on [0, 1], `log10(C_cyl/V_last^2)` on [−3, 3], and `q_cyl` on [−1, 0]. Its baryonic squared velocity is interpolated linearly between measured radii for the cylindrical Green-function integral. Preserve the signed gas convention and check interpolation, initial normalization and parameter support against the authors' implementation before declaring fit reproduction. Distance and inclination uncertainties belong in a separately labeled shared-nuisance extension. In held-out work any rescaling that uses the last measured velocity must be frozen from training data or replaced by an independently specified physical scale.

Supporting research data are available by author request according to the paper. This audit had the versioned PDF, the local rotation curves and the archived nuisance table. Exact fit reproduction still needs numerical control of the published forward solver, prior and mask details, and checks against unrounded posterior or evidence outputs when available. No fresh sampler was run. No ITSM-versus-ND-GR model preference follows, and the separate 18-object SPARC sampling hold remains. Continue with a cylindrical forward-solver and sentinel likelihood reproduction using the published equations, then rerun the frozen cohort with matched comparators.

## Replay

Retrieve the [versioned PDF](https://arxiv.org/pdf/2612.15602v1) and run `python -B audit.py <pdf-path> --output <fresh-directory>` from this package with Poppler `pdftotext` on PATH or the checked MiKTeX executable. [Input pins](inputs.json) cover the exact PDF and 176 local data files. Both the coverage CSV and [receipt](results/receipt.json) were reproduced byte for byte. `physics_pass=false`, `gate_effect=NONE`.
