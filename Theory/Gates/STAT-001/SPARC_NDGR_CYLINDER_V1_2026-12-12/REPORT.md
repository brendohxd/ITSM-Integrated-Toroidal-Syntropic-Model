# Cylindrical ND-GR forward solver and CamB sentinel

**12 December 2026 · Methods only · Rule-9 deferred**

The cylindrical radial solver passes independent integration checks. Under
the registered public-input likelihood, the CamB calculation yields
`log Z = −28.177` and posterior mean chi-square per point `1.716`. The
[published values](https://arxiv.org/pdf/2612.15602v1) are −26.9 and 1.08.
The differences, −1.277 and +0.636 respectively, exceed the predeclared
tolerances. The result holds production comparison on the frozen 143-galaxy
cohort until the likelihood discrepancy is independently explained.

## Forward operator

With the first observation as the inner integration radius, solve
$U''=(U+V_{\rm bar}^2)/(L_{\rm ax}R)$ and add the paper's two homogeneous
modes. For each interval write $V_{\rm bar}^2=A+B R$ and change variables to
$x=2\sqrt{R/L_{\rm ax}}$. The two Green integrals, after absorbing their
factor of one half, reduce to endpoint differences of
$A I_0(x)+(B L_{\rm ax}/4)x^2 I_2(x)$ and
$-A K_0(x)-(B L_{\rm ax}/4)x^2 K_2(x)$. Their accumulation keeps the
particular solution and its derivative zero at the first radius. Across three
parameter fixtures the maximum squared-speed differences are
$1.50\times10^{-12}$ against adaptive quadrature and
$2.18\times10^{-11}$ against an independent initial-value integration, in
$(\mathrm{km/s})^2$.

## Discrepancy and boundaries

- The [author-cited ZIP](https://zenodo.org/records/16284118) has the published
  MD5 and matches all 175 local rotation-curve files byte for byte.
- The first [uniform-prior integration](results/receipt.json) missed its
  numerical gate. It is retained. The [importance integration](results/importance_receipt.json)
  passes that gate. Its across-scramble spreads are 0.0272 in log evidence
  and 0.0322 in chi-square per point. The pooled last-level shifts are 0.0264
  and 0.0103. The mixture preserves support over the whole prior.
- The normalized Gaussian likelihood is one explicit convention for the
  constant in Eq. 79. Changing only that additive constant shifts log
  evidence without shifting posterior mean chi-square. CamB has zero bulge
  at all radii and positive gas velocities, so omission of its absent bulge
  and the signed gas convention do not explain the chi-square discrepancy.
- The handling of nonphysical predicted squared speeds and the authors'
  exact fitted inputs, likelihood implementation and posterior outputs
  still need confirmation. A second independently frozen sentinel or the
  authors' code and likelihood evaluations can help localize the difference.

For replay, run `audit.py` and `importance.py` with `--output <fresh-directory>`,
and `check_archive.py <cited-zip> --output <fresh-directory>`. The calculation
used NumPy 2.3.5, SciPy 1.16.3 and one OpenBLAS thread. All three receipts
replayed byte for byte. This is a public-input reproduction discrepancy
for one comparator sentinel. The separate ITSM SPARC sampling hold remains.
`physics_pass=false`, `gate_effect=NONE`.
