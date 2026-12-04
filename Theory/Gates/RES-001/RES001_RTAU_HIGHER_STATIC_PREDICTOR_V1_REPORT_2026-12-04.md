# A09.2 higher static reconstruction on the first predictor segment

The original fixed-complement constraint graph extends in the
higher spatial norm over the registered predictor segment
\(0\le t\le10^{-401}\). This follows from the higher prepared
inverse and a complex-ball bound for the unchanged static map.
It applies to the predictor's compatible states. A dynamical
trajectory error or a new graph beyond the original spatial
neighborhood does not follow.

## Higher-order analytic envelope of the static map

Use \(F=(S,G)\) of the original
[joint trace and shape owner](RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md),
with higher source norms \(q\in H^4\), ordinary momentum and
corrected density in \(H^3\), and clock momentum and \(Z\) in
\(H^4\). The trace input is \(H^4\) and output is \(H^2\).
Take the complex combined ball of radius \(R=10^{-60}\) about
the exact prepared state. Its projection into the original
strong coordinates is inside the already certified
\(10^{-57}\) joint disk. The original normalization, positive
clock branch and finite shape maps are those on that disk.
In particular the finite shapes have envelope \(10^4\).

Use the measured [prepared high static inputs](../../../Analysis/MasterTests/outputs/rtau_prepared_high_static_v1_20261204/receipt.json).
The coefficient groups \(q,Dq\) are together below \(10^5\)
in component sum \(H^3\) on this ball, including injection of
the fixed trace section. At the prepared metric the exact
scale profile and fixed Jacobian give \(H^4\) caps below ten
for the volume, inverse volume, stiffness and its inverse, and
the fixed mean weights. This follows by the prepared diagonal
form, the measured \(V^{-1}\) and inverse Jacobian caps and
the elementary derivatives of \(a=e^{\cos z/13000}\). On the
complex ball a cap of 100 suffices for each by the product
bound 50 and inverse or binomial series about those same exact
fields. The projected weighted momentum matrix \(A\) fits
the same bound. The finite mean inverse has the inherited
bound six and \(|\langle V^{-1}\rangle|>1/2\).

The projected clock source \(vZ\) in \(H^3\) costs at most
\(32\cdot100\cdot10^5\). Its primitive gives an \(H^4\)
flux \(B_c\). On the complex ball use
\(|c|\le 200\|B_c\|_{H^4}\) for the weighted periodicity
constant. The stiffness product, final primitive and
normalization give \(\|\psi\|_{H^5}<10^{16}\).
For the momentum source retain both
\(\pi_F\cdot Dq_F\) and \(\pi_\psi D\psi\), with the
original normalized primitive and finite weighted projection.
These bounds give \(\|\pi_o\|_{H^3}<10^{40}\). The two
estimates are norm envelopes. In the branch checks the
original smaller *variation* and force bounds continue to
come from the included lower-order disk.

For the local normalized action use the
[scalar trace owner](RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md).
Its polarization bound gives pointwise envelopes below
\(10^{12}\) on a \(10^{-6}\) complex box of independent local
first jets for \(L_0,P_0,H\), the frame lift and the curvature
flux. For the action coefficients the box follows by the
first-jet coefficient bounds in that owner: independent
constant increments realize the pointwise changes within the
certified ordinary ball at each evaluation point. The frame
lift and curvature flux use only the same metric, frame,
first-jet products and bounded inverse metric. The prepared
pointwise ordinary inverse is below 64. Cauchy's bound on
\(DH\) on the half box gives \(2\cdot10^{18}\) after rounding
and using the component sum direction norm. On the
\(10^{-24}\) local inverse disk the Neumann margin gives
\(\|H^{-1}\|<128\), also for the much smaller actual
displacement from the prepared local first jets.

Apply the Sobolev chain rule to these local maps through
three spatial derivatives. In a box of radius \(d\) with
pointwise envelope \(E\), a sufficient component envelope
is \(10^6 E d^{-3}(10^5)^3\) here: the third spatial
derivative consists of the first partial on the third jet,
three second-partial terms on first and second jets, and the
third partial on three first jets. Directional Cauchy
constants through order three and the one-dimensional
Sobolev products fit the stated factor in the component sum
norm. It gives \(10^{55}\) for the ordinary local factors
and \(10^{100}\) for the ordinary inverse in \(H^3\).
In
\[
 S=v^{-1}\left[L_0-\tfrac12(\pi_o-P_0)^{\mathsf T}
 H^{-1}(\pi_o-P_0)-D(\pi_o^{\mathsf T}B-K_0)\right]
 -\Sigma_{o,*}-w_*-T_{\xi,*}\delta\pi_\psi-\alpha_*D\delta\psi
\]
the quadratic term uses the \(H^3\) products and the
improvement is differentiated into \(H^2\). Retain the
original anchored compensation from the higher static
inputs. The resulting \(H^2\) envelope for the combined
static residual is below \(10^{230}\). This ceiling deliberately
leaves room for component sums, the anchor subtraction and
the original weighted normalization.

## Same compatible graph on the first segment

Two-variable Cauchy on radius \(R/4\) in each direction
gives \(\|D^2F\|\le16\cdot10^{230}/R^2<10^{352}\)
on the half ball. The [prepared joint inverse](RES001_RTAU_PREPARED_HIGH_JOINT_CAP_V1_REPORT_2026-12-04.md)
fits \(2\cdot10^{24}\) on the original complement. The
[prepared kernel direction](RES001_RTAU_PREPARED_EXTRA_RATE_V1_REPORT_2026-12-04.md)
fits \(10^3\), so the registered segment fits the higher
kernel radius \(r=10^{-398}\). On the correction ball
\(\|w\|\le r\), the inherited iteration has contraction
rate at most \(4\cdot10^{-22}\), and its offset at zero
is at most \(10^{-22}r\). The inverse on the reconstructed
graph is below \(3\cdot10^{24}\) by the same Neumann
margin. The same lower graph is obtained by uniqueness in
the previous correction ball. Restore the original fixed
clock charge and lapse including the off-auxiliary term.

This establishes higher static reconstruction on the
first prescribed segment. The two original charges and
finite shape rows are part of that reconstruction. The
next step is the actual strong defect of the reconstructed
predictor and the coupled error estimate. Physical time
of residence through \(t=0.05\) remains open.

Review DEFERRED, physics_pass=false, gate_effect=NONE.
