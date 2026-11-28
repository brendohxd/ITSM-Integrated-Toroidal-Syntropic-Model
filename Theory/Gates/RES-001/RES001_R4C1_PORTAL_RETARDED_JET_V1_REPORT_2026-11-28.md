# A16.3/A14 · Two-way sourced B1 response at injection

28 November 2026. On the old homogeneous B1 event at \(\ell=4\),
both radial-to-reservoir and reservoir-to-radial displacement impulse
responses have zero first and second observation-time derivatives.
Their third derivatives are both \(-3/7\) in the registered action
and time units. In the specified constant-strength control, the first
difference appears at order four, with candidate minus control
derivative \(-3/14\) in both cross directions.

## Actual kernel derivatives

Use \(q\) for all ten reduced configurations in the registered dust
and spatial gauge. The unforced linear equation is
\[
 \ddot q=L(t)q+E(t)\dot q.
\]
For either source at \(t'=0\), set \(q(0^+)=0\) and use the original
sourced-probe lift for the velocity jump \(J=\dot q(0^+)\).
The readout is \(R(t)q(t)\), where the radial row uses
\((u,v)/\sqrt{u^2+v^2}\) and the other row reads \(\delta r\).
This uses the full generator, including the condensate phase and
the dynamical geometry, frame and force directions. The initial
algebraic constraint reconstruction and sourced Ward conditions come
from the [probe lift](RES001_R4C1_PORTAL_PROBE_LIFT_V1_REPORT_2026-11-27.md).

The state derivatives are \(q''(0)=E_0J\) and
\(q'''(0)=(L_0+\dot E_0+E_0^2)J\). The observed third derivative
also includes \(3\dot R_0 E_0J+3\ddot R_0 J\). The sealed result
for rows and columns ordered radial, reservoir is
\[
\begin{aligned}
 \chi(0^+,0)&=0,&
 \partial_t\chi(0^+,0)&=I,&
 \partial_t^2\chi(0^+,0)&=-3H I,\\
 \partial_t^3\chi(0^+,0)&=
 \begin{pmatrix}
 -9343/770 & -3/7\\
 -3/7 & -458209/46200
 \end{pmatrix}.
\end{aligned}
\]
Here \(H=\sqrt{3469/4620}\). Freezing the radial observation vector
changes its diagonal third derivative by \(+3\). At this particular
event the full reduced cross entries equal the bare portal's
contribution at third order.

The source term in normalized dust-current continuity is \(0\)
per unit radial force and \(-5/4\) per unit reservoir force. Its impulse
integral is the corresponding number jump. The reconstructed flux
has zero impulse jump for both drives. The constant-strength control
uses those same sourced probes at injection.

## Constant-strength control

Keep the same quadratic blocks and moving relational directions,
and replace only the strength \(\gamma(t)=g_r\sqrt{u^2+v^2}\,r\) of
the direct mixed potential by its event value \(3/7\). The background
gives \(\dot\gamma(0)=3/28\). Both reductions have the same \(L_0\),
kinetics and first three observation-time derivatives. The first
difference is \(2\Delta\dot L_0J\) in the state fourth derivative,
where \(\Delta\) denotes candidate minus control. The action sign
and positive unit cross kinetic normalization at injection give
\[
 \partial_t^4(\chi_{\rm candidate}-\chi_{\rm control})(0^+,0)
 =-\frac{3}{14}\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
The local cross expansion coefficients are therefore \(-1/14\)
at cubic order for either model and \(-1/112\) at quartic order
for their difference. The control matches the initial preparations,
impulse columns and reconstructed current injection. Continued
current, diagonal response and work matching have yet to be tested.

## Verification and remaining work

- [Freeze](RES001_R4C1_PORTAL_RETARDED_JET_V1_SPEC_2026-11-28.md).
- [Original-generator calculation](../../../Analysis/MasterTests/r4c1_portal_retarded_jet_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/r4c1_portal_retarded_jet_v1_20261128/receipt.json).
  8/8 checks, 220 pins and byte-identical replay.
- [Independent Euler-series audit](../../../Analysis/MasterTests/audit_r4c1_portal_retarded_jet_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/r4c1_portal_retarded_jet_audit_v1_20261128/receipt.json).
  7/7 checks, 222 pins and byte-identical replay.

Next construct the actual two-time kernel on the conditional old-B1
trajectory at \(\ell=4\), with the time-varying source, readout and
current maps. The existing propagator certificate's mode list does
not contain \(\ell=4\). Its residual-bounding method can be reused
for this shell with a sourced error budget and an independently
matched control. The finite-time kernel, reflected-branch numerical
control, sustained matching and physical response window remain open.
Rule-9 review deferred. physics_pass=false. gate_effect=NONE.
