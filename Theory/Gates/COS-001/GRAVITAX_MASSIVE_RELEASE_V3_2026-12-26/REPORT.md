# A11 · Massive-neutrino response across GRAVITAX and CAMB releases

26 December 2026

GRAVITAX 1.1.0 and CAMB 2.0.5 agree more closely on absolute massless
matter power than the preceding pair. Upgrading both solvers leaves
the massive-to-massless power-response discrepancy largely intact.
All four version pairings miss the registered response and field-ratio
tolerances at both nonzero neutrino masses.

| GRAVITAX | CAMB | 0 eV maximum absolute power difference | 0.06 eV maximum log-response difference | 0.15 eV maximum log-response difference |
|---|---|---:|---:|---:|
| 1.0.0 | 1.6.6 | 0.2031% | 0.006072 | 0.013329 |
| 1.0.0 | 2.0.5 | 0.2040% | 0.006063 | 0.013325 |
| 1.1.0 | 1.6.6 | 0.0644% | 0.006286 | 0.013562 |
| 1.1.0 | 2.0.5 | 0.0846% | 0.006277 | 0.013558 |

The inherited response tolerance is 0.005. In the newest pair the
largest response discrepancies occur at 0.5 per Mpc. GRAVITAX shows
stronger suppression of cold-plus-baryon power at the corresponding
maxima. The largest cross-solver log cold-plus-baryon to total-matter
differences are 0.003073 and 0.007682 at 0.06 and 0.15 eV, above the
0.001 tolerance. Their extrema occur at lower wavenumbers than the
largest mass-response differences. All three absolute-power and
expansion comparisons for the newest pair meet the prescribed
2% power and 0.2% expansion tolerances.

The maximum change in log mass response from the GRAVITAX release
update was 0.000236 and from the CAMB update was 0.000156. The
per-node release shifts reconstruct the change in the cross-solver
residual. The finer CAMB 2.0.5 run changes absolute log power by at
most 0.000872 across the sampled points. These checks distinguish
the persistent cross-solver gap from the smaller changes observed
when moving between these releases or tightening CAMB settings.
They leave its physical or numerical origin open.

The study reruns the frozen V2 harness with the two new wheel versions.
It tests the native CPU performance-preset route and includes any
release-default changes in the result. The published benchmark also
uses other configurations. The comparison does not establish their
accuracy or contradict the paper's separate survey analyses. Replay
`control_v2.py` as in V2 with the new overlays and then invoke
`python -B compare_v3.py NEW_RECEIPT_DIR` on the nine new solver
receipts. The [release wheel pins](release_pins.json) and
[previous-input pins](v2_pins.json) record the exact sources.

The native CPU massive-response route remains held for likelihood
work pending reconciled perturbation settings or an independently
validated solver route. The action-derived ITSM background, matter
and Weyl responses, CMB spectra and survey fits remain open.
Rule-9 deferred, `physics_pass=false`, `gate_effect=NONE`.

[GRAVITAX release](https://pypi.org/project/gravitax/1.1.0/) ·
[CAMB release](https://pypi.org/project/camb/2.0.5/) ·
[Four-pair comparison](results/comparison.json)
