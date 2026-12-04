# A10 SPARC ridge-aware sentinel sampling contract

4 December 2026. Compare sampling efficiency on the unchanged conditional
algebraic comparator for UGC00128 and UGC02953 only. Use
`sparc_real_mcmc_v3.py`, its original nuisance catalogue, rotation curves,
and unchanged `logpost` including the priors, support and fixed force law.
Verify the original archives and prove target equality at the retained
best sample from each of the four ensembles for each galaxy. The
[18-chain diagnostic](SPARC_18_CHAIN_DIAGNOSTIC_V1_REPORT_2026-11-09.md)
defines the two sentinels and supplies the prior result.

## Fixed comparison

- Use four independently seeded 64-walker ensembles per galaxy and arm,
  with at most 16 worker processes and one numerical-library thread per
  process. Pair arms by the original independent starting ensemble
  reconstructed from its documented seed using the original
  initializer. Both arms receive the same number of target calls
  (64 initial positions and 12,000 steps of 64 proposals per ensemble).
  Discard the first 2,000 steps. Stop on a nonfinite initial target,
  failed input pin or unsupported method rather than changing the
  initialization after seeing the outcome.
- Baseline is the original StretchMove. Candidate is a fixed 80:20
  mixture of StretchMove and joint Gaussian random walk. Estimate one
  covariance per sentinel from the equal-window, thinned, all-walker
  sample of the two original archives using the existing diagnostic
  loader. Estimate in prior-scaled coordinates, add \(10^{-6}I\) there,
  multiply by \(2.38^2/d\), then return to the original coordinates.
  Freeze this proposal before starting either arm. Do not use fresh
  draws to tune it. A fixed invertible linear rescaling alone is not an
  alternative to the affine-invariant stretch move.
- Retain raw draws, log density, acceptance and seeds. Reproduce the
  registered walker-zero Rhat, ESS and length rules on both arms.
  Also report exploration along the largest and smallest archived
  covariance axes in the prior-scaled coordinates. Report sentinel
  thresholds per case and improvement or degradation separately.
  A partial improvement does not clear a failed diagnostic. No
  wholesale extension of the other 16 follows from these two cases.

The archived starting states and covariance are inputs to the comparison,
not samples included in the new diagnostics. Residual, prior sensitivity,
model adequacy, model preference and action-derived predictions remain
separate questions. This is a methods comparison.
