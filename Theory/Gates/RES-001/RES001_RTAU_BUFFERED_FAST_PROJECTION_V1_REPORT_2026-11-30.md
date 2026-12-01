# A09.2 separated fast and ordinary trial bands

30 November 2026. Giving the fast variables a wider Fourier band
bounds the actual fast Schur transfer into the ordinary \(H^2\)
rate. It also bounds the difference between the finite ordinary
Schur mass and the mass obtained by eliminating the full high fast
space. This supplies a different compatible family of trial spaces
for the established nonlinear energy projection. Within this
family the higher ordinary estimate can focus on the ordinary Ward
and density symbols of the full-fast Schur metric. Existence of
uniform trajectories remains open. R-tau unadopted. Review deferred,
physics_pass=false, gate_effect=NONE.

## Exact compatible separated split

Use the [nonlinear constraint chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md)
and the fixed finite-band repair of the
[actual cutoff correction](RES001_RTAU_ACTUAL_CUTOFF_CORRECTION_V1_REPORT_2026-11-30.md).
Separate the reference kernel into an ordinary parameter space
\(\mathcal O\) with an \(L^2\) norm and the remaining fixed low/finite
partners, and an independent high fast parameter space \(\mathcal F_h\)
with \(H^1\) norm. The fixed high/low split is above the finite
repair support. The injections \(E_o,E_f\) and their coordinate
extractions are bounded in the mixed norm. Keep every low partner
in the fixed ordinary/finite complement. No physical zero mode
is projected out. In particular \(E_f\) supplies all required finite
compensations for pure high fast data.

Take the ordinary parameter band to be \(|k|\le n\) and the
fast band to be \(|k|\le M\) in its high sector, with \(M>n\).
Apply the same reference-kernel basis construction and exact
nonlinear chart. The [prior nonlinear time-rate identity](RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md)
holds for any such fixed finite trial spaces. The low finite
projection is independent of \(n,M\). The fast recovery probe
\(E_fJ_0D^2 f\) still belongs to its trial space: it uses the
fast cutoff \(M\) only, with its original finite repair.
Thus the [discrete fast recovery](RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_REPORT_2026-11-30.md)
also keeps its same two fast \(H^3\) bounds.

Let \(a=a_x\) be the actual pulled-back mixed energy at a state
on the supplied strong chart. Its fast block
\(a_{ff}(f,g)=a(E_f f,E_f g)\) is uniformly positive on the high
fast parameter space. Define the full fast Gram lift \(L_h\)
by
\[
 a_{ff}(z,L_h w)=a(E_fz,E_ow).
\]
Here and below the real form is used, with Hermitian real parts
in spectral coordinates. The lift is bounded \(L^2_o\to H^1_f\).
Let \(P_M^a\) be the fast-block orthogonal projection onto the fast
trial band and \(Q_M^a=I-P_M^a\); write \(\Pi_M\) for the plain
Fourier projection in these fast parameter coordinates.
The full-fast Schur ordinary form is
\[
 s_\infty(w,u)=a(E_ow,E_ou)-a_{ff}(L_h w,L_h u).
\]
Minimizing over all high fast variables keeps its positive \(L^2\)
lower bound by the bounded complement extraction. The actual
finite ordinary mass has the exact identity
\[
 s_{n,M}(w,u)=s_\infty(w,u)
         +a_{ff}(Q_M^a L_h w,Q_M^a L_h u)
\]
on the ordinary trial band. Orthogonal elimination keeps both
copies of the omitted lift. For an actual reference source velocity
with components \(F_o,F_f\), tested against this ordinary trial band,
the right-hand side is
\[
 s_{n,M}(w,F_o)+a_{ff}(Q_M^a L_h w,Q_M^a F_f).
\]
In this expression the form \(s_{n,M}\) is extended in its second
argument to all ordinary parameters by the same formula.
The first term accounts for the difference between the two Schur
masses acting on \(F_o\) as well as on the finite velocity.

## Spatial commutators on the supplied strong chart

