# Equilibrium cluster gravitational-redshift control

**12 December 2026 · Methods only · Rule-9 deferred**

Omitting gravitational redshift increased the fitted mass by about
**0.015%** on average in this equilibrium fixture. The shift was nearly
the same with 1,000 or 5,000 tracers. The nuisance treatment here fixes
the tracer density and anisotropy, fits the Hernquist scale and virial
radius, and profiles a common velocity offset. This result is much smaller
than the roughly 5% example in [Maraboli et al.](https://arxiv.org/html/2612.15641v1)
and demonstrates that the 5% figure cannot be transferred to this fit.
The paper's exact nuisance priors, selections and posterior inference
remain to be reproduced.

| Tracers per mock | Matched omission shift in mass | Mean gain in log likelihood from GRS |
| ---: | ---: | ---: |
| 1,000 | +0.0149 ± 0.0032% | −0.003 ± 0.023 |
| 5,000 | +0.0153 ± 0.0013% | +0.300 ± 0.072 |

The uncertainties are Monte Carlo standard errors across 100 paired mocks
in each row. The likelihood column is a change in maximized log likelihood
on the same mock. It is not a detection or model evidence. The paired
comparison isolates addition of the mean redshift term to the fit.
The separate injection-versus-no-injection comparison shifts the mass by
+0.028% and +0.054%, respectively, with no redshift term in either fit.
That comparison also includes the physical multiplication of the Doppler
factor by the gravitational-redshift factor in the generator.

## Observable and projection

For a fixed potential zero, Eq. 1 gives a positive redshift proportional
to minus the emission potential. Relative to a stationary central BCG,
the same galaxy has a negative gravitational velocity shift because the
central potential is deeper. A member-mean reference centers the shift
over the selected tracers instead. In the exact quotient, changing the
reference also changes the common denominator.

Conditioning on projected radius, the mean for a member-selected sample
weights the radial clock shift by the selected tracer number density.
The printed Eq. 2 uses total mass density and the opposite potential
difference relative to the redshift observable in Eqs. 1 and 11.
The audit keeps those choices separate and does not infer how the
authors' software implemented them. In this fixture the mass-weighted
kernel with the observable sign differs from tracer weighting by at most
0.682 km/s over the evaluated sample quantiles. Reversing the sign
degrades the expected Gaussian log likelihood even with a free common
offset.

In the fixed-shape population control, the expected omission mass shift is
+0.0124% relative to truth. It includes the conditional scatter of the
gravitational shift along the line of sight and uses additive leading-order
redshifts. For fixed nuisance shapes the contribution of a neglected mean
to the centered second moment is quadratic in that mean. A larger shift
when fitting additional nuisance parameters must be evaluated with the
actual joint likelihood and priors.

## Verification and limits

Independent numerical controls agree within 2.10e-8 relative for the
Jeans moment and 5.42e-9 for the checked projections. No fit hit its
optimization bounds. The initial gradient-based optimization failure is
[recorded](FAILED_GRADIENT_FIT.md). Replay with NumPy 2.3.5, SciPy 1.16.3,
one OpenBLAS thread and `python -B audit.py --output <fresh-directory>`.
The [receipt](results/receipt.json) reproduced byte for byte.
The [versioned paper PDF](https://arxiv.org/pdf/2612.15641v1) has SHA-256
`a4fa984855582f1810ab098f03db8b97d292ec29fe603d5859ac05446d4a7ff7`.

This fixture is spherical and Jeans-equilibrium at the level of second
moments, with local Gaussian generation as in the paper. It uses an
explicit fixed radial cut and leaves out observational interlopers and
additional relativistic selection effects. The next full comparison needs
the mock generator and prior conventions, a free tracer and anisotropy
fit, and a common metric for the clock, lensing and dynamics predictions.
There is no ITSM fit here. `physics_pass=false`, `gate_effect=NONE`.
