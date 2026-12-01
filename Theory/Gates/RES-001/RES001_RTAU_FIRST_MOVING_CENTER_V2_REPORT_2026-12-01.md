# A09.2 first recentering along the original action velocity

1 December 2026. Constructed a constraint-exact family whose initial
tangent is the original prepared action velocity. The displaced
center and overlap have explicit static bounds. The predictor parameter
is measured in original time units. This calculation supplies no
solution error bound at that time.

Let \(F=(S,G)\) be the static joint constraint map and let the previously
certified graph be \(z(k)=k+w(k)\) on the fixed kernel of \(DF(0)\).
The [actual prepared velocity](RES001_RTAU_PREPARED_STRONG_RATE_V1_REPORT_2026-11-30.md)
satisfies the original linearized constraints and both charge rows.
Drop only the separately counted clock mean coordinate and keep its
reconstruction. The shape-source rate is bounded by twice the certified
strong reference rate because the prepared tangent has zero finite
correction derivative and the clock projection has norm at most two.
The trace component is supplied by the derivative of the original
scalar solve and bounded using its source-to-trace Lipschitz constant.
Thus the exact lifted action velocity \(v\) belongs to the joint
kernel and \(\|v\|<10^{90}\) in the combined norm. The first trial
underestimated the inherited Lipschitz cap. Its failed assertion,
inputs and receipt remain available.

Take \(k_c=\varepsilon v\) with \(\varepsilon=10^{-401}\). The
new chart is \(\zeta\mapsto z(k_c+\zeta)\) for
\(\|\zeta\|\le5\cdot10^{-311}\). This region is inside the previously
certified kernel ball because \(\|k_c\|\le10^{-311}\).
The original complement inverse times the derivative change is below
\(2\cdot10^{-19}\) throughout the shared graph, using the
[static inverse and Hessian bounds](RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md).
The nonlinear complement correction at the displaced center is less
than \(10^{-330}\). Its derivative on the kernel at the center is
less than \(10^{-19}\); retaining it is necessary for the shifted
tangent map. The analytic fixed-charge reconstruction supplies the
physical state and lapse on both charts.

The transition from old to centered kernel coordinates is
\(k\mapsto k-k_c\). Its derivative is the identity. The physical
reconstruction and its derivative coincide at corresponding points,
so the pullbacks of the physical tangent energy and of the
symplectic form agree on the overlap. This compares tensors at the
same state, with their coefficients and differential evaluated there.
It gives no energy comparison between two different background
states without coefficient drift bounds.

For an evolving predictor set \(k_c(t)=tv\) and let \(\Phi\) be the
full physical reconstruction from the kernel. The predictor's
physical equation defect is
\[
  d(t)=D\Phi(tv)v-\mathcal X(\Phi(tv)),
\]
where \(\mathcal X\) denotes the original action vector field.
At the root \(d(0)=0\) by construction. The static overlap calculation
does not bound the remaining defect. In particular, it does not
provide a continuation beyond the existing certified graph. The
next check is to enclose \(d(t)\) in the actual weak evolution norm
and verify the propagated error and spatial domain at a displaced
center. A wider chart will require materially sharper bounds or a
validated trajectory with renewed inverses.

[First failed test](../../../Analysis/MasterTests/outputs/rtau_first_moving_center_v1_20261201/receipt.json),
[corrected calculation](../../../Analysis/MasterTests/outputs/rtau_first_moving_center_v2_20261201/receipt.json),
[separate overlap control](../../../Analysis/MasterTests/outputs/rtau_first_moving_center_audit_v2_20261201/receipt.json).
The corrected receipts passed 5/5 and 4/4 with exact replays.
Numerical residence, dynamical coupling error and physical validity
remain OPEN. Review DEFERRED, physics_pass=false, gate_effect=NONE.