For the high Fourier parameter norms use unitary spatial
translation, fixing the common finite low block. Its
self-adjoint generator in complex spectral labels is
\(A=-iD\) on the high band and zero on finite partners.
For moving projected fields use only *spatial* translation
derivatives at each state here. On a bounded strong chart
the translated forms \(a_{ff},a_{fo},a_{oo}\) have two
uniform operator-norm derivatives at their base mixed orders.
The following ordering gives this assertion.

- A translation of the actual reference source operators is
  obtained by translating the profile, physical fields, weights
  and cutoff-independent smooth columns. \(D,P,Q_0\) and both
  fixed frequency bands commute with translation. The finite
  repairs and the fixed residual rows are smooth columns and
  tests by the adjoint bootstrap of the
  [cutoff correction owner](RES001_RTAU_ACTUAL_CUTOFF_CORRECTION_V1_REPORT_2026-11-30.md).
  The alternative translation that fixes the low block differs
  by fixed finite-band conjugations with bounded generator.
- The strong field tier \(q_o\in H^3,\pi_o\in H^2,\psi\in H^4\),
  \(Z,\pi_\psi\in H^3\) gives two spatial derivatives into
  each of the weak spaces used in the
  [metric differentiability proof](RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md).
  Translate the implicitly reconstructed fields and the
  original normalized output maps together. The inverse
  derivative identities for the projected trace/clock block
  in its weak spaces and for the finite charge complement
  give two bounded derivatives of their conjugations. All
  products, normalized momentum means and Green coefficients
  use the same weak orders as there. In the geometric Green
  lift the background instantaneous material rates lie in
  \(H^2\) on the strong branch. Two spatial derivatives
  leave them in \(L^2\), as required by the weak flux
  calculation. The weighted inputs and their derivative
  factors are retained. Translation of the frequency-split
  second change translates its coefficient with fixed filters.
- The graph endpoint forms use the positive \(H^1\) coefficient
  topology. Through order two the translated endpoint forms
  have bounded relative derivatives. The minimizer inverse
  in the affine endpoint-sum norm is bounded uniformly in
  the interpolation parameter. Differentiating its stationary
  equation and integrating the envelope gives two bounded
  derivatives of the graph form, by the same comparison as at
  the smooth anchor. This uses uniform positive branch and
  reconstruction margins.

Thus the bounds are uniform on the *supplied* strong ball,
with constants allowed to depend on its size and inverse margins.
The derivatives of the full fast Gram inverse obey the usual
first and second inverse identities in the \(H^1\) Riesz
space. It follows that \(\operatorname{ad}_A^2 L_h
=A_f(A_f L_h-L_h A_o)-(A_f L_h-L_h A_o) A_o\)
is uniformly bounded \(L^2_o\to H^1_f\). The full-fast Schur
form likewise has two uniform commutator bounds after Riesz
representation on ordinary \(L^2\). This argument requires no
two extra spatial derivatives of the time velocity.

## A separated Fourier estimate for the actual Schur transfer

Put \(g_0=M-n>0\). Let \(P_{+}\) select fast frequencies \(k>M\).
On the low ordinary trial space and that fast output space,
\(X=P_+L_h\Pi_n\) satisfies
\[
 A_+X-XA_o=\mathcal L X,\qquad
 \mathcal L^2 X=P_+(\operatorname{ad}_A^2 L_h)\Pi_n.
\]
The generator on the right of this gap calculation satisfies
\(\sup A_o\le n\), and on the left \(\inf A_+\ge M+1\).
The inverse squared difference on a bounded cross block \(Y\)
is the norm-convergent integral
\[
    \mathcal L^{-2}Y
      =\int_0^\infty t\,e^{-t(A_+-n)}Y e^{t(A_o-n)}\,dt.
\]
It has norm at most \(g_0^{-2}\), with the weights already
included in the two spectral Hilbert spaces. The negative
fast frequencies give the same estimate using \(-A\).
Therefore
\[
 \|(I-\Pi_M)L_h w\|_{H^1_f}
            \le Cg_0^{-2}\|w\|_{L^2_o}
 \quad\text{for ordinary trial }w .
\]
The metric projection satisfies the same estimate for \(Q_M^a L_h w\)
using its best-approximation property and uniform equivalence.

