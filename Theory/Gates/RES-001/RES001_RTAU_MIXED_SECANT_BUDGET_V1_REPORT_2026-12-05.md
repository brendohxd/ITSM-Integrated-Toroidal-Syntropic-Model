# A09.2 fixed-chart mixed operator secant and differentiated forcing budget

5 December 2026. Evaluate the secant of the original reduced rate
on the first predictor direction in the registered reference source
coordinates. The comparison is conditional on both states lying
in the original compatible chart. It retains the original two
charges, lapse, weighted shift, canonical means, and finite
trace/shape reconstruction. No new physical trajectory is assumed.

## Estimate the secant in the lower strong source norm

Let \(k\) be the kernel coordinate in the
[original joint chart](RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md),
with the ordinary configurations and trace in \(H^3\), ordinary
momenta and corrected density in \(H^2\), and the fast fields in
\(H^3\), including the finite slots. Write the supplied trace and
shape as \(z(k)\) and let \(A(z)=\mathcal X(R(z))\) be the original
physical rate with its canonical and charge reconstruction. Use the
fixed reference rate readout \(E\) and three-row repair
\(P_3=I-D\ell_3\) from the
[direct reference defect](RES001_RTAU_DIRECT_REFERENCE_DEFECT_V1_REPORT_2026-12-04.md).
The finite repair acts before the weak norm of the projected rate
is taken. The source norm on an input must include the corrected
density and retained means at their original order.

On the registered convex kernel ball of radius \(10^{-310}\), both
states have \(\|z(k)\|\le 2\cdot10^{-310}\), and the
[weak predictor calculation](RES001_RTAU_PREDICTOR_DEFECT_V1_REPORT_2026-12-01.md)
gives \(\|Dz\|<2,\ \|D^2z\|\le8\cdot10^{291}\).
These latter bounds follow by differentiating the original finite
shape and trace residual together with its fixed-complement inverse,
so the differentiated source also contains the moving trace and shape
corrections. The same owner constructs the analytic extension of
the actual rate on the supplied-trace disk of radius \(10^{-230}\)
with weak output envelope \(10^{70}\). Cauchy's mixed second derivative
estimate gives \(\|D^2 A\|\le16\cdot10^{530}<10^{532}\) on the
inner half of that disk, which contains all the supplied trace states
along the kernel interpolation. Use \(\|DA\|\le2\cdot10^{300}\)
there. The interpolation uses compatible reconstructed states, rather
than a straight interpolation of the physical fields.

Let \(\mathcal F(k)=P_3 E A(z(k))\). Its exact second derivative is
\[
 D^2\mathcal F[k](h,v)=P_3 E\left(
     D^2A[z(k)](Dz[k]h,Dz[k]v)+DA[z(k)]D^2z[k](h,v)\right).
\]
The readout bounds are \(\|E\|\le64\) and
\(\|P_3\|_X<10^{61}\) in the original weak output norm. The
predictor is \(k_p(t)=tv\), with \(\|v\|<10^3\), in these
fixed coordinates. Integrate the derivative above along
\(k_p+s(k-k_p)\) for \(0\le s\le1\), obtaining
\[
 \|[D\mathcal F(k)-D\mathcal F(k_p)]v\|_X
 <10^{659}\|k-k_p\|_K ,
\]
where \(K\) is the lower strong kernel source norm just stated.
This coefficient includes the composition with the finite repair.
The \(DA\,D^2z\) bound dominates the arithmetic. Its size is
a sufficient envelope, without a lower bound on the actual secant.
To apply it in a physical-norm comparison also requires a bound
for the kernel difference in terms of the recovered physical fields
and the higher ordinary density error.

## Conditional mixed-work budget

The intrinsic differentiated error equation in the fixed kernel
coordinates is
\[
 \partial_t e_t=D\mathcal F(k)e_t+
      [D\mathcal F(k)-D\mathcal F(k_p)]v-\delta'(t),
 \qquad \delta(t)=v-\mathcal F(k_p(t)).
\]
This identity retains the secant even though the predictor has
zero acceleration in the fixed source coordinates. It also keeps
the separate \(\delta'\) term. Its current integrated weak cap
is \(10^{-34}\), and the prepared mixed forward map has gain
below \(10^{144}\) once an original compatible source is expressed
in the physical incoming slots.

For a favorable diagnostic, suppose the source embedding into
those slots costs one and this prepared work map is uniform.
The mixed secant coefficient bound is then \(10^{803}\) from
the lower strong kernel norm to mixed square-root energy work.
Its product with the first segment length \(10^{-401}\) is
\(10^{402}\). In the nonnegative comparison system of the
[coupled bootstrap](RES001_RTAU_COUPLED_ERROR_BOOTSTRAP_V1_REPORT_2026-12-04.md),
taking this cap for \(b\) cannot fit a small exponential budget
even with the favorable coefficient \(k=1\) in its spatial
recovery. With this cap alone, a segment of at most \(10^{-803}\)
would suffice to bring the secant rate-time product down to one.
The transformed differentiated-defect integral in the same
diagnostic has envelope \(10^{110}\), before any recovery.
These are diagnostics of the available upper bounds with
favorable assumptions. Neither is a claim about the actual
evolution, the required physical time scale or the true error.

The next useful estimate needs the directional
\(DA\,D^2z[\cdot,v]\) work with the actual curvature and finite
constraint rates, or a stronger predictor and comparison that
avoid charging the full graph curvature to the secant. The
source embedding, uniform energy, higher ordinary difference
and propagation in the strong chart are still open. The first
transition and \(t=0.05\) benchmark remain uncertified.
Review is deferred, \(\texttt{physics\_pass=false}\),
\(\texttt{gate\_effect=NONE}\).
