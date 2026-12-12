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

