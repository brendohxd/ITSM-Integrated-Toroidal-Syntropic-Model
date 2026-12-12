# ZENITH-z13 measurement and conditional selection control

**Result.** The published flux averages reproduce continuum-break significances of **3.89σ**, **7.15σ** and **8.28σ** for visits 8, 17 and the stack. The reported angular radius gives **361 pc** with Planck18. An illustrative luminosity-function integration gives **3.29–3.34** parent objects before selection in the declared box, with a much wider range after imposing possible selection. All eight checks passed and the numerical receipt replayed byte for byte.

## Source measurements

The spectroscopic record is from [Akins et al. v1, Table 1 and Appendix A](https://arxiv.org/html/2612.06395v1), with the survey verified against [JWST GO 7417](https://www.stsci.edu/jwst/science-execution/program-information?id=7417). At $z=13.47$, Lyα falls at **1.759 μm** and Hα at **9.496 μm**. The confirmation relies on the continuum break and spectral modeling. The UV line limits, redshift and brightness uncertainties are carried as reported. The calculation reproduces the source-summary statistics using independent quoted errors. It leaves the original pixel-level fit and its redshift posteriors to the discovery analysis.

The visit-8 to visit-17 red-side flux ratio is **0.764 ± 0.119**, with the uncertainty from first-order propagation. The fixed common-flux case has $\chi^2=3.33$ on one degree of freedom, a difference of **1.82σ**. A single relative scale can absorb that difference, but the fitted scale supplies no independent estimate of slit throughput. The authors used wavelength-dependent photometric calibration.

At fixed published slope, a weighted nominal-filter calculation with F277W, F356W and F444W gives **44.8 ± 4.7 nJy** at observed rest-1500 Å and $M_{\rm UV}=-20.68$. That is 0.06 mag brighter than the published value. It is a shared-data cross-check that neglects filter integrals, band covariance and slope uncertainty. The published $M_{\rm UV}=-20.62$ corresponds to $L_\nu=7.69\times10^{28}$ erg s⁻¹ Hz⁻¹ and, at the computed radius, a mean surface luminosity of $9.41\times10^{28}$ erg s⁻¹ Hz⁻¹ kpc⁻² within the effective radius.

## Conditional counts

The two printed central luminosity functions from [McLeod et al. v1, Table 4](https://arxiv.org/html/2604.16666v1) reproduce the tabulated integrated UV luminosity densities to within 0.006 dex. We used that paper's flat $H_0=70$, $\Omega_m=0.3$ cosmology for the counts and kept its central fits fixed across $12.5\le z\le14.5$. The box covers $-21\le M_{\rm UV}\le-20.25$ and assumes the full **0.54 deg²** imaging geometry, giving **4.71 million Mpc³**. The double power-law and Schechter fits yield 3.29 and 3.34 objects before selection. These are central-fit illustrations. The luminosity-function surveys have some footprint overlap with COSMOS-Web and neither fit supplies a joint size distribution.

| Illustrative photometric recovery | Expected imaging-selected objects | Expected spectroscopic objects if 10–100% reach confirmation |
|---|---:|---:|
| Inclusive cut, 35–40% | 1.15–1.34 | 0.115–1.34 |
| Stricter cut, 15% | 0.49–0.50 | 0.049–0.50 |

The photometric recoveries are published **at the source's properties** and extended uniformly over the box only for these sensitivity calculations. The spectroscopic factors are hypothetical. For example, under the double power law with 40% imaging recovery and 100% confirmation, an illustrative 60% fractional field scatter changes the gamma-Poisson probability of at least one from 0.731 to 0.659. With 10% confirmation it is 0.121 under the same scatter. That change reflects the assumed follow-up denominator. It assigns no observed discovery probability or cosmological significance.

The publication gives local injection results and explains that prioritization and slit placement affected access to this target. The recovered inputs provide no joint selection matrix or parent-to-target-to-confirmed ledger. A survey comparison needs the multi-band mask and depth, $C(M,z,R,\beta,x,y)$, targeting and redshift-success probabilities, the joint size–luminosity population including a bursty conventional control, and an independently calibrated treatment of field variance. ITSM also needs its own expansion, growth and luminous population model.

## Replay

The executable verifies the pinned repository inputs and uses only the transcribed numerical source values in [inputs.json](inputs.json). Run with a fresh output.

```powershell
python -B Theory/Gates/COS-001/ZENITH_Z13_SELECTION_V1_2026-12-12/control.py --output .local/itsm-context/zenith-z13-fresh.json
```

[Frozen contract](CONTRACT.md) · [Receipt](results/control.json)

The empirical count comparison and reproductions have the bounds above. The jointly selected JWST likelihood and ITSM prediction remain open. Rule 9 deferred. `physics_pass=false`, `gate_effect=NONE`.
