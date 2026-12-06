# H4: retained response after the infrared complex quartet

6 December 2026. Reuse the exact saved source summary and sampled response traces from the [retarded-response owner](UVIR-003_STAGE_B_SOURCE_OBSERVABLE_RETARDED_RESPONSE.md). Preserve the original five cases, impulse support, kinetic-normalized source and readout, and first and last flagged quartet indices. Compare the largest saved response within the flagged span, its subsequent maximum for the same source time, and the largest response for any source introduced after the last flag. These are finite-grid comparisons in the owner's dimensionless norm.

| Prepared case | Earlier-source maximum within span | Earlier-source maximum after span | Ratio | Fresh post-span maximum |
|---|---:|---:|---:|---:|
| Baseline | \(7.279\times10^{16}\) | \(1.433\times10^{19}\) | 196.8 | 0.075025 |
| On-shell initial density 0.95 | \(1.547\times10^{15}\) | \(2.678\times10^{17}\) | 173.1 | 0.074727 |
| On-shell initial density 1.05 | \(6.191\times10^{17}\) | \(9.760\times10^{19}\) | 157.6 | 0.075291 |
| Alignment 0.8 | \(7.760\times10^{16}\) | \(1.528\times10^{19}\) | 196.9 | 0.075025 |
| Alignment 1.2 | \(6.830\times10^{16}\) | \(1.344\times10^{19}\) | 196.8 | 0.075025 |

All 181 sampled source times after the last flag in each case have gain below 0.076 through the final sampled observation. The earlier impulse persists in the full evolving system and its largest sampled observable gain occurs after the flagged span. The gains are largest singular values, so the maximizing input direction can differ between readout times. The ratio compares operator norms for the same source time. It does not measure the growth of an individual singular vector or identify the physical mechanism of the post-span response.

An epoch cut at the last flag, without controlling the state entering the remaining segment, is therefore insufficient on these histories. A domain statement must control the inherited full state at its start or exclude histories that pass through the unresolved regime. The next supported calculation is to retain the full phase-space transfer at quartet exit, then propagate it to the retained matter readouts with the original changing normalization. This can test whether a bound on the entering state controls the whole post-exit interval. An infrared stability theorem, physical cutoff and numerical matter matching remain open.

All three saved input hashes matched, the inherited maxima reproduced exactly, and the [new receipt](../../../Analysis/UVIR/UVIR-003/outputs/h4_post_quartet_v1_20261206/receipt.json) replayed byte for byte. Review DEFERRED, physics_pass=false, gate_effect=NONE.
