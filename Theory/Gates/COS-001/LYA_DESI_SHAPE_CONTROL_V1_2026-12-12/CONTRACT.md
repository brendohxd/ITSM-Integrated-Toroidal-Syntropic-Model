# DESI DR1 Lyα transfer-shape control

Use the public DESI DR1 high-SNR QMLE covariance, with the forecast paper's
fixed redshift and velocity-wavenumber cuts. Verify release alignment and
covariance normalization before scoring any responses. Start from the
published linear transfer function and a GR CAMB background using the
printed fiducial densities, amplitude, tilt and Hubble constant.

Run the linear, tree-order part of the published projection and retain
its six fixed-parameter nuisance derivatives. Compute the change in the
1D flux vector from the published step fixture and from two additional
fixed step scales. Compare full covariance-weighted response to the
part represented by the two flux directions induced by a globally
uniform log matter-power amplitude and log slope. Show both unmarginalized
and six-direction nuisance-projected results. Derive the local
matter amplitude and slope in the paper's pivot window as a second
description of the same input. Include the uniform-rescaling null and a
comoving-to-velocity Jacobian check. This is a tree-order comparison of
information retention, without observational residuals or a bound.

Keep all covariance modes and require positive definiteness, stable tree
projection across two integration resolutions, agreement with independent
quadrature, and correct projection identities. Report any cutoff and
compression dependence without fitting or reselecting the fixtures.
The published one-loop derivatives, contaminant priors, Sherwood
validation and ITSM hydrodynamic transfer remain open.
