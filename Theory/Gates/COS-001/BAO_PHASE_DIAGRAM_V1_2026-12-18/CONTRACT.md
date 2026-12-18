# A12.5 independent BAO phase-diagram control

Use the six anisotropic DESI DR2 BAO bins, excluding the isotropic
z=0.295 datum from the phase fit. Replace the original Ly-alpha
distance pair at z=2.33 with Adame et al. Eq. 26, preserving DM,DH
ordering and the published +0.225 correlation. Keep the original
Ly-alpha block, drop each single bin in turn, and discard off-diagonal
covariance as explicit diagnostics.

Fit Lin's four-coefficient curve with a flat measure in coefficients
and in latent transverse angle. Integrate the four linear coefficients
conditionally as Gaussians, then integrate the transverse nuisances
using independent scrambled Sobol sequences. Truncate the Gaussian
proposal at six marginal standard deviations. Compare the
delta-method Gaussian phase likelihood of Lin Eq. 4 with a control
using exact inversion of the native transverse Gaussian and a
conditional radial delta method, with the same latent-angle measure.
Verify the posterior conditional solve against a separate whitened
least-squares solve. Require the posterior median and both interval
limits of c1 to agree within 0.005 over the final two resolutions and
four independent scrambles. Compare median c1 and its equal-tail
interval to Lin's reported 1.173 +0.079/-0.077 at the same tolerance.
Record any gap as a result.

Generate background LambdaCDM and a fixed CPL comparator using Lin
Appendix A/B, with theta*=0.010410 and z*=1090. Use h=0.7 for the
radiation and neutrino interpolation only. Fit the background curve
uniformly in transverse angle on [0.025,0.1], vary the matter fraction
over [0.25,0.2957,0.35], and check resolution and the low-z limit.
Compare the native distance-ratio score on the six matched bins
with the same covariance, profiling only matter fraction on
[0.25,0.35] for flat LambdaCDM and the fixed CPL shape w0=-0.81,
wa=-0.71 inherited from the neutrino control. The phase fit has
free latent positions. Its slope is a different test from a score
using the observed effective redshifts.

The shifted Ly-alpha block is assumed independent of the five lower
redshift bins, as in Lin Eq. 4. Use no supernova likelihood or full
CMB spectrum. Scope the theory comparator to its early acoustic
anchor. ITSM needs a physically admitted expansion history and
both sound horizons. Physics pass false, gate effect none, Rule-9
deferred.

[Lin v1](https://arxiv.org/html/2612.26687v1) ·
[Adame et al., Eq. 26](https://arxiv.org/pdf/2607.27410)
