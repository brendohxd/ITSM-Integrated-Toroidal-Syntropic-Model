# A12.6 · Dissipative SIDM clocks at matched transport thresholds

Use the six archived fixed-loss, dark-fermion and atomic fluid trajectories
and the exact byte ranges pinned by the first cooling control. Reconstruct
complete saved time series for shell indices 4, 8 and 12. Verify the file
schema, declared ZIP integrity digests, time ordering, and agreement with
the original six terminal snapshot quantities before reading the results.

Define a matched event as the first downward crossing of the shell
Knudsen number through 3, 1, 0.3 or 0.1, or the first upward crossing
of the shell density through 100 or 1000 in NFW scale-density units.
Retain the exact adjacent snapshots as clock bounds, both log-threshold
and linear-threshold interpolation, and cases initially beyond the event
or with no crossing. Keep time in archive units and in the original
elastic clock units. Test the archive-side endpoint effect by comparing
the six terminal clocks with the common-threshold clocks, especially
the high-strength atomic exception.

Reuse the sealed cooling prediction as an unchanged total-clock reference.
A finite threshold happens earlier than termination and is not the
observable predicted by the infinite-trajectory formula. The matched
threshold comparison tests whether differing stop points can account
for the discrepancy. It does not fit new cooling coefficients, establish
causation, infer rates over the full simulation grid, or supply an ITSM
energy-redistribution law.

[First cooling-clock check](../SIDM_COOLING_CONTROL_V1_2026-12-12/REPORT.md) ·
[Public simulations](https://zenodo.org/records/24326315)
