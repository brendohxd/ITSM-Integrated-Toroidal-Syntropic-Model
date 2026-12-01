# A09.2 second periodic normal form in the mixed energy space

29 November 2026. A second, exactly invertible periodic
transformation removes the ordinary-to-fast multiplication
remainder of the registered principal operator. The resulting
principal composition, both transformation-rate terms and the
physical-shift commutators are bounded with ordinary perturbations
in \(L^2\) and fast perturbations in \(H^1\), on a supplied
stronger background with the stated coefficient structure. A
separate pullback includes fast scalar advection in the graph
energy and retains the Jacobian. Full constrained lower-order
terms and background persistence remain open.

The [contract](RES001_RTAU_MIXED_SECOND_NORMAL_FORM_V1_SPEC_2026-11-29.md)
extends the
[registered first composition](RES001_RTAU_PERIODIC_PRINCIPAL_COMPOSITION_V2_REPORT_2026-11-04.md)
and the
[stronger-background graph estimate](RES001_RTAU_LOCAL_ENERGY_AND_BACKGROUND_V1_REPORT_2026-11-29.md).

## Remove the reverse multiplication remainder

Use the original normalized circle, derivative \(D\), mean \(M\)
and primitive \(P=D^{-1}(1-M)\). Let \(A=\operatorname{diag}(0,A_f)\),
where \(A_f\) is the actual invertible fast principal block. In the
registered convention,
\(G=-AD^2-iBD\), \(G_d=-AD^2-iB_dD\), \(B_d=\operatorname{diag}(B_o,B_f)\).
The first change is \(T_1=I+iPC\), \(C\) off block diagonal
and \(B+[C,A]=B_d\). Its exact composition is

\[
\begin{aligned}
 T_1G-G_dT_1={}&R_{\mathrm{pre}},\\
 R_{\mathrm{pre}}={}&L-2iM(DF)-iP(D^2F)-M(H)-P(DH)+B_dM(C),\\
 F={}&CA,\qquad H=CB,\qquad
 L=iDF+iA\,DC+H-B_dC .
\end{aligned}
\]

Operator products with \(M\) or \(P\) act on the coefficient times
the input. The reverse ordinary-to-fast block of \(L\) is exactly

\[
 L_{fo}=iA_f DC_{fo}+C_{fo} B_o-B_f C_{fo}.
\]

The term \(DF\) has only a fast-to-ordinary block. Multiplication
by \(L_{fo}\) sends an ordinary \(L^2\) input to fast \(L^2\).
The first normal form's mixed derivative domains do not upgrade
this to a fast \(H^1\) energy remainder.

Set \(\mathcal X=L^2_o\oplus H^1_f\), \(R=R_{\mathrm{pre}}T_1^{-1}\).
Assume \(A_f,C,B_o,B_{of},B_{fo}\) are \(H^2\),
\(B_f\in H^1\) and \(A_f^{-1}\) is uniformly bounded. These are
the spatial orders of the registered algebra on a supplied
background with \(q\in H^3\), \(p\in H^2\) and \(Z\in H^3\),
when the existing local matrix formulas and their inverse
branches hold. The clock-gradient and force Legendre coefficients
are \(H^2\). The single derivative in \(B_f\) reduces its order
to \(H^1\). This assumption does not identify the full
nonconformal physical generator with this registered principal
expression. It also does not transfer the prepared Neumann
margin to later times without a coefficient bound.

Here \(C_\infty=\|C\|_\infty<1\) is a sufficient first-inverse
condition. The identity \(T_1^{-1}=I-iPC T_1^{-1}\) gives
\(\|T_1^{-1}\|_{\mathcal X}\le 1+\sqrt2 C_\infty/(1-C_\infty)\).
For \(R_{\mathrm{pre}}\), \(D^2F\in L^2\) has only the ordinary
output and fast input, and \(DH\in L^2\) for fast inputs and
is bounded for ordinary inputs. To see the latter, use
\(H_{oo}=C_{of} B_{fo}\), \(H_{fo}=C_{fo} B_o\),
\(H_{ff}=C_{fo}B_{of}\) in \(H^2\), while
\(H_{of}=C_{of}B_f\in H^1\). Thus all mean and primitive
terms are bounded on \(\mathcal X\), and the local terms have
the same property except for \(L_{fo}\). In particular
\(P:L^1\to L^2\) has norm at most \(\pi/\sqrt3\), so all of
\(R_{\mathrm{pre}}\) is bounded on \(L^2\). On the full \(H^1\)
space it is also bounded by multiplication and the periodic
primitive estimate. Consequently

