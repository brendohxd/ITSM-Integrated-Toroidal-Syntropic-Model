# A09.2 higher-order variation of the reciprocal geometry

30 November 2026. A common half-weight removes the first fast
derivative due solely to varying the spatial stiffness in the
reciprocal pair. The actual clock Legendre coefficient and the
remaining geometric and ordinary sources are retained. The result
identifies a component of the higher-order calculation on the
unchanged action.

## A third derivative cannot be obtained from the old spatial tail

The frequency split used for the \(L^2_o\oplus H^1_f\) estimate
does not bound the same spatial remainder in
\(H^2_o\oplus H^3_f\). For example take the coefficient
\(K_k=k^{-2}\sin(kz)\) and fixed ordinary input \(o=\cos z\).
The \(H^2\) norms of both inputs are bounded independently of \(k\).
The cut at the ordinary input's first band discards the whole
coefficient. The retained spatial remainder has frequencies
\(k-1,k+1\) and its \(H^3\) norm grows at least linearly in \(k\).
This tests the claimed operator-space implication. It is a
functional fixture with no assertion that it is a full physical
perturbation.

The exact second force row contains a multiplier with this
coefficient regularity, through \(DZ\in H^2\). At higher order
the full matching metric variation of the reciprocal pair must
be considered before estimating it as a separate clock source.

## Exact common half-weight

Write \(\mathcal A=C P_V\) in the existing reciprocal potential
chart, with \(P_V=-D(VD)\), \(V=v h^{zz}\),
\[
 C=\begin{pmatrix}0&j/v\\-a_\phi&0\end{pmatrix},\quad
 j=b_{\rm reg}N,\quad v=\sqrt{\det h}.
\]
Let \(n=\delta V/V\). The actual first differential of the
reciprocal operator is
\[
 \delta\mathcal A=(\delta C+nC)P_V-CV(Dn)D
 =(\delta C+nC)P_V+[\mathcal A,n/2]
       +\tfrac12 C\,D(V Dn).
\]
The last term is a multiplication operator. Both rows are
required for the common scalar commutator. There is also an
exact finite identity for a log stiffness change \(n\), with
\(V_n=V e^n\) and the resulting reciprocal matrix \(C_n\):
\[
 e^{n/2} C_nP_{V_n} e^{-n/2}
   =e^n C_n\left[P_V+\tfrac12 D(V Dn)
                                  +\tfrac14 V(Dn)^2\right].
\]
The audit evaluates this identity directly with a nonconstant
periodic coefficient. The scalar multiplication is invertible
on its positive domain. The original means and constraints
are evaluated with its inverse and the original weights.

For the reciprocal and common-advection part written
\(U_t=\mathcal A U+b_{\rm adv}DU+F\), define the compensated
tangent \(U_g=\delta U+nU/2\). Its exact equation is
\[
 \begin{aligned}
 (\partial_t-b_{\rm adv}D-\mathcal A)U_g={}&
  (\delta C+nC)P_V U
  +\tfrac12 C D(V Dn)U
  +\tfrac12(\partial_t-b_{\rm adv}D)n\,U\\
 &+\delta b_{\rm adv} D U+\delta F+nF/2 .
 \end{aligned}
\]
Here \(F\) denotes the remaining full generator terms, including
any difference from the common scalar advection in the two
rows. In a finite comparison the transformation carries the
analogous material derivative of \(n/2\). No metric rate,
transport variation, or regulator source is deleted.

For a pure transverse volume variation with \(j\) held fixed
and with the force mass changing by just the inverse volume,
\(\delta C+nC=0\). The geometric first derivative is then
handled by the half-weight with only the displayed multiplication
terms left in this reciprocal component. For the high-fast
channel with these coefficients restricted to low frequencies
relative to the fast input, the multiplication terms map
\(H^3_f\) into \(H^3_f\). Indeed their \(H^1\) coefficient norm
controls the sum of their Fourier amplitudes, and the
low-coefficient products preserve comparable output bands.
Under the stronger supplied orders \(V,n\in H^3\) and
\((\partial_t-b_{\rm adv}D)n\in H^1\), both coefficients have
that bound. This statement leaves the coefficient-high
products and the other generator terms in the coupled problem.

## Actual transverse Legendre remainder on the prepared branch

At the conformal prepared event take the transverse trace
\(\delta h_{xx}=\delta h_{yy}=a^2 f\), with the lapse field,
\(p,s\), and frame components fixed. Then
\(\delta v/v=\delta V/V=f\), \(\delta h^{zz}=0\), and the
\(j/v\) entry is a pure inverse-volume variation. The
clock coefficient is \(a_\phi=N/(vF_{pp})\), so
\[
 \frac{\delta a_\phi}{a_\phi}+f
   =-\frac{F_{pp,\gamma}}{F_{pp}}\,
     \frac{a^2[(V^x)^2+(V^y)^2]}{2\gamma}\,f .
\]
This follows from the full force \(F\) under metric variation
at fixed contravariant frame variables. The formula retains
the transverse frame components and the full positive-\(Y\)
branch. The calculation evaluates the displayed coefficient
on all 16 prepared root cells and bounds its absolute value
relative to \(f\) below \(0.0001\).
The result supplies a small prepared coefficient bound,
with no claim that the coefficient vanishes exactly or
that a small nonzero second-order term is already bounded in
the higher energy. The longitudinal metric, lapse and other
ordinary directions still contribute their own
\(\delta C+nC\) terms.

## Verification and remaining coupled problem

The [exact differential and force coefficient calculation](../../../Analysis/MasterTests/outputs/rtau_higher_geometry_half_weight_v1_20261130/receipt.json)
and [independent finite identity and higher-norm audit](../../../Analysis/MasterTests/outputs/rtau_higher_geometry_half_weight_audit_v1_20261130/receipt.json)
each passed 4/4 and replayed byte for byte.

Next incorporate the remaining reciprocal matrix variation
and \(\delta b_{\rm adv}\) terms into the actual higher-order
coupled energy. The high-ordinary forcing, nonlinear domain
and a finite physical interval remain open. Review DEFERRED.
physics_pass=false, gate_effect=NONE.
