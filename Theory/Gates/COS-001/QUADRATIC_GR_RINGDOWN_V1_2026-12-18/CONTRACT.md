# A12.7 stationary quadratic GR ringdown control

Use SXS:BBH:4434, N2 strain at Lev3 and Lev4 from the
[CaltechDATA record](https://data.caltech.edu/records/fewwr-yv572).
Verify the six source SHA-256 digests in the executable before decoding.
Use the initial total-mass time and strain convention of the SXS product.
Use the remnant mass and aligned spin from each resolution's metadata.
Define time zero separately at each resolution's sampled (2,2) amplitude
peak. Interpolate the two complex harmonics onto a uniformly spaced grid.

The [waveform paper](https://arxiv.org/html/2612.25303v1), Eqs. (21)–(24),
fixes the stationary child to the complex square of the fundamental
(2,2,0) parent times the perturbative coupling. Use the spherical
coefficients from [Khera et al., Tables 2 and 3](https://arxiv.org/html/2410.14529v3)
with the channel sum in the waveform paper. Use Kerr fundamental
frequencies in remnant-mass units, converting Im(omega) < 0 to positive
damping. Apply the waveform paper's strain relation in the SXS r h/M
convention. As a normalization sensitivity check, apply the same
dimensionless ratio in r h/M_f and convert the child back to r h/M.

On each of the preselected start times 20, 30, 40 and 50 M after the
(2,2) peak, fit the complex parent amplitude from (2,2) through 80 M.
Hold the predicted nonlinear (4,4) contribution fixed. Fit only one
complex linear (4,4,0) amplitude in both arms. Report both relative
residual norms and the complex best-fit free-quadratic ratio as a
diagnostic. Repeat both resolutions at 0.25 M and 0.125 M spacing, and
check the one-column fits by projection versus least squares. Retain
discordant windows and compare the numerical-resolution floor.

Use the same stationary forms for a separate blinded synthetic
GR-only check. Screen for an extra complex damped mode with the child
damping and 1.05 times the child angular frequency. Orthogonalize it
to the linear (4,4,0) nuisance amplitude and use a fixed 1% two-degree
chi-square threshold per window. Use independent unit white Gaussian
noise in each quadrature, 20,000 draws per arm, with Lev4 amplitudes,
the same four start times and linear-mode SNRs 20, 50 and 100. Freeze
seed 44342026 before scoring. Randomize population order and labels,
score the full masked array before opening the population map, and
verify against the analytic noncentral chi-square probability. Use the
projected Gaussian sufficient statistic and check its variance against
direct time-sample draws. Include
an exactly removed-quadratic arm and a 10% child-amplitude uncertainty
arm. The blinded stage compares simulated populations. The matching
quadratic template has oracle knowledge of the synthetic parent and
coupling.

This check covers the stationary model and one controlled numerical
relativity case. Early-time sigmoid calibration, broader held-out SXS
simulation coverage, detector noise, trials across start times and a
derived ITSM waveform remain outside its scope. Do not label the
generic shifted-frequency probe as an ITSM waveform. Rule-9 deferred,
physics_pass false, gate_effect NONE.
