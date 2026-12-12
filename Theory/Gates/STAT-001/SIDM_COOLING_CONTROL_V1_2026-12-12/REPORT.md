# Dissipative SIDM collapse-clock control

**12 December 2026 · Methods only · Rule-9 deferred**

The [Roy–Nadler cooling-curve formula](https://arxiv.org/html/2612.15647v1)
agrees within 20% with four of six matched archive simulations. All three
models agree to within 2.2% at the lower dissipative cross section tested.
The higher cross section exposes two larger discrepancies, especially
in the atomic model. The effective formula overpredicts the atomic
terminal-time ratio by a factor of 2.77 there.

| Cooling model | Dissipative cross section in NFW units | Archive ratio | Predicted ratio | Relative residual |
| --- | ---: | ---: | ---: | ---: |
| Fixed loss | 0.0125 | 0.08249 | 0.08073 | −2.14% |
| Fixed loss | 0.0375 | 0.01716 | 0.02244 | +30.8% |
| Dark fermion | 0.0125 | 0.04457 | 0.04408 | −1.08% |
| Dark fermion | 0.0375 | 0.01078 | 0.01167 | +8.24% |
| Atomic | 0.0125 | 0.07076 | 0.07198 | +1.73% |
| Atomic | 0.0375 | 0.00727 | 0.02012 | +176.9% |

The two strengths correspond to dissipative-to-elastic conductivity
ratios of one sixth and one half. All cases share v_loss/v_s = 0.2.
The archived value uses the final saved time divided by the elastic
clock 2,000, following the released analysis notebook. The high-strength
atomic point exceeds the paper's typical-error scale for this archive
readout. This fixed six-point check cannot estimate the fraction of
outliers in the full simulation grid.

## Numerical and provenance checks

- Independently integrated the collapse kernel on [1,∞) and after
  mapping the measure to a finite interval. The integral recovers the
  elastic limit and distinguishes the nonvanishing low-threshold fermion
  limit from the fixed-loss and atomic limits.
- Used the printed calibration, including a = 2.27, and the released
  notebook's atomic recombination implementation. Literal Eq. 81 lacks
  the notebook's multiplicative temperature-dependent factor and gives
  ratios of order 1e-6 in both atomic fixtures. The source discrepancy
  is recorded without assigning an intended correction to the authors.
- The approximate initial cooling-to-scattering time ratio ranges from
  2.76 to 12.92. Terminal Knudsen numbers at notebook shell index 8
  range from 0.070 to 0.075. Thus the final snapshots probe a different
  transport regime from the long-mean-free-path derivation. The
  comparison uses the notebook's terminal clock convention and does not
  attribute the residuals to a single cause.
- Retrieved 56.47 MB of retained byte ranges from three [Zenodo
  archives](https://zenodo.org/records/24326315) totaling 88.46 GB.
  ZIP paths, member sizes and CRCs checked. The [range ledger](range_sources.json)
  pins each retained segment and the [analysis notebook revision](https://github.com/sandipmroy/dissipative_sidm_analysis_scripts/tree/939b502567790a81a222619a2944cc138528286b).
  One atomic range timed out after a partial transfer and was completed
  with checked contiguous ranges. Initial parser and JSON-output
  assertions were corrected before sealing, with no change to the
  selected members or comparison criterion.

Run `python -B audit.py <range-directory> --output <fresh-directory>`
with the named retained ranges and response headers. The [receipt](results/receipt.json)
replayed byte for byte. This checkpoint compares archived isolated fluid
simulations. The cosmological dSIDM population, stacked-lensing comparison
and a matched ITSM energy-loss or redistribution law remain open.
`physics_pass=false`, `gate_effect=NONE`.
