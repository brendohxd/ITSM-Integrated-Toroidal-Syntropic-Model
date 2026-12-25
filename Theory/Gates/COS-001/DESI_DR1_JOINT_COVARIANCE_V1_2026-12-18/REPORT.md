# A12.5 · DESI DR1 full-shape and BAO covariance control

Completed 26 December 2026 under the [18 December contract](CONTRACT.md).
The twelve [pinned public DESI DR1 v1.0 files](inputs.json) match the release
checksum list. Each full product combines 72 rotated spectrum coordinates
with one or two reconstructed BAO coordinates. The companion ShapeFit
products already combine the two observations in a four-coordinate summary.

| Tracer | Redshift | Leading correlation | Conditional / marginal BAO width | Block-diagonal / joint response width |
|---|---|---:|---:|---:|
| BGS | 0.1–0.4 | 0.581 | 0.814 | 0.795–1.545 |
| LRG | 0.4–0.6 | 0.651 | 0.759 | 0.778–1.693 |
| LRG | 0.6–0.8 | 0.641 | 0.767 | 0.781–1.670 |
| LRG | 0.8–1.1 | 0.664 | 0.748 | 0.775–1.724 |
| ELG | 1.1–1.6 | 0.691 | 0.723 | 0.769–1.798 |
| QSO | 0.8–2.1 | 0.764 | 0.645 | 0.753–2.059 |

The BAO width ratio is for the leading canonical direction of the whitened
cross block. The last column bounds the error ratio for any fixed
one-parameter linear response within that bin with no external priors.
It describes synthetic directions, so it supplies no numerical adjustment
to published cosmological parameter errors. The strongest example is QSO.
Dropping the cross block turns the nominal 68.27% interval into 54.85%
coverage for the in-phase direction and 96.05% for the opposite direction.
Both results agree with the fixed-seed Monte Carlo.

Write the spectrum and BAO marginal covariances as A and D and their cross
block as B. The conditional BAO covariance is D − BᵀA⁻¹B. The Gaussian
factorization into the spectrum marginal and BAO conditional reproduces both
the full quadratic form and log determinant in each bin. Whitened singular
values set the extrema of the width ratio. An independent generalized
eigenvalue calculation reproduces the extrema and yields unit ratios after
zeroing the cross block in both matrices. The compressed checks include the
label ordering, identity windows and unit-coordinate quadratic forms. Both
executables replayed byte for byte in the same environment.

The first attempt rejected a released covariance on an elementwise relative
symmetry check. Off-diagonal cancellation made that criterion sensitive to
tiny differences around zero relative to the marginal scales. The second
attempt verifies symmetry in correlation units before averaging the two
triangles. The largest raw-product normalized asymmetry was 2.48 × 10⁻¹⁵.
The failed executable and output are preserved in the ignored local run
directory and optimizer log, with SHA-256 values
`e590a537b8536b79e8c22f6734609fe5c3caddd93e90b9ab25cedb91c1257342`
and `b80b3c795ce7ac402f0703d1a7c41af0b91f03b54767c55b340d89675ae117e9`,
respectively.

**Use in ITSM.** For these paired DR1 observations, retain the released
joint covariance. A DR1–DR2 combination needs its own overlap treatment,
and the Gambardella Minerva/ELM mock validation still needs matching inputs.
An ITSM joint fit additionally requires the action-derived spectrum and
distance predictions. No cosmological fit was run. `physics_pass=false`,
`gate_effect=NONE`, Rule-9 deferred.

[Primary DESI release](https://data.desi.lbl.gov/doc/releases/dr1/vac/full-shape-bao-clustering/) ·
[Gambardella et al.](https://arxiv.org/html/2612.27132v1) ·
[Calculation](receipt.json) · [Independent check](audit_receipt.json)
