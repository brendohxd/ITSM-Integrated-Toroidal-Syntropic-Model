# H4 baseline canonical transfer
Compare [6.19, 8] at all archived nodes with no injected source. Retain
all six entering directions and the two existing readouts. Use the
untransformed reduced ADM canonical flow and the transformed canonical
flow as coordinate controls. Reconstruct the two algebraic constraints
at each sampled time and check rank and residuals. Isolate the effect of
the first-cell discrepancy along its registered dominant right singular
direction using canonical propagation beyond that cell. Compare against
the archived 32-substep midpoint control. No continuous certification,
physical entering-amplitude claim, or gauge removal is part of this test.

V2 evaluates the pinned quadratic ADM Hessian and Schur complement directly
in floating point, and applies the documented time-dependent transform
algebraically. The earlier symbolic route spent several minutes simplifying
a determinant before returning any receipt. Check the first-cell endpoint
against the preserved symbolic implementation before reporting this route.


V3 replaces the slow canonical perturbation adaptive run with midpoint
exponentials at 16 and 32 substeps per archived cell, in a constant
canonical basis on each cell. V2 returned no receipt because its matrix
adapter was not installed. Keep V1 and V2 source bytes. Both coordinate
controls and readout refinement must agree within 1e-4; the first-cell
full-discrepancy check remains within 5e-4.


V4 uses 128 and 256 substeps per cell and records all acceptance outcomes.
If coordinate agreement remains unresolved, preserve that obstruction.


V5 tests fourth-order two-node Magnus propagation with 32 and 64 steps.
V4 failed coordinate agreement, refinement, and first-cell reference.
The same three tests remain in force.


V6 uses fourth-order Magnus propagation at 256 and 512 substeps. V5
reduced the coordinate discrepancy but failed all three tolerances.

