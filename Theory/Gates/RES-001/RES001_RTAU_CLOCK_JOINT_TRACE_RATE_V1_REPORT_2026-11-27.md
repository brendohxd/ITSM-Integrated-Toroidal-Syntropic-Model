# A09.2 · Actual clock-column rate and projected ordinary first-jet equation

27 November 2026. The actual compensated clock-column derivative and
the joint operator's coefficient derivative are bounded on the prepared
root. The latter has \(H^1\to H^{-1}\) norm below \(13.765757\).
For the named ordinary input \(A\), the exact projected first-jet
inverse formula gives \(\|\dot f_A^{\,0}\|_{H^1}<11.572\) with the
corrected-density source held fixed before imposing the original
longitudinal mean. A source-specific numerical field enclosure and
the full projected coupling remain OPEN.

## Actual force coefficient derivative

Use the original fixed coordinate, \(a_t=a\Lambda\), and the
[canonical clock-momentum rate](RES001_RTAU_LONGITUDINAL_LIFT_DRIFT_V1_REPORT_2026-11-27.md)
on the same sixteen whole-root cells. Write \(s=D\psi\),
\(p=(\psi_t-S^z s)/N\), and \(Y\) for the full squared rest-gradient
norm. The force density per proper volume is
\[
 F=K_Q(\gamma p+V^z s)^2/2-A Y^{3/2},\quad
 \pi_\psi=a^3 F_p,\quad k=\pi_\psi/(2a)=a^2 F_p/2 .
\]
The ordinary Legendre expression and the original clock momentum
constraint retain their separate roles. This calculation uses the
actual enclosing \(\dot k\) from the full canonical Euler row.
At fixed \(p\), the other time dependence of \(F_p\) comes from the
actual metric, frame and clock-gradient first jet. Then
\[
 p_t=\frac{2\dot k/a^2-2\Lambda F_p-(\partial_t F_p)_p}{F_{pp}},
 \qquad
 \alpha=-(p F_{ps}+F_s).
\]
The explicit derivatives include the metric in the rest-vector
contractions and the derivative of \(\sqrt{Y}\). All sixteen actual
cells give \(Y>1.9\times10^{-11}\) and \(F_{pp}>2.99\).
The rate \(p_t\) lies in \((-0.549825,-0.543404)\) in the stated
units. The computed \(\dot\alpha\) bound is \(1.125791\times10^{-4}\).
The recovered proper rate recomposes the original canonical clock
rate with overlapping enclosures on every cell. This is a local
Legendre certificate, with physical kinetic admission still open.

## Differentiate the normalized momentum image

Let \(u_a=1/a\), \(P=D^{-1}(I-\langle\cdot\rangle)\) and
\[
 T_{u_a}x=u_a\left(x-\frac{\langle u_a x\rangle}{\langle u_a\rangle}\right).
\]
In the clock source part of the projected longitudinal map at this
first jet, \(\mathcal M_\psi(d)=T_{u_a}P(kd)\) is the longitudinal
metric-momentum contribution. The original unprojected mean remains
a separate constraint. Differentiation in the fixed coordinate gives
\[
 \dot{\mathcal M}_\psi(d)=\dot T_{u_a}P(kd)+T_{u_a}P(\dot k\,d).
\]
For the weighted means \(m_x=\langle u_a x\rangle/\langle u_a\rangle\),
\[
 \langle y,\dot T_{u_a}x\rangle=\langle\dot u_a(y-m_y)(x-m_x)\rangle .
\]
Since \(\dot u_a=-\Lambda u_a\), the rate satisfies the quadratic-form
bound \(-\Lambda_{\max}T_{u_a}\le\dot T_{u_a}\le-\Lambda_{\min}T_{u_a}\)
on this event. In particular \(\|\dot T_{u_a}\|_{L^2\to L^2}\le
\Lambda_{\max}\|u_a\|_\infty\). Both mean-normalizer terms are included.
The compensated clock column is
\(S_w d=-\alpha d-r_{e,z}\mathcal M_\psi(d)\), where \(r_{e,z}\)
denotes the longitudinal slot of \(\mathbf r_e\), with time
rate from the [normalized trace calculation](RES001_RTAU_COMPENSATED_TRACE_RATE_V2_REPORT_2026-11-27.md).
This gives \(\|S_w\|_{L^2\to L^2}<0.521855\) and
\(\|\dot S_w\|_{L^2\to L^2}<1.893191\).