\[
 R-L_{fo}=(R_{\mathrm{pre}}-L_{fo})
              -iR_{\mathrm{pre}}PC T_1^{-1}
\]

is bounded on \(\mathcal X\); here and below a block is
embedded by zeros in the full matrix. These estimates keep the
mean operations in the same order as the original composition.

Set \(K=-A_f^{-1}L_{fo}\), embedded as an ordinary-to-fast
block. Define \(T_2=I+P^2K\). Its inverse is exactly
\(I-P^2K\) because \((P^2K)^2=0\). Both changes preserve
the original component means and are invertible without
removing a periodic mode. Compatibility and charge conditions
are transported by the maps and must still be imposed on
the physical inputs. The new commutator in the reverse block is

\[
\begin{aligned}
 [T_2,G_d]_{fo}
   ={}&-L_{fo}-A_fM(K)+iB_fPK\\
      &-iP(KB_o)+iP^2 D(KB_o).
\end{aligned}
\]

This uses \(D^2P^2=I-M\) and \(P^2 J D=P J-P^2 DJ\)
for any multiplier \(J\). The rank term \(-A_fM(K)\)
is necessary even when the input has specified means.
Every term after \(-L_{fo}\) maps ordinary \(L^2\) into
fast \(H^1\). For the last term use
\((KB_o)_z\in L^2\) and
\(\|P^2\|_{L^1\to H^1}\le (2\sum_{n\ge1}(n^{-4}+n^{-2}))^{1/2}<5/2\).
No \(L^\infty\) bound on \(DK\) is used. In particular,
with \(U=\sqrt2\) and \(C_e\) the circle \(H^1\) embedding constant,
\(\|[T_2,G_d]+L_{fo}\|_{\mathcal X}\) is bounded by

\[
 \|A_f\|_{H^1}\|K\|_\infty+
 U(\|B_f\|_\infty+C_e\|DB_f\|_2)\|K\|_\infty
 +U\|KB_o\|_\infty+\tfrac52\|D(KB_o)\|_2 .
\]

The resulting diagonal principal operator plus bounded remainder
is

\[
 T_2(G_d+R)T_2^{-1}
 =G_d+\big[(R-L_{fo})+([T_2,G_d]+L_{fo})+P^2KR\big]T_2^{-1}.
\]

For example the last composition is bounded by
\(U\|K\|_\infty\|R\|_{2\to2}\), and
\(\|T_2^{\pm1}\|_{\mathcal X}\le1+U\|K\|_\infty\).
The bound applies to the actual coefficient ordering and keeps
both coupled directions. It says nothing about the size of
the remaining full-action terms.

## Time and shift derivatives

The stronger supplied background gives \(\dot q\in H^2\),
\(D\dot\psi,\dot \Pi_\psi\in H^1\) from the material shift,
clock Euler and Legendre chains. The published generic
[cross formulas](RES001_RTAU_NORMAL_FORM_TIME_DRIFT_V1_REPORT_2026-11-14.md)
then give \(\dot C,\dot A_f,\dot B_o\in H^1\) and
\(\dot B_f\in L^2\) by differentiating the same local matrices.
This suffices for \(\dot K\in L^2\), including \(D\dot C_{fo}\)
and the inverse derivative of \(A_f\). In the fixed original
chart these give

\[
 \|\dot T_1\|_{\mathcal X}\le U\|\dot C\|_\infty,\qquad
 \|\dot T_2 T_2^{-1}\|_{\mathcal X}\le\tfrac52\|\dot K\|_2 .
\]

The two directions of the time-dependent conjugation are
therefore bounded on \(\mathcal X\). This improved estimate uses
the extra spatial primitive, with products of two \(L^2\) inputs
allowed inside \(P^2\).

