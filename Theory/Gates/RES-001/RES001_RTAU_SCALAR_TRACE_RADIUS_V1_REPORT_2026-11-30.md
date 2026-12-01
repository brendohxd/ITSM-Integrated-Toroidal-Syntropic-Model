# A09.2 quantitative nonlinear projected trace solve

30 November 2026. The scalar trace equation obtained by exact clock
and momentum reconstruction has a unique local projected solution
for independent strong source data of norm at most \(10^{-212}\).
The trace derivative inverse throughout the declared domain is
bounded by 30285840 from \(H^1_x\) to \(H^3_x\). The analytic
majorants are intentionally conservative. This gives a positive
projected chart radius, with the original finite compatibility
and evolution estimates still to be completed.

## Affine ordinary action and exact normalized trace

Reuse the [exact nonlinear lifts](RES001_RTAU_STRONG_CLOCK_MOMENTUM_LIFT_V1_REPORT_2026-11-30.md)
and [ordinary action dictionary](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md).
Write the normalized local ordinary action, including its
undifferentiated curvature density, as
\[
 {\cal L}(q,Dq,u)=L_0(q,Dq)+P_0(q,Dq)^{\mathsf T}u+
                         \tfrac12u^{\mathsf T}H(q,Dq)u .
\]
Here \(u=(U+B D_xN)/N\), \(U=q_t-\mathcal L_S q\), and \(B\)
has the original frame lapse-gradient slots. At \(N=1\) the
test rates \(u\) are in the twelve ordinary coordinate slots.
The six curvature rates inside the action are the respective
metric slots divided by two. Exact affinity follows from the
quadratic ADM, frame, canonical scalar and alignment terms.
The ordinary momentum is \(\pi=P_0+Hu\), with the
clock-spatial regulator and force contained in the original
nonordinary rows. Set \(\bar B=\pi^{\mathsf T}B-K\) with the original
curvature lapse flux \(K\). The \(D_xN\,\bar B\) term cancels in
the normalized lapse-density expression against the corresponding
term of \(D_x(N\bar B)\). Thus the exact remaining expression is
\[
 \Sigma_o=v^{-1}\left[L_0-\tfrac12(\pi-P_0)^{\mathsf T}H^{-1}
                 (\pi-P_0)-D_x\bar B\right].
\]
In particular the static substitution \(N=1\) in the ordinary
quadratic form uses this cancellation and retains the divergence.
It changes neither the action nor the lapse in the original
reconstruction. The sign of the quadratic term and the dependence
on \(P_0\) follow from the Legendre identity.

## Analytic bounds in the strong chart

