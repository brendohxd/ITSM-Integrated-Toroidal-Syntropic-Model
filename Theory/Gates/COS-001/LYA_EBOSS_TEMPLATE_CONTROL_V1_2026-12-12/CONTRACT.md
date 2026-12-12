# eBOSS flux response and covariance-mask control

Pin the public Garcia Escudero et al. source revision. Use all twelve
digitized Union3 response knots, the released eBOSS DR14 flux vector,
statistical errors, systematic components and correlation blocks.
Reproduce the authors' observed-data-vector Fisher control using their
100-point common k grid and redshift interpolation, requiring agreement
to 0.00001 in S/N for the total and every published redshift slice.
This control uses measured flux as a fiducial and is distinct from
their emulator-MAP forecast and marginalized amplitude limit.

For the paper's 2.6–4.0 primary range, compare the checked overlap
boundary k = 0.003 s/km under the unmodified covariance, the published
congruence boost at 1000, exact bin deletion, and the analytic
infinite-boost limit. Verify finite-boost precision both directly and
by a Schur decomposition. Keep the sign and size of the difference
from deletion even if small. Check a diagonal covariance counterexample
where the two infinite limits coincide. Compute results separately on
the selected redshift cohort and preserve vector support accounting.

Record the covariance-weighted template match and orthogonal residual
for a fixed within-support logarithmic tilt of the Union3 signal.
Construct a normalized orthogonal combination to demonstrate how an
equal-norm response can evade the scalar template overlap. Neither
diagnostic is an ITSM response or hydrodynamic model.

No cosmological fit, change to the published likelihood, or application
of the Union3 amplitude limit to another response. The full PRIYA
emulator and DESI DR1 shape forecast remain separate programme items.
