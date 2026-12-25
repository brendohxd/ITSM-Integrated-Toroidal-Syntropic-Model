# A12.7 · Coupled GR ringdown with numerical peak inputs

26 December 2026

The coupled waveform substantially lowers false alarms in the four-start
test on three additional SXS binaries. It brings the nonspinning q=20
case to approximately the nominal 1% at SNR 50. The equal-mass aligned
case remains at 6.64–8.41%. For the nonspinning q=3 case, the false-alarm
rate falls to 1.60–1.79% despite a 29–30% raw waveform residual.
The projection audit identifies where that residual goes.

| SXS case | Activated stationary rate, SNR 50 | Coupled rate, SNR 50 | Coupled raw relative residual | Coupled residual after removing the stationary linear direction |
|---|---:|---:|---:|---:|
| 2498, q=3 | 24.50–28.76% | 1.60–1.79% | 29.02–30.28% | 2.04–2.21% |
| 2500, equal-mass aligned | 93.35–94.12% | 6.64–8.41% | 9.01–9.10% | 3.47–3.72% |
| 2516, q=20 | 9.20–10.16% | 1.01–1.06% | 0.54–0.61% | 0.35–0.44% |

Ranges span the two resolution assignments per binary. The corresponding
zero-residual rates range from 0.918% to 1.052%. At SNR 100, the coupled
rates reach 5.29–5.96% for 2498 and 53.82–64.00% for 2500. The high
mass-ratio case remains near 1.1%. Its dynamic linear-only model also
gives a rate near the nominal threshold. This statistic therefore does
not identify a quadratic detection in that case.

## Why the waveform and the statistic disagree

The four probes reject the stationary linear-mode direction by design.
An independent orthogonal decomposition separates that direction from
the four-probe span and the residual outside both spaces. For 2498 the
probe span sees only **0.34–0.40% of the squared residual norm**. Most
of the mismatch lies in the rejected complex amplitude of the linear
mode. The low trigger rate is informative about the specific extra-mode
test after that nuisance direction is removed. It gives no clearance
for absolute waveform amplitude, global mismatch or detection power
for a distinct ITSM signal.

## Reconstruction and scope

The reconstruction uses the published peak-amplitude constraint, linear
amplitude and phase evolution, quadratic activation and late-time
amplitude on the equal-spin and nonspinning axes. We use peak time,
amplitude and frequency measured on the template resolution, fix the
linear merger phase to its peak-phase convention, and fit the (2,2)
parent on [40,80] M there. The opposite resolution contributes only
parent phase registration before the frozen (4,4) residual test. All six
cases satisfy the combined peak modulus, the linear peak frequency and
the linear late-time amplitude checks. Both scripts replayed byte for
byte. The report uses raw complex norm ratios and a white-noise test
on an extracted harmonic, so it provides no comparison to the paper's
colored detector mismatch values.

These three binaries were outside the preceding ITSM test set and appear
in the publication's illustrations. Their membership in the authors'
calibration and validation split is unverified. This is a conditional
reconstruction with numerical peak and parent inputs. A replication of
the fully fitted waveform needs the published analysis's peak and parent
fits and an identified independent split. The physical ITSM waveform
and detector-domain residual calculation remain open. Rule-9 deferred,
`physics_pass=false`, `gate_effect=NONE`.

Replay `python -B control_v4.py INPUT_DIR` and
`python -B projection_audit_v4.py INPUT_DIR` using the
[prior environment](../QUADRATIC_GR_RINGDOWN_NR_NULL_V2_2026-12-26/REPORT.md)
and the [pinned SXS data](inputs.json).

[Published waveform equations](https://arxiv.org/html/2612.25303v1) ·
[Main receipt](receipt.json) · [Projection audit](audit_receipt.json)
