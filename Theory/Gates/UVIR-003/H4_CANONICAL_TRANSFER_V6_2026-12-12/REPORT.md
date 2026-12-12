# H4 canonical matter readout on the registered interval

The original H4 certificate bounds the continuous affine interpolant. This
checkpoint compares it with the same-action canonical dynamics at the 182
archived times from 6.19 through 8. The comparison uses the same background
initial conditions, fixed comoving momentum, all six normalized entering
directions and the existing two-component matter readout. It injects no
new source and makes no restriction on the finite-q Xi direction.

The native reduced ADM quadratic Lagrangian is evaluated with the original
lapse/shear Schur complement. A separate integration applies the exact
time-dependent coordinate and velocity maps to its quadratic form before
constructing the Hamiltonian. Both integrations use two-node fourth-order
Magnus steps in a constant canonical basis per archived cell. The native
route is repeated at 256 and 512 substeps per cell with tighter background
integration in the latter. The archived comparator uses its existing
32-substep midpoint rule. The prior first-cell symbolic reference is
reproduced within 4.68e-5 in full-transfer discrepancy.

| Sampled quantity | Value |
| --- | ---: |
| Maximum canonical matter-readout gain | 1.1282596963 at 8 |
| Maximum archived matter-readout gain | 3.0323535528 at 8 |
| Maximum norm of the difference between the two readout maps | 2.9379846857 at 8 |
| Maximum later canonical readout from the isolated first-cell Xi error on the registered input direction | 0.0016110328 at 7.30 |
| Maximum readout difference between the two canonical coordinate calculations | 1.08735e-7 |
| Maximum native-coordinate readout change on refinement | 2.72024e-6 |
| Minimum singular value of the sampled lapse/shear constraint matrix | 0.12495304 |
| Maximum relative algebraic constraint residual across the six propagated columns | 1.81e-16 |

The isolated contribution transports the first-cell full-map error applied
to the previously registered dominant Xi input direction through the
canonical remainder of the interval. This specific contribution is small.
The whole archived evolution produces a much larger readout discrepancy.
The two maxima answer different questions and do not bound the contribution
of every possible first-cell error or identify every later source of drift.

Algebraic lapse and shear reconstruction is nonsingular at the sampled
times. The residual checks the reconstruction against the original two
rows. It supplies neither a continuous constraint enclosure nor a full
finite-q Ward identity. The strict homogeneous zero mode is outside the
calculation.

V1 was stopped in the slow adaptive calculation. V2 failed to install the
matrix evaluator. V3 failed the coordinate comparison. V4 and V5 returned
receipts with all three comparison checks false. V6 retains all failed
artifacts and passes coordinate agreement, refinement and the first-cell
reference. The continuous physical matter-readout bound and physically
normalized entering amplitude remain open. The next deciding calculation
is a validated enclosure on one short block of the canonical background,
constraint inverse and readout, with a quantified accumulated error
budget for extending it across the interval.

[Receipt](receipt.json) · [Input hashes](inputs.json) ·
[Original affine certificate](../UVIR003_H4_CONTINUOUS_EXIT_V1_REPORT_2026-12-12.md) ·
[Derivative split](../H4_DERIVATIVE_SPLIT_2026-12-12/REPORT.md).

Review DEFERRED, Rule9_cleared=false, physics_pass=false, gate_effect=NONE.
