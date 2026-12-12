# Matched strong-lensing contrast controls

Reproduce Appendix E.2 of Lombardi v1 on three of its specified affine mock
configurations. Use independent fixed-seed Monte Carlo simulations. Draw the
true lens from the published uniform prior and use the same images and errors
for contrast, broad Gaussian source marginalization, unweighted Harville and,
for the Gaussian source population, exact source marginalization. Compare
posterior median shifts, central 68% coverage and paired differences. Use
81 and 161 midpoint bins per parameter. Require both contrast coverage
coordinates in [0.60, 0.76], absolute standardized means below 0.25, and
refinement changes below 0.04 in either contrast coverage or mean standardized
error. Check that the default biases p upward by at least 0.35 half-width in
each configuration, and that Harville agrees identically with contrast up
to a constant only in the equal-error fixture.

Verify the GLS log likelihood by explicit reference whitening and QR
contrasts. Independently check the Gaussian covariance marginalization by
completing the source square. For a separate same-redshift, two-image SIS mock
with a common mass sheet, verify image positions, scaled magnification,
time-delay invariance after the matched H0 rescaling, and the factor from
the broad flat source-density limit. The paper's 140 nonlinear cluster mocks,
mixed image-plane pipeline and held-out VENUS fit are separate milestones.
