# A11 · GRAVITAX–CAMB massive-neutrino matter control

Extend the flat GR reference with degenerate massive neutrino sums
of 0.06 and 0.15 eV, comparing with the same solver's massless
reference. Keep H0, baryon density, primordial spectrum, optical
depth, helium and effective relativistic species fixed. Reduce the
CDM physical density by the nominal mass density mnu/93.14 eV.
Report solver background conventions and actual matter density rather
than declaring exact equality from this input conversion.

Use physical Mpc units for k and Mpc³ for linear power. Compare separate
baryon-plus-CDM and total-matter power, normalized at equal field
definitions. Retain z = 0, 1, 2 and the original matter grid, adding
k = 0.005, 0.3 and 0.5 per Mpc. Check absolute power within 2%, background
H(z) within 0.2%, and the difference of the log massive-to-massless
power ratios within 0.005. Check the baryon-plus-CDM to total-matter
power log ratio between solvers within 0.001. Publish failures as
discrepancies without changing the criteria. Include an independent
CAMB resolution check and report sigma8 and acoustic ruler differences.

Reuse the isolated native-Windows CPU matter-only environment. The
existing fail-fast POSIX lock adapter must never be invoked for this
workload. No CMB, likelihood or physical ITSM claim follows from this
control. A same-action closure must separately provide the matter and
Weyl responses and the evolution of independent reservoir variables.

[Previous flat-GR comparison](../GRAVITAX_GR_NULL_V1_2026-12-12/REPORT.md) ·
[Published solver](https://arxiv.org/html/2612.06208v1)
