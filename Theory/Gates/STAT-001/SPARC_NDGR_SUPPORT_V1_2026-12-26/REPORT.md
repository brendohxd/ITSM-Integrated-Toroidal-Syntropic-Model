# A12.1 · Cylindrical ND-GR real-speed prior support

26 December 2026

Conditioning the cylindrical ND-GR prior on real circular speeds shifts
the two sentinel log evidences upward, but leaves both discrepancies
open. For F583-1 the shift is +1.31, whereas reproducing the paper's
appendix value would require +9.87. Prior conditioning also leaves the
posterior chi-square unchanged, so it cannot explain the chi-square
discrepancy of the rejection arm.

| Object | Real-speed prior mass | Conditioning shift in log evidence | Rejection evidence after conditioning | Published appendix |
|---|---:|---:|---:|---:|
| CamB | 49.27% | +0.708 | −27.465 | −26.9 |
| F583-1 | 27.03% | +1.308 | −95.166 | −86.6 |

## Support across the catalogue

With the paper's nominal geometry and bounded amplitude prior, the
median real-speed prior mass is **54.07%** in the 143-galaxy published
cohort. It ranges from **0.639%** for UGC01281 to **84.72%** for UGC06973.
The corresponding median conditional-prior log-evidence correction is
+0.615, with an extreme of +5.054 for UGC01281. The other 32 curves are
included in the support ledger with their original exclusion reasons.
These are prior probabilities evaluated over the measured radial grids.
They supply no posterior model ranking or physical viability verdict.

At fixed disc and bulge ratios, axial length and mode ratio, each
observed radius contributes an affine constraint on the homogeneous
amplitude. Intersect those inequalities with the declared amplitude
range and integrate the log-uniform density over the intersection.
The full prior mass then follows by quadrature in log axial length and
scrambled Sobol integration over the remaining shape parameters.
On all 175 objects the largest registered refinement indicator was
0.000335 in absolute probability. This is a numerical convergence
diagnostic. Six independent all-coordinate integrations agree with
the conditioned calculation to within 0.001 absolute probability.

For prior mass M on the real-speed set, conditioning that same rejection
likelihood divides its evidence by M and leaves its normalized posterior
unchanged. Flooring unphysical squared speeds assigns finite likelihood
to draws outside the set and changes the posterior itself. The
[sentinel audit](sentinel_audit.json) also uses the existing floor and
rejection integrals to check a constant likelihood penalty on the
invalid draws. At CamB's appendix evidence, that penalty still implies
posterior chi-square per point of 1.231–1.249 over the printed
evidence rounding range. The published appendix reports 1.08.

The first execution exposed an array broadcast issue when evaluating all
three baryonic responses at once. The failed local executable and log
are preserved at SHA-256
`e43f22eec30205ad5b524888aaabf8a2326f60a2cb8b99fddab2833c47de9ceb`
and `964209c5781169f981e8c7fd2aa54b5e35a62752dfe73445e8a120fc7ccae316`.
The final calculation and sentinel audit replayed byte for byte.

The missing inputs are the authors' likelihood evaluations or posterior
draws with their support and normalization conventions. The ND-GR
production comparison remains held. The separate A10 sampling hold and
the requirement for an independently matched ITSM force law also remain
in force. Rule-9 deferred, `physics_pass=false`, `gate_effect=NONE`.

Replay from the repository with `python -B control_v1.py` and
`python -B sentinel_audit_v1.py` in the package directory or via full
script paths. Use one OpenBLAS thread and the pinned local catalogue.

[Published paper](https://arxiv.org/pdf/2612.15602v1) ·
[Full prior-support receipt](receipt.json) ·
[Sentinel evidence audit](sentinel_audit.json)
