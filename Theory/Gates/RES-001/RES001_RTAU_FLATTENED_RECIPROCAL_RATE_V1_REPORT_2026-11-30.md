# A09.2 flattened reciprocal operator and moving clock speed

30 November 2026. A common periodic coordinate and positive
matrix normalization put the reciprocal pair's leading coefficient
in constant spatial form while retaining its global speed. The
moving-coordinate advection and its diagonal rate are now explicit.
The actual prepared force supplies a nonzero quartic contribution
to the coordinate velocity.

## Full reciprocal matrix and constant spatial speed

Use \(U=(X,Y)\) in the reciprocal potential chart, \(\mathcal A=C P_V\),
\(P_V=-D(V D)\), \(V=v h^{zz}\), and
\[
 C=\begin{pmatrix}0&r\\-s&0\end{pmatrix},\quad
 r=j/v,\quad s=a_\phi,\quad
 \mathbb J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
Put
\[
 c=V\sqrt{rs},\qquad
 L=\langle c^{-1/2}\rangle^{-1},\qquad
 J=D x=L c^{-1/2}.
\]
The integration constant of \(x\) retains the choice of periodic
origin. Since \(\langle J\rangle=1\), \(x\) is degree one.
Both directions of the reciprocal pair use the same coordinate.
Define
\[
 R=\sqrt J\,\operatorname{diag}(\sqrt r,\sqrt s),\qquad
 U(z)=R(z)\,W(x(z)).
\]
This is an isometry from the weighted canonical \(L^2\) space
with weight \(\operatorname{diag}(1/r,1/s)\) to ordinary \(L^2_x\).
The leading reciprocal coefficient in \(x\) is
\(-cJ^2\mathbb J=-L^2\mathbb J\), carrying the time-dependent
global speed.

Direct differentiation of the full divergence gives
\[
 R^{-1}\mathcal A(RW(x))=
 -L^2\mathbb J\,W_{xx}+B W_x+K W,
\]
\[
 B=-\frac{cJ}{2}\mathbb J
       \operatorname{diag}(1,-1)D\log(r/s),\qquad
 K=-R^{-1}C D(V D R) .
\]
All coefficients on the right are evaluated in \(x\) through the
inverse coordinate. The scalar part of the first-derivative
coefficient cancels using \(D(cJ^2)=0\). The remaining \(B\)
is symmetric and \(K+K^\mathsf T=D_x B\). The latter identity
also follows from the weighted isometry of the original skew
operator. This preserves the full lower-order reciprocal term.

The origin and degree-one condition prevent discarding the
spatially constant speed variation. For a coefficient variation
\(\gamma=\delta c/c\),
\[
  \delta\log(L^2)=
    \frac{\langle c^{-1/2}\gamma\rangle}{\langle c^{-1/2}\rangle},
 \qquad
 \delta J/J=\tfrac12[\delta\log(L^2)-\gamma].
\]
The same formula controls time differentiation. The retained
mean changes the skew global dispersion coefficient.

## Moving advection and the actual proper clock dependence

With raw common advection \(b_{\rm adv}D\), the moving equations
have the scalar transport
\(\widetilde b=b_{\rm adv}J-x_t\) and diagonal multiplier
\(R^{-1}(b_{\rm adv}D R-R_t)\). Writing the advective term
in skew form gives the exact identity
\[
 R^{-1}(b_{\rm adv}D R-R_t)-\tfrac12 D_x\widetilde b\,I
 =-\tfrac12 D b_{\rm adv}\,I+
 \tfrac12\operatorname{diag}\big(
  (b_{\rm adv}D-\partial_t)\log r,\ 
  (b_{\rm adv}D-\partial_t)\log s\big).
\]
This cancels the diagonal rate of the coordinate Jacobian
against the advective divergence. The physical coefficient
rates remain. The chart and weight inverse recover the
original means and constraints.

Using \(j=b_{\rm reg}N\) and \(a_\phi=N/(vF_{pp})\), the
actual speed is
\[
 c=N h^{zz}\sqrt{b_{\rm reg}/F_{pp}},\qquad
 \partial_p\log c=-F_{ppp}/(2F_{pp}) .
\]
The full norm-cubed force contributes \(F_{ppp}\)
on the positive branch. With \(Y\) the rest-gradient square
and \(A\) the force coupling in \(F\), its exact formula is
\(-3A Y_p(6Y Y_{pp}-Y_p^2)/(8Y^{3/2})\).
This uses \(Y_{ppp}=0\) with the ordinary geometry and clock
gradient held fixed.

The original clock current gives
\(\pi_t=dD^2 Z+\) lower derivative terms and
\(\pi=vF_p\). At the balanced supplied orders, with
the other background rates as in the prior graph result,
the remainder in \(p_t=(d/(vF_{pp}))D^2 Z+\) remainder is \(H^2\).
The ordinary Legendre rates and \(D\psi_t\) give \(H^2\) terms,
and the other canonical flux pieces have one derivative
of \(H^3\) fields. Hence with
\(\Gamma=-F_{ppp}d/(2vF_{pp}^2)\)
the \(\log c\) rate is \(\Gamma D^2 Z\) plus an \(H^2\)
remainder. The normalized coordinate obeys
\[
 x_t=-\tfrac12 J\Gamma\,DZ+\text{an }H^3\text{ remainder}
\]
under those hypotheses. This follows by integrating the
\(J_t\) equation once, with the coefficient-gradient term
and the periodic origin carried separately. The clock
correction in \(x_t\) is therefore one derivative of the
background auxiliary variable. The pure Jacobian part of
the local diagonal drift cancels as above, while the force
mass rate in \(\log s\) still contains \(2\Gamma D^2Z\).
This test identifies the two connected transport and
coefficient-rate terms that must be estimated together.

On all 16 prepared root cells \(|\partial_p\log c|<0.01\).
The interval coefficient of \(J DZ\) in \(x_t\),
\(-\Gamma/2\), is separated from zero in six cells.
This is an actual coefficient check. It does not amount
to a high-mode construction on the nonlinear compatible
domain or a claim of a physical instability.

## Verification and next dependency

The [whole-root calculation](../../../Analysis/MasterTests/outputs/rtau_flattened_reciprocal_rate_v1_20261130/receipt.json)
passed 5/5 and the [separate periodic audit V2](../../../Analysis/MasterTests/outputs/rtau_flattened_reciprocal_rate_audit_v2_20261130/receipt.json)
passed 6/6. Both replayed byte for byte. The audit evaluates
both transformed rows, the local skew partner and the
nonzero coordinate velocity with its diagonal cancellation.

Next derive a balanced higher-order energy that treats the
actual clock-mass rate and the moving advection together,
alongside the ordinary and metric sources. The constant
spatial principal form leaves those coupled terms present.
Actual stronger-background persistence and the physical
interval remain open. Review DEFERRED. physics_pass=false,
gate_effect=NONE.