The fast contribution to the Schur right-hand side is bounded
by \(Cg_0^{-2}\|w\|_2\|F_f\|_{H^1}\).
The Schur *mass difference* restricted to two ordinary trial
vectors has \(L^2\) operator norm at most \(Cg_0^{-4}\).
For a general ordinary source \(F_o\) only one lift lies in
the ordinary band, giving the bound \(Cg_0^{-2}\|w\|_2\|F_o\|_2\)
for that mass difference. This distinction matters for estimating
the full projected rate.

Let \(u_n\) be the \(s_\infty\)-orthogonal projection of the
actual \(F_o\) onto the ordinary trial space. The finite ordinary
rate obeys
\[
 s_{n,M}(w,v_o-u_n)
  =a_{ff}(Q_M^a L_h w,\,
               Q_M^a[F_f+L_h(F_o-u_n)]) .
\]
Use the uniform positive Schur mass and
\(\|u_n\|_2\le C\|F_o\|_2\).
Ordinary Bernstein on the supported coefficients, with the
finite partners added, gives
\[
 \|v_o-u_n\|_{H^2_o}
    \le C(1+n^2)g_0^{-2}
         \big(\|F_f\|_{H^1_f}+\|F_o\|_{L^2_o}\big).
\]
With \(M\ge2n\) this is uniform on the supplied strong chart.
For \(M=\max(2n,n^2)\) it even tends to zero at a fixed strong
bound. The exact rates retain the omitted fast tail and its
effects in the Schur test, without requiring that tail to
be small in its own \(H^1\) norm. In particular the two
moving terms from the equal-band correction are not part of
this separated-band estimate.

## Reduction of the remaining ordinary estimate

Use \(S_\infty\) for the \(L^2\) Riesz operator of \(s_\infty\).
Its first two spatial commutators are bounded as above.
Uniform positivity gives a uniformly bounded \(H^1\) ordinary
projection: differentiate the compressed equation for \(u_n\)
once, using that \(D\) commutes with the ordinary band in its
parameter coordinates. The resulting right-hand side is
\(\Pi_n[S_\infty D F_o+[D,S_\infty](F_o-u_n)]\).
Thus if \(F_o\in H^1\), then
\(\|u_n\|_{H^1}\le C\|F_o\|_{H^1}\).
For the order-two energy test with ordinary state \(o_n\),
orthogonality with \(D^4 o_n\) gives the exact difference
\[
 s_\infty(D^2o_n,D^2(u_n-F_o))
 =\langle D^2o_n,[S_\infty,D^2](u_n-F_o)\rangle .
\]
This is bounded by \(C\|o_n\|_{H^2}\|F_o\|_{H^1}\);
the commutator uses at most one derivative of its input.
So the Fourier compression itself need not consume a further
ordinary derivative. What remains is to identify the actual
principal ordinary and corrected-density transport in the fixed
nonlinear chart with the principal form of \(S_\infty\), and to
bound its lower-order remainders and drift. Those are necessary
for the principal energy integration by parts and for closing
the strong neighborhood. This report makes no assumption that
the Schur metric is equal to the original ordinary Ward metric.

The [frozen specification](RES001_RTAU_BUFFERED_FAST_PROJECTION_V1_SPEC_2026-11-30.md),
[Schur identity calculation](../../../Analysis/MasterTests/outputs/rtau_buffered_fast_projection_v1_20261130/receipt.json)
and [separated gap audit](../../../Analysis/MasterTests/outputs/rtau_buffered_fast_projection_audit_v1_20261130/receipt.json)
passed 5/5 and 4/4 with 903 and 905 pins. Both replayed exactly.
The checks include the nonzero difference of metric and Fourier
projections and the square of the omitted lift in the finite
Schur mass. The norm estimates follow from the analytic gap
and form calculations above.

Next derive the actual ordinary principal energy in the full-fast
Schur metric and bound the original corrected-density source and
ordinary flux commutators there. Uniform nonlinear lifespan,
consistency and physical interval residence remain open.
