# A12.7 · Does the published quadratic activation control early false alarms?

26 December 2026

The published sigmoid and phase activation reduces GR-only false alarms
for all four tested binaries at SNR 20 and 50 after matching the two
resolutions' parent phase. Even after that improvement, the activated
false-alarm rates at SNR 50 span **44.60–100%** against a nominal **1%**.
Activation alone leaves the search miscalibrated.

## Unaligned primary comparison

| SXS binary | SNR 20, stationary child | SNR 20, activated child | SNR 50, stationary child | SNR 50, activated child |
|---|---:|---:|---:|---:|
| 4434 | 5.88–7.81% | 5.95–7.01% | 79.61–86.99% | 80.15–84.51% |
| 2102 | 85.14–87.69% | 34.26–38.10% | 100% | 99.998–100% |
| 2497 | 1.14–53.63% | 1.13–32.54% | 2.43–100% | 2.39–99.994% |
| 3984 | 1.58–33.70% | 2.00–16.49% | 9.75–99.99% | 19.45–98.95% |

The table uses the shared [40,80] M parent fit, with each range spanning
the two template/injection assignments. The bounds are descriptive
ranges, with no catalogue or observational uncertainty interpretation.
The eight zero-residual validation rates span 0.924–1.038% at nominal
1%. At SNR 50 on 2497 the window-local parent prescription changes the
forward-direction activated rate from 2.39% to 14.91%. It also makes
the 4434 activated fits worse than their corresponding stationary fits
in both directions at SNR 50. Those changes preclude choosing an
activation rule from a single successful waveform or fit prescription.

## Parent-phase sensitivity test

The resolution-direction discrepancy motivated a separate sensitivity
test. Determine a single unit phase from the overlap of the two (2,2)
waveforms over [40,80] M, rotate the template (2,2) by that phase, and
rotate its (4,4) by the square of that phase. The (4,4) residual probe
and its free linear amplitude stay as before. This uses only the
parent mode of the injection to register the phases. It is a numerical
frame check with known injections.

| SXS binary | SNR 50, stationary child | SNR 50, activated child |
|---|---:|---:|
| 4434 | 83.07–84.01% | 81.85–82.67% |
| 2102 | 100% | 99.99–100% |
| 2497 | 89.67–90.41% | 44.60–46.77% |
| 3984 | 83.39–84.49% | 45.25–49.56% |

For 2497 and 3984 the raw phase mismatch was about 0.15 rad in (2,2),
or 0.30 rad in its quadratic child. Phase matching substantially reduces
the resolution-direction spread and changes the interpretation of the
unaligned table. An aligned control is therefore necessary before
attributing resolution differences to a GR waveform component. The
follow-up is replayed in the [phase receipt](phase_audit_receipt.json)
using `python -B phase_alignment_audit_v3.py NEW_SXS_DIR ORIGINAL_4434_DIR`.

## Conventions, scope and replay

The study uses Eq. 11's amplitude and phase activation with the Tables
2–3 coefficients. The 44 peak is measured on the template resolution;
the activation clock uses remnant mass while the existing sampled QNM
frequencies and strain convention retain total mass. The exponential and
logistic implementations agree, the activation limits close, and the
Monte Carlo marginal rates match the noncentral chi-square calculation.
The primary results replayed byte for byte. An initial calculation used
the total-mass clock for activation. It was superseded before delivery
after checking the paper's definition of its dimensionless time. The
initial local code and output have SHA-256
`ad9cf9b6c561f38c1d941fa9da3020600407cff6cbcd31dbda62a44b59323858`
and `20085203323baf6b4865459091c30cfcd175a37a7a7033b2176fe318a149b756`.

The linear template in this exercise remains a free-amplitude stationary
QNM. The published model evolves the linear amplitude and phase and
enforces the combined peak constraints. Reproducing that model, testing
it against independent binaries and projecting into a colored detector
likelihood are still required to quantify realistic false alarms. The
exercise supplies no ITSM waveform or departure from GR.
`physics_pass=false`, `gate_effect=NONE`, Rule-9 deferred.

Replay with `python -B control_v3.py NEW_SXS_DIR ORIGINAL_4434_DIR`
in the [previous environment](../QUADRATIC_GR_RINGDOWN_NR_NULL_V2_2026-12-26/REPORT.md).
The [frozen data manifest](inputs.json) identifies the 18 new files.
The original six 4434 file pins are inherited from the original
stationary benchmark. The primary output is recorded in the
[receipt](receipt.json).

[Published model](https://arxiv.org/html/2612.25303v1) ·
[SXS 2102](https://data.caltech.edu/records/d0qga-n6z47) ·
[SXS 2497](https://data.caltech.edu/records/5j5g7-vj259) ·
[SXS 3984](https://data.caltech.edu/records/m1202-mbk15)
