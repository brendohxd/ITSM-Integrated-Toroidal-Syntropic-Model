# A12.6 GRAGAS free-nuisance matched-mock control

Test whether the reported tight-prior mass shift survives paired
injection and fit comparisons with free tracer and anisotropy
parameters. Use the registered massive equilibrium fixture and a fixed
3D selection at 3 R200,true. Use 24 paired catalogues at each of 1,000
and 5,000 members. Freeze seed 20261218. Use z=0.348 and the published
1-arcmin square 15/100 km/s measurement errors. Adopt flat GR with
H0=70 km/s/Mpc and Omega_m=0.3 only to turn the square into a physical
aperture. Center exact product redshifts at each arm's sample mean
before adding identical measurement errors. Independently record the
population fit using moments of the same finite selection.

Use normalized conditional Gaussian velocities, the physical photon
redshift sign and the tracer-weighted projection. Fit R200, Hernquist
scale, NFW tracer scale and both gT anisotropy coefficients. Use the
published broad and tight Table 2 bounds. Profile r0 on [0,5] Mpc in
the GRS model through its equivalent allowed additive-offset
interval. The zero-GRS companion has zero offset, as in Eq. 22
with the shift removed. Fit broad and tight null models on each
matched injection with and without GRS. Compare the GRS-inclusive
maximum to the independently refit broad null and separately to
the null evaluated at truth. Also compare inclusive and tight
null masses and the paired tight-null injection response, to keep
changes in nuisance support distinguishable from a GRS effect.

Validate the new Jeans/projection solver at the old fixed-shape
fixture, against independently evaluated depth/spherical integrals
in an interior nuisance case, and by radial and projection grid
refinement. Require less than 2e-4 maximum relative error for both
projected mean and second moment in the registered spot checks.
Refit the first mock per size on the refined grid. Retain optimization
warnings and boundary contacts. Compare the best fit to truth when
truth lies inside the relevant allowed parameter box.

This is a finite-selection independent optimizer diagnostic. The
paper's original mock realization, selection details and stacked
posterior inference remain open. A common action-derived ITSM metric
for shear, dynamics and clocks is still required. Keep physics_pass
false, gate_effect NONE and Rule-9 review deferred.

[Maraboli et al., v1](https://arxiv.org/html/2612.15641v1), Eqs. 15–22,
Tables 1–2 and Sections 5.2–6.2.
