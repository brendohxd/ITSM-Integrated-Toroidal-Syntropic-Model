# A12.7 · Four-start ringdown false-alarm test on a GR-only waveform

26 December 2026

The stationary quadratic child greatly reduces false alarms on
SXS:BBH:4434, but it does not restore the nominal false-alarm rate across
all four start times. The earliest start at 20 M drives the discrepancy.
This extends the [stationary-mode control](../QUADRATIC_GR_RINGDOWN_V1_2026-12-18/REPORT.md)
by injecting the complete numerical-relativity (4,4) strain, including
everything left behind by the stationary approximation. Each direction
uses one resolution for the injection and the other to fix the parent
amplitude and remnant frequencies.

| (4,4) SNR on [20,80] M | Linear only | Fixed stationary child | 90% of stationary child |
|---:|---:|---:|---:|
| 20 | 67.27–67.74% | 4.17–4.81% | 5.59–6.23% |
| 50 | 100% | 57.36–66.13% | 73.15–78.93% |
| 100 | 100% | 99.98–100% | 100% |

Ranges span the two template/injection directions from the same binary.
They are not confidence intervals or independent-binary population
estimates. The threshold was frozen by the zero-residual calibration
before scoring. The same white-noise series was shared across starts;
its effect on the four projections was sampled jointly with their
measured complex covariance. The zero-residual validation rates were
0.988% and 1.032%, with a nominal 1% chance of crossing the threshold in
at least one window. An independent run using the real quadrature
covariance gave 1.084% and 0.950%. Each per-window injection rate also
agreed with the corresponding analytic noncentral chi-square check.

With the fixed child and SNR 50, the 20 M window alone crossed the same
family threshold in 57.04–65.86% of trials. Each later window crossed
in 0.24–0.31% of trials. These later rates use the original threshold and
are a window-by-window diagnostic, independent of any decision to build
and recalibrate a late-only search. The residual probe is generic and
carries no derived ITSM waveform.

**Implication for ITSM.** A residual at early ringdown can arise in a
GR-only injection even after incorporating the stationary quadratic
contribution. The next comparator needs the calibrated transition
waveform and independent binaries before a detector-domain significance
claim is justified. A physical ITSM injection still needs a derived
frequency, damping, polarization and amplitude map.

**Replay.** Use the [six original SXS inputs](https://data.caltech.edu/records/fewwr-yv572)
with the local filenames and SHA-256 values recorded in the
[calculation receipt](receipt.json). Run `python -B control_v2.py INPUT_DIR`
and then `python -B noise_audit_v2.py` with the preceding control's SXS
and QNM environment and one OpenBLAS thread. Both outputs replayed byte
for byte with Python 3.13.9, NumPy 2.5.5, SciPy 1.18.1, SXS 2026.0.8
and qnm 0.4.4. The SXS environment emitted a pandas optional Bottleneck
version warning, with both runs completing successfully.

The baseline is one nonprecessing binary at two resolutions, an
extracted complex mode, and white noise. The full transition model,
noise-weighted detector waveform, catalogue-level false alarms and
ITSM signal recovery remain open. Rule-9 is deferred.
`physics_pass=false`, `gate_effect=NONE`.

[Calibrated waveform reference](https://arxiv.org/html/2612.25303v1) ·
[Independent noise check](audit_receipt.json)