For the ordinary zero-auxiliary source, the projected clock
gradient is \(d=K_f f=T_{u_a} P[-a s Df]\).
The actual conformal first jet and fixed coordinate justify
differentiating this expression using \(D\psi_t\) and \(\Lambda\).
The bound for \(\|\dot K_f\|_{H^1\to L^2}\) is below \(0.000235729\).
Thus the full coefficient derivative of
\(L_{\mathrm{joint}}=L_\Sigma+S_w K_f\) on this source convention
has the stated bound from \(\dot L_\Sigma+\dot S_w K_f+S_w\dot K_f\).

## Prepared ordinary source and original mean correction

Let \(w_*\) be the registered odd, corrected-density seed of
\(A\). Hold it fixed before the mean correction, keeping zero
auxiliary source and other independent inputs zero. The exact
projected first-jet solution is
\[
 \dot f_A^{\,0}=-G_{\mathrm{joint}}
   [\,\dot L_\Sigma f_A+\dot S_w d_A+S_w(\dot K_f f_A)\,].
\]
The actual first-jet coefficients preserve the reflection
transformation. For the prepared scalar odd \(f_A\) the expression
in brackets is odd, with the induced clock derivative having even
parity. The inherited [certified joint inverse](RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_REPORT_2026-11-25.md)
applies at the event. The exact Gram bound for the two correlated
trace trials, plus their error, yields \(\|f_A\|_{H^1}<0.317\).
Combine this with the
[fixed-trace clock bound](RES001_RTAU_AUXILIARY_LIFT_DRIFT_V1_REPORT_2026-11-27.md)
and the other signed interval results to get
\(\|\dot f_A^{\,0}\|_{H^1}<11.572\).

For the original longitudinal mean derivative, add the known
coefficient and fixed-trace clock terms to
\(\langle R\dot f_A^{\,0}+k K_f\dot f_A^{\,0}\rangle\).
This gives \(|\dot\ell_A^{\,0}|<0.046846\).
Let \(u=\sin(3z)\) in the corrected-density slot and \(f_u=G_{\rm joint}u\),
with the corresponding zero auxiliary and free inputs.
The full longitudinal condition at the event is satisfied by
adding \(-(\dot\ell_A^{\,0}/\ell_0(u))u\) to the source rate
and the same coefficient times \(f_u\) to the trace rate.
This uses the certified nonzero odd pivot. Its conservative
coefficient bound \(18462\) allows wide uncertainty.
A tighter actual field and residual enclosure is needed before
drawing conclusions about conditioning or evolution.

The named momentum and quartic lifts have additional free-source,
primitive, normalization and basis-projection terms. The present
equation covers the A source family and its longitudinal correction.
It does not supply the \(2\times2\) matrix.

## Evidence

- [Frozen specification](RES001_RTAU_CLOCK_JOINT_TRACE_RATE_V1_SPEC_2026-11-27.md).
- [Executable](../../../Analysis/MasterTests/rtau_clock_joint_trace_rate_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_clock_joint_trace_rate_v1_20261127/receipt.json).
  10/10 checks, 619 pins and byte-identical replay.
- [Separate weighted-map and projected-solve audit](../../../Analysis/MasterTests/audit_rtau_clock_joint_trace_rate_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_clock_joint_trace_rate_audit_v1_20261127/receipt.json).
  10/10 checks, 621 pins and byte-identical replay.

Next construct the actual signed source and trace-rate trial from
the assembled first-jet equation, with a certified residual norm and
tightened original mean correction. Extend it to the other named
lifts with their distinct free-source maps. R-tau UNADOPTED.
Review DEFERRED. physics_pass=false. gate_effect=NONE. MAT-001 BLOCKED.
