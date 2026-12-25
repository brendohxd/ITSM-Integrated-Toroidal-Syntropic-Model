# A12.7 · Published quadratic activation across SXS waveforms

Test whether the published sigmoid and phase activation alone reduce the
residual-probe false alarms seen in the stationary benchmark. Use the
paper's equations 11–13, 29, the equal-spin and nonspinning fits in
Tables 2–3, and the existing perturbative total-mass strain coupling.
Compare linear-only, stationary quadratic, and activated quadratic arms
using the same free linear amplitude, frozen detector-independent
statistic and matched noise draws. Evaluate both resolution directions.

Use 4434 as the original reference, 2102 as the aligned equal-spin case,
2497 as the nonspinning q=2 case and 3984 as the nonspinning q=1.5
stress case. These are different binaries drawn from the paper's examples.
They are not an independent replication of the paper's calibration split.

Calibrate each family at 1% using 100,000 zero-residual simulations across
the four original overlapping windows. Score 50,000 fresh common-noise
samples at SNR 20, 50 and 100 per resolution direction. Preserve the
published phase transition and estimate the 44 peak from the template-side
resolution independently of the injection. Use a common parent amplitude
from [40,80] M after the 22 peak for all windows. Repeat with the original
window-local parent amplitude as a sensitivity control. Freeze all
coefficients before inspecting the projected residual results.

This experiment isolates the published activation on the stationary
linear baseline of the existing test. The calibrated dynamical TEOBPM
linear mode and its peak constraints, detector projection and colored
noise, a catalogue-wide calibration split, and an ITSM waveform remain
outside this comparison.

[Waveform model and coefficients](https://arxiv.org/html/2612.25303v1) ·
[Previous injection contract](../QUADRATIC_GR_RINGDOWN_NR_NULL_V2_2026-12-26/CONTRACT.md)
