# CMB acoustic compression and lensing control

Use Lodha et al. v1 equations 18–19 to evaluate the normalized three-variable acoustic Gaussian. Hold physical baryon and CDM densities at its center, use one 0.06 eV neutrino with effective count 3.044, and fix primordial amplitude, tilt and optical depth. Use installed CAMB with its default recombination and no nonlinear corrections.

Compute flat GR LambdaCDM and two constant-w controls, w = −0.8 and −1.2, with H0 solved from CAMB's exact 100 theta-star. Retain the separate sound horizon and distance and check their ratio. Measure low-ell TT as a diagnostic only. Keep the lens potential PP held out from the acoustic coordinate match.

For both alternatives report PP RMS fractional changes at L = 40 through 400, plus TT/EE RMS changes at ell = 100 through 1500 for the unlensed, native lensed and common-kernel remapping cases. Apply the reference PP spectrum to the alternatives' unlensed spectra through CAMB's external lensing remapping interface. Check the reference remapping against CAMB's native result. The uniform-multipole RMS is a numerical comparison with no observational weights.

Require distance-based 100 theta-star reconstruction within 0.00002 and agreement with the input angle to 0.00002. Require at least 2% PP change in both alternatives alongside fixed-kernel TT/EE differences below 0.5%. Verify native self-remapping to relative RMS 1e-6. Repeat with higher lmax and accuracy and require the PP RMS change itself to agree to 0.01 absolute or better, and each fixed-kernel TT/EE RMS change to agree to 0.002 absolute or better. Publish failed checks unchanged. Check full Gaussian whitening against an independent matrix solve and the equivalent angle-in-radians representation, including the density Jacobian.

This tests a numerical consequence of separating acoustics from late lensing under fixed standard early physics. It leaves the CMB survey likelihood, lensing spline and late ISW inference open and does not define an ITSM prediction.
