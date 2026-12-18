# A12.7 stationary quadratic GR ringdown control — 18 December 2026

For SXS:BBH:4434, a complex quadratic term fixed by the separately
fitted (2,2) parent reduces the (4,4) waveform residual in all eight
start-time and resolution combinations. In the synthetic test, omitting
the same GR child can make a generic extra-mode statistic cross its
nominal threshold in GR-only data.

## Numerical relativity comparison

The stationary waveform uses \(h_{44}^{Q}=R(\chi_f)h_{22,220}^2\).
The parent fit uses the (2,2) mode on the same time interval. The
complex perturbative ratio comes from the prescribed sum of the two
spherical channels. At Lev4, \(M_f/M=0.9516135\),
\(\chi_f=0.686429\), and \(R=0.140008-0.002850i\). The parent complex
frequency in total-mass units is \(M\omega_{220}=0.553470-0.085423i\).
The child has twice its oscillation frequency and damping rate. The
linear (4,4,0) amplitude is fit in both comparisons. The quadratic
amplitude and phase are held fixed in the second fit.
[Waveform equations 21–24](https://arxiv.org/html/2612.25303v1) ·
[Coupling tables](https://arxiv.org/html/2410.14529v3#S8.SS2) ·
[SXS data](https://data.caltech.edu/records/fewwr-yv572)

The table gives the unweighted norm of the complex (4,4) residual as
a percentage of the data norm. All fits end at (80M) after the
sampled (2,2) peak.

| Start after peak | Lev3 linear | Lev3 with fixed child | Lev4 linear | Lev4 with fixed child |
|---:|---:|---:|---:|---:|
| (20M) | 19.35% | 7.62% | 19.34% | 7.62% |
| (30M) | 8.02% | 1.30% | 8.03% | 1.30% |
| (40M) | 3.54% | 0.84% | 3.54% | 0.83% |
| (50M) | 2.07% | 0.92% | 1.98% | 0.78% |

Halving the grid spacing changes the fixed-child residual by at most
0.076 percentage points. Before any phase alignment the direct
cross-resolution waveform differences are about 2.1%, so sub-percent
values in the table quantify agreement in each fit and do not determine
cross-resolution accuracy. Applying the ratio in remnant-mass strain
units gives the same ordering. The free-child diagnostic at (20M)
would require a complex multiplier of (1.306-0.421i) on the fixed
prediction at Lev4. This early discrepancy and the leftover parent
residual delimit what the stationary approximation can capture.

## Synthetic residual control

For a unit-norm shifted-frequency probe orthogonal to the linear-mode
basis, project the complex residual onto the probe and square its
magnitude. The two projected white-noise quadratures have unit
variance. Under the fixed null they give a central chi-square statistic
with two degrees of freedom. Any deterministic leftover shifts it
to the corresponding noncentral distribution. The test checked the
projection with direct time-domain white-noise draws and compared the
scored fractions with the analytic probabilities.

At linear-mode SNR 100 and a 1% threshold per window, the fractions
from 20,000 GR-only draws per arm are as follows.

| Start after peak | Quadratic term omitted | Exact subtraction | 10% child amplitude left |
|---:|---:|---:|---:|
| (20M) | 100.00% | 0.93% | 20.05% |
| (30M) | 100.00% | 0.95% | 3.01% |
| (40M) | 82.45% | 0.97% | 1.46% |
| (50M) | 13.15% | 1.07% | 1.00% |

The executable shuffled and masked population labels until scoring
finished. This is computational masking, with known construction and
an exact-child control that uses oracle knowledge. The probe is a
generic nuisance diagnostic. The reported fractions are conditional
on the synthetic waveform, noise, threshold and SNR convention.

## Replay and disposition

Fetch the six exact inputs named in the receipt from CaltechDATA.
Map each colon in the source filenames to a hyphen locally. Run
`python -B control_v1.py INPUT_DIR RES.json` with the package versions
recorded in the receipt and one OpenBLAS thread. The original and replay
receipts matched byte for byte. The initial loader warned that a
generic metadata file was absent. Passing the already pinned
resolution-specific metadata explicitly yielded identical results.

Full early-time TEOBPM calibration, independent cases beyond 4434,
detector projection and noise, and start-time trials remain open.
The ITSM recovery test still needs an action-derived detector-domain
signal with its frequency, damping, amplitude and polarization fixed.
Rule-9 review is deferred, `physics_pass=false` and `gate_effect=NONE`.
