# Equilibrium cluster redshift model and mass-bias control

Rebuild the published GRAGAS Jeans and projected-Gaussian components for the
massive Table 1 anisotropic mock, with R200 fixed to 2.57 Mpc at truth. Use its
mass, tracer radius, scale radius and gT anisotropy. Freeze a separate explicit
3D selection at 3R200,true and 50 km/s independent measurement error. Retain
the selected line-of-sight geometry across all fits. Generate velocities and
redshifts from 3D radius and conditional local Jeans moments, and draw matched
GRS-off data with the same noise. Use 100 seeded 1000-member catalogues and
100 seeded 5000-member catalogues.

Use the sign from photon redshift and project using the actual selected tracer
distribution. Audit the printed Eq. 2 sign and mass weighting as separate
controls. Test BCG and sample-mean reference shifts. Fit a common additive
velocity offset, R200 and Hernquist scale radius with fixed tracer and
anisotropy parameters, comparing GRS, no-GRS and matched no-GRS injection.
Compute the fixed-shape population bias using the expected Gaussian likelihood
with the true within-line-of-sight redshift scatter. Verify independently
computed Jeans and projection kernels, fit bounds, null recovery and replay.
No full GRAGAS MCMC or ITSM metric test is claimed.