Complexify the periodic Sobolev spaces. For local products let
\(\mathfrak n(g)=\|M_g\|_{H^2\to H^2}\) be the norm of multiplication
by \(g\). It is unital and submultiplicative, with
\(\|g\|_{H^2}\le\mathfrak n(g)\le16\|g\|_{H^2}\).
Use the maximum row sum of multiplier norms for matrices.
On a complex ordinary configuration ball of radius \(10^{-5}\)
in the component \(H^3\) sum norm, the prepared determinant and
cofactor estimates extend by absolute series bounds. They give
multiplier bounds of two for metric entries, inverse entries,
volume and its inverse. The \(H^3\) deviation of each prepared
metric entry from the identity is below \(1/2000\). The frame
profiles have harmonics of order at most two, the underlying
amplitudes bounded by \(1/37000\), and a factor \(a^{-1}\) or
\(\bar a^{-1}\) in the adapted chart. Applying \(D_x=J^{-1}D_z\)
through order three gives the multiplier cap \(1/50\) on
the frame fields and their first gradients and on the metric
first gradients. For example a raw trigonometric profile uses
\[
 D_x^3g=J^{-3}\big[g'''-3\lambda'g''
                         +(2(\lambda')^2-\lambda'')g'\big].
\]
The branch of \(\gamma=\sqrt{1+V_{\rm frame}^{\mathsf T}hV_{\rm frame}}\)
and its reciprocal are within the same two bound by the binomial
series. The scalar field components have multiplier caps two,
and their first gradients cap one, from the prepared Fourier
profiles and the \(10^{-5}\) allowance.

On these inputs, evaluate the coefficient bounds from the actual
local expression using constant test velocities of component magnitude
at most one. The Christoffel term has cap \(0.18\) from the metric
inverse and the three first-gradient contributions. The spatial
frame derivative and the normalized-frame acceleration are bounded
using the same contractions as the action. The frozen executable
lists the individual frame invariants, ADM, curvature, alignment,
canonical scalar and potential majorants with the actual parameters.
It gives \(\mathfrak n({\cal L})<10^6\) for the test velocities.
Polarization at zero, single unit vectors, their negatives and
pairs of distinct unit vectors gives a row cap \(48\cdot10^6\)
for \(H\) and a component cap \(10^6\) for \(P_0\).

The actual raw prepared temporal inverse cap seven, transported
with the reciprocal canonical density and configuration slot
weights and normalized to \(N=1\), gives the pointwise adapted
matrix inverse cap 64 at the root. The change of inverse norm is
bounded by \(J^{\pm5}/N\) through these slot factors. For
\(G=H_*^{-1}\) use
\[
 D_x G=-G(D_x H_*)G,\qquad
 D_x^2G=2G(D_xH_*)G(D_xH_*)G-G(D_x^2H_*)G .
\]
The \(H^2\) row envelope for \(H_*\) controls the sup norm of its
first derivative and the \(L^2\) norm of its second. With the
pointwise inverse cap this puts \(G\) in the multiplier algebra
with the explicit norm used by the executable.
Cauchy's estimate on the broader configuration ball and a
multiplier-algebra Neumann series provide a uniform ordinary
inverse on the smaller combined-input ball below.

In the combined variable \(z=(f,s)\), \(f\) is the trial trace and
\(s\) is the independent strong source, including \(w_*\).
Use the sum of \(\|f\|_{H^3}\) and the componentwise source norm of
the lift owner, with \(\|w_*\|_{H^2}\) added. The fixed transverse
trace section gives \(d_0\le4\|z\|\) in the complete lift inputs,
since its two prepared diagonal entries are near the constant
unit multiplier. The exact clock and momentum lifts are holomorphic
on the smaller complex ball: their determinant powers and
normalizer inverses are given by convergent series about the same
anchors and their primitives are bounded linear maps.

For the reduced residual \(S(f,s)\), substitute the two exact lifts
in \(\Sigma_o-\Sigma_{o,*}-w_*-T_{\xi,*}\delta\pi_\psi
-\alpha_*D_x\delta\psi\). The anchored \(T_{\xi,*}\) uses the
transported weighted primitive multiplying the scalar
\(c_*=(\operatorname{tr}K-2K^z{}_z)D_z\psi/v\).
The exact shift derivative and clock profiles give
\(\|c_*\|_{W^{1,\infty}_x}<1\), and the strong projected receipt
gives the same for the adapted anchored \(\alpha_*\).
These linear terms are included in the residual bound.
The product bound for \(v^{-1}\), the \(H^2\) bound for the
curvature/frame improvement before the derivative, and the uniform
ordinary inverse give an \(H^1\) residual bound \(M_S\) on the
combined complex ball of radius \(r=10^{-39}\).
On the half ball the directional first and mixed second derivative
norms are bounded by \(M_1=2M_S/r\), \(M_2=16M_S/r^2\). For the
second bound apply the two-variable Cauchy formula on disks of
radius \(r/4\) along unit directions.

## Certified contraction on independent projected inputs

Let \(A=S_f(0,0)\) and \(a=15142920\) be the inherited strong
inverse cap. In the trial ball \(r_f=10^{-126}\) take independent
source norm \(\|s\|\le r_s=10^{-212}\).
The checked bounds give \(aM_2(r_f+r_s)\le1/4\) and
\(aM_1r_s\le r_f/8\). Consequently
\(f\mapsto f-A^{-1}S(f,s)\) is a contraction with constant
\(1/4\) mapping the closed trial ball into itself. It has a
unique local solution there, with \(\|D_s f\|\le 2aM_1\).
The inverse derivative norm throughout the ball is below \(2a\).
The solution is holomorphic on the open source ball by uniform
iteration, and real on real sources. It preserves the two exact
mean normalizations in the eliminated fields. Since
\(4(r_f+r_s)<10^{-24}\), it meets the already certified
reconstructed-field displacement bound for the seven
fixed-complement distances.

The [specification](RES001_RTAU_SCALAR_TRACE_RADIUS_V1_SPEC_2026-11-30.md),
[quantitative trace receipt](../../../Analysis/MasterTests/outputs/rtau_scalar_trace_radius_v1_20261130/receipt.json)
and [separate normalization and contraction audit](../../../Analysis/MasterTests/outputs/rtau_scalar_trace_radius_audit_v1_20261130/receipt.json)
give 5/5 and 5/5 checks with 977 and 979 pinned inputs. Both replayed
byte for byte. The audit detects omission of the linear Legendre
term and of the lapse-improvement divergence, and checks a
nonlinear mixed-source contraction separately.

The radius only controls the projected graph. To impose the
original four residuals, the finite correction requires a
quantitative derivative or analytic bound for the clock-charge map
on the projected graph, including the off-range auxiliary term and
the physical clock Legendre inverse. The numerical time interval,
flow uniqueness and physical EFT window remain open.
Review DEFERRED, physics_pass=false, gate_effect=NONE.
