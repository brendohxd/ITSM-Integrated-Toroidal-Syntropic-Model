# Supernova selection and calibration sensitivity

Use the public Pantheon+ and DES-Dovekie unbinned light-curve inputs and
total covariances to reconstruct the separate Holme–Appleby cohorts. Cut
on heliocentric redshift at 0.025. Resolve repeated Pantheon+ IDs and
the four sub-two-arcsecond aliases with coincident dates and redshifts by
retaining the smaller light-curve magnitude error. Join DES metadata to
the Hubble diagram by candidate and survey in the Hubble-diagram order.
Reconstruct covariance from the packed precision before selecting the
rows. Use the stated 1000 square-mag diagonal statistical variance
filter. Retain the cohort manifests and exact source digests.

Use the published Tripp model with common fit coefficients within each
catalogue, a host mass step at 10, and independent flat LambdaCDM fits.
Integrate distances at corrected redshift with the heliocentric
redshift prefactor. Evaluate the fiducial, full bias-off, smooth-off and
scatter-off diagnostics. Fit the drift amplitude and low-redshift offset
separately and jointly with the same covariance. Use unweighted
least-squares cubic splines with equal-count knots including endpoints,
separate low and higher redshift samples, and assign DES C3/X3 overlaps
to deep. Explicitly account for the constant linear nuisance determinant
within each fit. Compare the fully nonlinear one-dimensional matter
posterior obtained by quadrature with the projected Fisher response.
The latter is a local diagnostic only.

Require cohort counts 1259/1746, positive definite selected covariances,
two-resolution posterior mean and standard-deviation differences below
0.0001, correct displacement sign for the total removal, and agreement
of each total shift with the published result within 0.45 fiducial
standard deviations. Track whether the independently specified smooth
template reproduces the DES drift-only width ratio and anchor offset
within 0.20 and 0.012 mag of the paper, respectively. Retain deviations.
Verify broad-prior treatment via conditional Gaussian tail bounds.
No cosmological likelihood multiplication between the overlapping
catalogues. No ITSM fit or interpretation of the uncorrected diagnostic
as a usable physical dataset.
