# A09.2 · Actual normalized compensated trace operator rate

27 November 2026. The actual background-coefficient derivative of the
compensated trace operator on the original prepared slice has a
certified \(H^1\to H^{-1}\) bound below \(13.765136\) in the
registered normalization. This supplies the \(\dot L_\Sigma f\)
term in the differentiated reconstruction. Clock and free-source
rates, the solved moving lift and the cross generator remain OPEN.
Review DEFERRED. R-tau UNADOPTED. physics_pass=false. gate_effect=NONE.

## Differentiate the current operator used by the prepared tests

Use the [normalized other-action operator](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md)
in the original fixed periodic coordinate. Write \(M=N\sqrt{\det h}\)
and \(v_n=q_t-\mathcal L_S q\). Let \(F_0\) be the canonical
lapse-gradient improvement of the other action. Its density is
\[
 I_o=L_o-p_o\cdot v_n-D F_0,\qquad \Sigma=I_o/M .
\]
At fixed shift representation, define \(g_q=L_{o,q}+T_S^\mathsf{T}p_o\)
and \(g_d=L_{o,d}+S^z p_o\). The material Legendre identity cancels
the normal-rate acceleration from the derivative of \(I_o\):
\[
 \dot I_o=g_q\cdot q_t+g_d\cdot Dq_t-\dot p_o\cdot v_n-D\dot F_0,
 \qquad
 \dot\Sigma=\dot I_o/M-\Sigma\,\dot M/M .
\]
The \(\dot p_o\) used here are the original full-action canonical
Euler rates on the ordinary slots. The other-sector Legendre expression
uses the twelve ordinary velocity variables. The clock momentum
continues to participate in the full momentum constraint.
For the derivative of \(g_q,g_d\), solve the ordinary material rate
using the Hessian of \(L_o\) and the full \(\dot p_o\).
The shift in this solve is a representation parameter. The result
does not assign zero to the physical shift rate.

At the registered first jet, \(\dot M/M=3\Lambda-\beta\psi_t\).
Keep \(\dot F_0\) and \(\partial_t F_{0,q_i}\),
\(\partial_t F_{0,Dq_i}\) from their total canonical derivatives,
including the required first spatial coefficient of \(\dot p_o\).
In the normalized \(A_0\) array the term
\(-\Sigma\,\partial_{q_i}\log M\) is differentiated in both factors.
The contraction bound for the twelve-rate ordinary material inverse is below
\(0.002211\) on all sixteen actual root cells, with inverse
norm cap \(6.014039\) in the declared infinity norm. No second
spatial coefficient of \(\dot p_o\) or \(Z_{tt}\) enters the result.

The normalized local trace coefficients are the contractions of
\(A_0,A_1,A_2\) with the trace embedding and its spatial derivatives.
The rates retain the derivative of the embedding and its derivatives.
At the conformal first jet, \(a_2=-a^{-2}\) and
\(\dot a_2=2\Lambda/a^2\). The independently evaluated geometry
formula overlaps the initial-cell direct enclosures throughout the
root box. Its strict positivity excludes a frozen principal
coefficient. This uses the actual first jet without assuming later
conformality. The [adapted-coordinate full-current derivative](RES001_RTAU_PLANAR_CURRENT_DRIFT_V2_REPORT_2026-11-19.md)
has its own measure and operator and is preserved as a separate result.

## Compose the weak derivative

Write the static operator as
\[
 L_\Sigma f=a_2 D^2 f+a_1 D f+a_0 f-\mathbf r_e\cdot T f .
\]
Here \(T\) is the original-coordinate normalized trace-to-momentum
map, \(\mathbf r_e\) the eliminated metric rate divided by \(M\).
The canonical improvement is independent of the eliminated metric
momenta. Thus \(\dot{\mathbf r}_e\) uses both the reconstructed
material rate derivative and \(\dot M/M\).
Use the [original momentum drift](RES001_RTAU_TRACE_MOMENTUM_DRIFT_V2_REPORT_2026-11-09.md)
with the weighted normalization and full longitudinal primitive.
The accompanying [longitudinal test-lift result](RES001_RTAU_LONGITUDINAL_LIFT_DRIFT_V1_REPORT_2026-11-27.md)
retains the free clock and trace-momentum source terms separately.

For a fixed trace, the nonlocal term has rate
\(-\dot{\mathbf r}_e\cdot T f-\mathbf r_e\cdot\dot T f\).
In the weak principal part, integrating by parts differentiates
both the test and the coefficient \(\dot a_2\). A constant-test
periodic control rejects omission of the latter term.

| Quantity | Outward upper bound |
|---|---:|
| \(\|\dot a_2\|_\infty\), from the exact geometry formula | 1.733425 |
| \(\|D\dot a_2\|_\infty\) | 0.000396171 |
| \(\|\dot a_1\|_\infty\) | 0.043609 |
| \(\|\dot a_0\|_\infty\) | 5.585374 |
| \(\|\dot{\mathbf r}_e\|_\infty\) | 3.033140 |
| \(\|T\|_{L^2\to L^2}\) | 1.918396 |
| \(\|\dot T\|_{L^2\to L^2}\) | 0.335625 |
| Local coefficient rate, \(H^1\to H^{-1}\) | 7.362803 |
| Nonlocal coefficient rate, \(L^2\to L^2\) | 6.402334 |
| Combined \(\dot L_\Sigma\), \(H^1\to H^{-1}\) | 13.765136 |

The underlying interval receipt retains signed local coefficients.
The combined cap is formed before display rounding. The result
applies to the prepared event and its whole root uncertainty.
It supplies no bound uniform over a future physical time interval.

## Evidence and next dependency

- [Frozen specification](RES001_RTAU_COMPENSATED_TRACE_RATE_V1_SPEC_2026-11-27.md).
- [V2 executable](../../../Analysis/MasterTests/rtau_compensated_trace_rate_v2.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_compensated_trace_rate_v2_20261127/receipt.json).
  8/8 checks, 614 pins, exact replay.
- [Separate material, measure and weak-form audit](../../../Analysis/MasterTests/audit_rtau_compensated_trace_rate_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_compensated_trace_rate_audit_v1_20261127/receipt.json).
  9/9 checks, 616 pins, exact replay. The audit checks a separate
  regular material example, the weak omission control and the
  sixteen actual signed coefficient intervals and bound composition.
- The [V1 arithmetic failure](RES001_RTAU_COMPENSATED_TRACE_RATE_V1_FAILURE_2026-11-27.md)
  is retained. The second version uses the outward interval rational
  \(2/5\) in the measure derivative rather than multiplying a scalar
  context value by a nondegenerate interval. Acceptance checks and
  equations are unchanged.

Next derive the actual clock-column coefficient derivative, notably
\(\dot\alpha\) and the momentum image of the moving clock source, and
the free-slot and primitive source rates. Then solve the complete
differentiated trace/current equation and impose the original mean
correction before the \(2\times2\) comparison. MAT-001 stays BLOCKED.