For the original common shift \(S=S^z\), the first commutator
is the exact published expression
\(i[S M(C)-M(SC)-P(D(SC))]\). It is bounded on \(\mathcal X\)
by \((\|S\|_{H^1}+\|S\|_\infty)\|C\|_\infty
+U\|D(SC)\|_\infty\). The second commutator is

\[
 [T_2,SD]=P(SK)-P^2 D(SK)-SPK .
\]

Its reverse block is bounded by
\(U\|SK\|_\infty+\tfrac52\|D(SK)\|_2+
U(\|S\|_\infty+C_e\|DS\|_2)\|K\|_\infty\).
The actual periodic reconstruction supplies \(S\in H^3\)
on the stronger supplied background, with its harmonic part kept.
Conjugation uses both commutators in their original order and
does not replace the shift by a truncated coefficient.

## Scalar advection in the fast graph estimate

In the raw reciprocal fast block add the scalar advection
\(b_{\rm adv}D\), with \(b_{\rm adv}=S^z-v_\phi\) when the
force propagation drift is included. The positive Legendre
branch on the stronger supplied background gives
\(b_{\rm adv}\in H^2\). The density divergence form
\(D(b_{\rm adv}\xi)\) differs from scalar advection by a
bounded \(H^1\) multiplier \(Db_{\rm adv}\).

For a smooth transport pullback let \(z=\Phi(t,y)\),
\(\Phi_t=-b_{\rm adv}(\Phi)\), and \(J=D_y\Phi>0\).
At each time \(D_z=J^{-1}D_y\) and the volume element is
\(J\,dy\). The two fixed-domain graph norms of the previous
estimate, in the potential variable \(p=j F_i\), have
pulled-back coefficients

\[
 m_*=\widetilde m/\sqrt J,\quad
 o_*=\widetilde o/\sqrt J,\quad
 V_*=\widetilde V_\Delta/J,\quad j_*=\widetilde j .
\]

Tildes are composition with \(\Phi\). For example the high
graph term uses \(o_*[-D_y(V_*D_y)]\), since its two factors
of measure/derivative give \(J^{1/2}J^{-1}\). The map is
an exact change of variables of both graph norms. It keeps
the constant potentials and the original measure with \(J\).
At the time of taking the derivative choose \(\Phi\) to be
the identity. Writing \(\mathscr D_t=\partial_t-b_{\rm adv}D\)
and using \(J_t=-Db_{\rm adv}\) gives

\[
\begin{aligned}
 \dot m_*/m_*&=\mathscr D_t\log m+\tfrac12 Db_{\rm adv},&
 \dot o_*/o_*&=\mathscr D_t\log o+\tfrac12 Db_{\rm adv},\\
 \dot V_*&=\mathscr D_tV_\Delta+(Db_{\rm adv})V_\Delta,&
 \dot j_*/j_*&=\mathscr D_t\log j .
\end{aligned}
\]

Using these rates in the previous graph inequality includes
transport exactly. All are bounded at the required orders by
the \(H^2\) advection speed and the stronger supplied background
estimates. The instantaneous reciprocal energy cancellation is
unchanged by the pullback. This is an a priori raw fast
estimate, with any extra \(H^1\) source still to be supplied.

## Boundary of the result

The principal composition is now bounded in the stated mixed
norm. For the full reduced evolution one must still derive
the ordinary and fast sources, including the zeroth-order
pieces of the fully reciprocal divergence and their commutators
with both changes. As one specific test, moving the raw
zeroth-order coefficient \(-(\kappa D^2a_\phi+\ell D a_\phi)\)
into the diagonal graph generator creates new commutators
with the first cross map. \(a_\phi\in H^2\) alone does not
make that coefficient an \(H^1\) multiplier. The exact
full-generator comparison and moving-domain estimates are
still required. No finite-time existence, constraint
preservation or stability claim follows.

The exact block and pullback tests pass 7/7. A separate finite
Laurent control with nonconstant coefficients and nonzero
means passes 6/6. R-tau UNADOPTED. Review DEFERRED.
physics_pass=false. gate_effect=NONE.

- [Calculation receipt](../../../Analysis/MasterTests/outputs/rtau_mixed_second_normal_form_v1_20261129/receipt.json)
- [Separate audit receipt](../../../Analysis/MasterTests/outputs/rtau_mixed_second_normal_form_audit_v1_20261129/receipt.json)
