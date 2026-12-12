# A04.3 quadrupole discriminator contract
Use the prior P0-B and two-potential spherical templates, equal prescribed
a0=1 and GN, and the common spherical baryonic field g_N=1/r on the
dimensionless shell [1,4]. Add a small l=2 density perturbation with
r^2 times its dimensionless density amplitude equal to the squared
normalized parabolic bump vanishing at both walls. Compare lambda=1/2,2,8.
Solve with each component's two boundary perturbations set to zero, first
for the potentials and then for the radial fluxes. The latter is a separate
closure control, not an isolated exterior solution. Verify the radial
and tangential flux-response inverse identities, positive coefficients,
and comparison of an adaptive BVP solver with successively refined cell
flux differences. Require each component discrepancy to exceed ten
times the finest cross-solver discrepancy sum. No fit, global torus solve,
physical residue or adoption.
