# A12.6 · Matched transport clocks for dissipative SIDM

26 December 2026

The high-strength atomic simulation remains much faster than the
unchanged effective formula would suggest after matching the transport
threshold. Its archived clock is only 42–43% of the high-strength
fixed-loss clock at every registered shell-8 crossing. The unchanged
formula predicts an atomic-to-fixed-loss total-clock ratio of 89.65%.
At high strength the simulations put the atomic run ahead of the dark
fermion run, while the effective total-clock formula gives the opposite
ordering. This ordering difference is already present at the first
Knudsen-three crossing on shell 8.

| Model, strength | Clock at Kn = 3 | Clock at Kn = 1 | Clock at Kn = 0.1 | Archived terminal clock | Effective total clock |
|---|---:|---:|---:|---:|---:|
| Fixed loss, low | 158.429 | 164.013 | 164.973 | 164.979 | 161.453 |
| Dark fermion, low | 86.807 | 88.877 | 89.130 | 89.132 | 88.167 |
| Atomic, low | 124.435 | 137.950 | 141.422 | 141.512 | 143.963 |
| Fixed loss, high | 32.637 | 34.113 | 34.313 | 34.313 | 44.882 |
| Dark fermion, high | 20.773 | 21.474 | 21.554 | 21.554 | 23.331 |
| Atomic, high | 13.989 | 14.477 | 14.530 | 14.530 | 40.237 |

Times are in archive simulation units. The Knudsen numbers are measured
at the notebook's shell index 8, using its elastic cross-section
convention. Reported crossings use log interpolation between adjacent
stored values. The receipts retain the full snapshot brackets and linear
interpolation. Dividing by 2,000 converts each time to the elastic-clock
units used in the first control.

The atomic high-strength time from the shell-8 Knudsen-one crossing to
the archive's endpoint lies between 0.0521 and 0.0552 time units. The
gap from that endpoint to the effective total clock is 25.7069 units.
Even the upper bound on the observed late interval is only **0.215%**
of the gap. A shared density crossing at 1,000 times the NFW scale density
also gives an atomic-to-fixed-loss time ratio of 0.4232 at high strength.
The six tracks were already past density 100 at shell 8 in their first
saved state. Those events carry no inferred crossing time.

The six recovered trajectories contain 14,022 saved states. The byte
range SHA-256 checks, compressed member hashes, CRCs, final timestamps,
terminal steps and shell-8 terminal Knudsen numbers agree with the
original archive control. Both the clock extraction and the ratio
bracket audit replayed byte for byte. The initial parser stopped on the
archive preamble. The failed executable and output remain preserved with
SHA-256 `48eed0fcb30eb63c325ce232919465561ea5934f1c67454b04fb16acdce07c3f`
and `11dbc4754e13fedcb450c33b50691da10caa967fe542012752aa74e1296ad847`.

The analytic times are total-clock predictions and do not predict the
individual finite-threshold events in the table. The comparison rules
out the observed late stopping interval as a sufficient explanation
for the high-strength outlier in these six simulations. Identifying
which dynamical term drives the difference, comparing the full archive
grid, and deriving an ITSM energy redistribution law remain open.
Rule-9 deferred, `physics_pass=false`, `gate_effect=NONE`.

Replay `python -B control_v2.py RANGE_DIR` with the original
[pinned byte ranges](../SIDM_COOLING_CONTROL_V1_2026-12-12/range_sources.json),
then `python -B endpoint_audit_v2.py` against the sealed receipt.

[Public simulations](https://zenodo.org/records/24326315) ·
[Cooling model](https://arxiv.org/html/2612.15647v1) ·
[Clock receipt](receipt.json) · [Endpoint audit](audit_receipt.json)
