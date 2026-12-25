# A12.5 DESI DR1 full-shape–BAO joint covariance control

Use the six combined-footprint tracer and redshift bins from the
public DESI DR1 v1.0 release. For each bin, read the versioned
rotated power-spectrum plus reconstructed BAO joint likelihood
and the associated joint ShapeFit compression. Check the official
file SHA-256 list and frozen individual hashes. Validate the
observable, window and covariance label ordering and dimension.
Use raw released values and keep published units and systematics.

For the uncompressed product, read the spectrum and BAO row
boundaries from HDF5 labels. Split covariance into FS, BAO and cross
blocks. Compare the joint Gaussian with the exact decomposition
into marginal FS times conditional BAO, including normalization,
by independent Cholesky calculations. Compare the conditional
BAO covariance and the variance along its strongest coupled
direction with the released marginal BAO covariance. Zero only
the cross blocks as the independence diagnostic.

Measure the singular values of the whitened cross block. In the
leading canonical pair, test in-phase and out-of-phase standardized
mean responses and verify the assumed 68.27% interval coverage
against the exact correlated Gaussian and 2^18 fixed-seed draws.
Report bounds on the ratio of block-diagonal to full one-parameter
error for a fixed linear mean-response direction, with no external
priors. No fitted cosmological parameter error is inferred from this
bound or from these synthetic response directions.

For the compressed product, verify label order, covariance and
identity window and replay the Gaussian at its fiducial template
coordinate. Group dilations and growth/shape parameters only as a
coordinate grouping diagnostic: the released four-component
compression already combines FS with BAO and cannot be split into
separate FS-only and BAO-only observations.

The public DR1 files calibrate the same-release covariance check.
They do not substitute for the Gambardella Minerva/ELM mocks, a
DR1–DR2 joint covariance, or a physical ITSM galaxy and transfer
prediction. Preserve the scope of the programme and scientific holds.

[DESI release documentation](https://data.desi.lbl.gov/doc/releases/dr1/vac/full-shape-bao-clustering/) ·
[Gambardella et al.](https://arxiv.org/html/2612.27132v1)
