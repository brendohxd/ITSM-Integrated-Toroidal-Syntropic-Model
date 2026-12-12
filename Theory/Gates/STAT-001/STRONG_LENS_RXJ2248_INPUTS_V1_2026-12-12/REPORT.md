# RXJ2248 released astrometry and image likelihood

**12 December 2026 · Methods only · Rule-9 deferred**

The [Bergamini 2019 RXJ2248 release](https://www.fe.infn.it/astro/lensing/RXJ2248_Bergamini19/)
has 55 active images in 20 spectroscopic families and nine commented-out
entries. The 55 active IDs match the released residual table, and the
family count agrees with [Bergamini et al. Table 1](https://www.aanda.org/articles/aa/pdf/2019/11/aa35974-19.pdf).
The redshifts range from 0.7301 to 6.112. The two images in family 29
have 0.96313 arcsec errors, twice the 0.48157 arcsec error on the other
53 images. Family 8 contributes 24.5% of the summed family chi-square.

| Quantity | Recomputed from released residuals | Reported in release |
| --- | ---: | ---: |
| Image-plane RMS, arcsec | 0.54937 | 0.55 |
| Chi-square, using per-image errors | 69.83959 | 69.90 |
| Sum of displayed family chi-square values | 69.90 | 69.90 |
| Normalized image log likelihood | −58.39753 | −58.43 |

Propagating the two-decimal residual rounding gives a conservative Gaussian
log-likelihood interval of [−59.0312, −57.7752]. On the incumbent residuals,
using a uniform 0.48 arcsec error gives chi-square 72.05 and log likelihood
−56.37. At 0.20 arcsec, those become 414.98 and −131.54. These are noise
convention diagnostics at a fixed solution. All comparative fits will need
to use the same errors, family selection and likelihood normalization.

## Input provenance and next boundary

Direct requests for the native files returned connection resets. The retained
CSVs are column-selected numeric extractions of the web-rendered
[arc table](https://www.fe.infn.it/astro/lensing/RXJ2248_Bergamini19/obs_arcs.dat)
and [residual table](https://www.fe.infn.it/astro/lensing/RXJ2248_Bergamini19/chires.dat).
Their hashes pin the extracted inputs. Native file byte identity is
unverified. Run `python -B audit.py --output <fresh-directory>` to replay
the [receipt](results/receipt.json).

[Lombardi v1](https://arxiv.org/html/2612.02902v1) reports 56 images in
21 families for its real-cluster refit and uses the contrast-posterior
median as the principal cluster mock truth. The public 2019 constraints
and best-fit residuals establish a baseline and do not identify that
refit's added or changed inputs. Exact comparison needs the versioned
21-family catalogue, the numerical mock truth and the image selection
and matching implementation. This checkpoint replays the released
likelihood arithmetic. It does not solve the nonlinear lens model.

The official [VENUS Data Products page](https://jwst-venus.github.io/data.html)
still showed placeholders for the public lens models and catalogue release
when checked. The [VENUS preprint](https://arxiv.org/html/2611.33142v1)
describes a forthcoming public model release. Held-out VENUS fitting
requires those products or an independently constructed and frozen image
catalogue. Proceed with independent cluster controls while these inputs
are unresolved. `physics_pass=false`, `gate_effect=NONE`.
