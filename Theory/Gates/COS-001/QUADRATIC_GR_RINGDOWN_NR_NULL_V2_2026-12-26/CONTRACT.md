# A12.7 · Numerical-relativity GR-only ringdown null

Use the six existing pinned SXS:BBH:4434 inputs at Lev3 and Lev4. Treat
the complete numerical (4,4) strain as the GR-only injection and use the
opposite resolution for the stationary template's parent fit and remnant
parameters. Leave each window's complex linear (4,4,0) amplitude free.
Use the same exponential residual probe as the first control, orthogonal
to that linear mode on each window. Compare zero quadratic subtraction,
the independently fixed stationary child, and 90% of that child as an
amplitude sensitivity check.

Use one common complex white-noise series per trial for the four
overlapping windows beginning at 20, 30, 40 and 50 M and ending at 80 M.
Use spacing 0.25 M. Normalize injection strength by the complete (4,4)
norm on [20,80] and report SNR 20, 50 and 100 relative to unit variance per
real quadrature. Calibrate a 1% threshold on the maximum across starts
using 100,000 zero-residual noise draws with RNG seed 443426. Score 50,000
fresh common noise draws per arm and resolution at each SNR. Arm labels
are permuted and withheld from the scorer until all scores are computed.
Audit direct time-domain projection and the analytic per-window rates and
compare the family rate of the zero-residual control with 1%.

This is a one-binary numerical-relativity injection with white complex
noise in the extracted mode. It leaves the full calibrated TEOBPM model,
independent binary catalogue, detector projection and colored noise,
and an action-derived ITSM waveform open.

[Preceding benchmark](../QUADRATIC_GR_RINGDOWN_V1_2026-12-18/REPORT.md) ·
[Waveform source](https://arxiv.org/html/2612.25303v1)
