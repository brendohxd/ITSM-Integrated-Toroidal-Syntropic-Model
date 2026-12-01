# A09.2 mixed energy for the core with full reciprocal divergence

29 November 2026. A09.2. In force-potential coordinates the
full reciprocal divergence fits the mixed ordinary-\(L^2\),
fast-\(H^1\) energy. Both registered spatial cross blocks,
the physical and force advection and the exact local
density-to-clock forcing are included. The first periodic
change in these coordinates has whole-prepared-root norm
below \(0.201\) for its cross coefficient. A conditional
energy inequality follows for this coupled core on a
supplied stronger background. The full constraint-induced
remainder and a persisting physical background remain open.

The [contract](RES001_RTAU_RECIPROCAL_MIXED_CORE_V1_SPEC_2026-11-29.md)
continues the
[second periodic change](RES001_RTAU_MIXED_SECOND_NORMAL_FORM_V1_REPORT_2026-11-29.md).

## Conjugate the full reciprocal divergence

Let \(v=\sqrt{\det h}\), \(V_\Delta=v\kappa\), \(\kappa=h^{zz}\),
\(P_\Delta=-D(V_\Delta D)\), \(g=bNv\), \(j=bN\) and \(a=a_\phi\)
in this report. Here \(b\) in \(g,j\) is the action regulator
coefficient. Write \(b_{\rm adv}=S^z-v_\phi\) for the scalar
advection speed. In the original canonical force pair
\((Z,\xi)\) the reciprocal terms are
\((v^{-1}P_\Delta(a\xi),-P_\Delta(jZ))\), including both
zeroth-order terms obtained by expanding the divergence.
Use instead \(X=jZ,\ Y=a\xi\), with \(J=\operatorname{diag}(j,a)\).
The exact reciprocal and common fast advection rows in these
variables are

\[
\begin{aligned}
 X_t&=(j/v)P_\Delta Y+b_{\rm adv}DX
              +[(\partial_t-b_{\rm adv}D)j/j]X,\\
 Y_t&=-a P_\Delta X+b_{\rm adv}DY
              +[(\partial_t-b_{\rm adv}D)a/a]Y .
\end{aligned}
\]

This is an exact multiplication similarity with the time
derivative of the multiplier included. No derivative of the
temporal mass occurs inside a differentiated argument of
the reciprocal operator. Its local second- and first-order
matrices in the established \(-A D^2-iB D\) convention are

\[
 \widehat A_f=V_\Delta C_\Delta,\quad
 \widehat B_f=-i\big[(D V_\Delta)C_\Delta+v_\phi I\big],
 \quad C_\Delta=
 \begin{pmatrix}0&j/v\\-a&0\end{pmatrix},
\]

with the original common \(S^zD\) restored separately.
The fully reciprocal divergence is exactly the diagonal
second- and first-order expression after this change.

For the registered spatial cross blocks \(-iB_{of}D,-i B_{fo}D\),
the new first-order coefficients are
\(\widehat B_{of}=B_{of}J^{-1}\) and
\(\widehat B_{fo}=J B_{fo}\). The additional forward local term
is \(-iB_{of}D(J^{-1})\) and is retained. It sends the fast
\(H^1\) input into ordinary \(L^2\). The two scalar normalization
rates shown above are \(H^1\) multipliers on the fast input under
the stronger supplied background. The local term from using
density divergence \(D(b_{\rm adv}\xi)\) rather than scalar
advection is \((Db_{\rm adv})\xi\) and is also \(H^1\).

The original compensated clock current contains
\(-\beta M\,\delta\Sigma\), \(M=Nv\), and the density chart has
\(\delta\Sigma=w+\) the prescribed clock primitive and gradient
corrections. Thus the direct local \(w\)-to-clock source, with
its original sign, is \(W_{fo}w=(0,-a\beta M\,w)\) in the
potential coordinates. This is the direct density column
of the exact Euler source. The other terms of \(\delta\Sigma\)
and the constraint-induced sources belong to the full
remainder and have not been set to zero.

## Prepared inverse and removal of local reverse terms

At a fixed point let the first normal-form coefficient be
\(C\), with \(B+[C,A]=B_d\) in the original published convention.
For the two potentials the new cross coefficient
\(\widehat C=\operatorname{diag}(I,J) C\operatorname{diag}(I,J^{-1})\)
solves the corresponding symbol equation. The diagonal first-order
block's new coefficient does not enter \([\widehat C,\widehat A]\).
The whole-root stored interval matrix has nonzero cross entries
only in the clock-momentum row and column. The binary enclosures
therefore give

\[
 \|\widehat C\|_\infty
 \le\max(\|C_{of}\|_\infty/\inf a,\ \sup a\,\|C_{fo}\|_\infty)
 <0.201 .
\]

The primary calculation uses exact rational upper bounds on
the squared row and column norms. The separate calculation
instead uses the raw cross block bounds \(\|B_{fo}\|/\inf\kappa\)
and \(\|B_{of}\|/\inf(da)\), \(d=g\kappa\). They give the same
strict threshold. In the original periodic coordinate
\(\widehat T_1=I+iP\widehat C\), \(P=D^{-1}(1-M_{\rm per})\),
with \(M_{\rm per}\) the normalized periodic mean.
Its inverse \(L^2\) norm is below \(1.252\) on the prepared
root. For later use the inequality \(\|\widehat C\|_\infty<1\)
must hold on the supplied background. No initial constant
is extended to future time without that input.

The coefficient bounds of the preceding periodic proof hold
in the potential chart. On the stronger supplied background
\(J,J^{-1},\widehat C,\widehat A_f\) and the spatial cross
coefficients are \(H^2\). \(V_\Delta\in H^3\) gives
\(\widehat B_f\in H^2\); the proof only requires \(H^1\).
The normalization rates and \(\dot{\widehat C}\) are \(H^1\);
the first order coefficient rates \(\dot{\widehat B}_f\)
are at least \(L^2\). The spatial composition analysis
therefore leaves only the reverse local term
\(\widehat L_{fo}=i\widehat A_fD\widehat C_{fo}
 +\widehat C_{fo}B_o-\widehat B_f\widehat C_{fo}\).

The local normalization, extra forward term and local density
column together are a matrix multiplier \(W\in H^1\).
Conjugating a general such multiplier gives
\(\widehat T_1 W\widehat T_1^{-1}
 =W+[\widehat T_1,W]\widehat T_1^{-1}\).
Its commutator is \(i[P\widehat C,W]\), bounded \(L^2\to H^1\)
by the periodic primitive, the \(L^\infty\) coefficient norms
and \(H^1\) multiplication. This leaves only the reverse
multiplier \(W_{fo}\) in the mixed estimate. Take

\[
 \widehat K=-\widehat A_f^{-1}(\widehat L_{fo}+W_{fo}),
 \qquad \widehat T_2=I+P^2\widehat K .
\]

The second change is one-way and has exact inverse
\(I-P^2\widehat K\). The leading term in its commutator with
the fully reciprocal diagonal core is
\(\widehat A_f(1-M_{\rm per})\widehat K\).
The local part cancels both reverse multipliers, while
the accompanying mean term remains in the bounded remainder.
With \(\widehat K\in H^1,\ \dot{\widehat K}\in L^2\), the
time term \(\partial_t\widehat T_2\) is bounded
\(L^2_o\to H^1_f\) by \(P^2:L^1\to H^1\).
Both shift commutators are bounded by the existing exact
periodic formulas. The transformations preserve potential
coordinate means. Original physical means are evaluated by
the inverse maps with the original weights. They are never
substituted by unweighted potential means or deleted.

## Conditional energy inequality

Assume the supplied background stays on the positive force
Legendre and ordinary Ward energy branches and has the
regularities and inverse bounds above. Let \(\mathcal T\)
denote the potential multiplication followed by the two
periodic changes. In \(\widehat U=\mathcal T U\) the coupled
core is the diagonal ordinary and reciprocal system plus
a bounded remainder \(\mathcal R\) on
\(\mathcal X=L^2_o\oplus H^1_f\). The remainder includes the
two drift/shift commutators and the normalization terms.

Use the ordinary Ward energy \(H_o\) and fast potential graph
energy \(Q_g\):
\(E=\langle\widehat U_o,H_o\widehat U_o\rangle+Q_g(\widehat U_f)\).
Denote its mixed norm equivalence constants by \(c_E,C_E\).
The ordinary transport coefficient is \(A_o=-iB_o+S^zI\).
On the Ward branch \(H_oA_o\) is Hermitian and integration by
parts gives the coefficient rate \(\dot H_o-D(H_oA_o)\),
bounded on ordinary \(L^2\). The graph has the exact
reciprocal skew-adjoint cancellation. Its coefficient
drift with advection uses the Jacobian rates of the preceding
pullback proof, at fixed potential coordinates. In that
formula the physical-field factor \(\dot j/j\) is omitted
because the potential normalization is already in \(W\).
Thus, with \(K_o,K_g\) the respective diagonal rate bounds,
the energy of smooth solutions to this supplied-background
core with extra forcing \(f\) obeys

\[
 \frac{d E}{dt}
 \le \left[\max(K_o,K_g)+
            2\sqrt{C_E/c_E}\,\|\mathcal R\|_{\mathcal X}\right] E
        +2\sqrt{C_E E}\,\|\mathcal T f\|_{\mathcal X}.
\]

This inequality is an actual estimate for the stated core
with the full reciprocal generator and local density forcing.
The force and geometry do not become stationary when
changing coordinates. Applying it to the full action still
requires control of \(f\), the lower constraint, Green and
gauge contributions and the evolving compatible domain.
A particular next term is the auxiliary commutator
\([v^{-1}P_\Delta,b_{\rm adv}D]\chi\) with the reconstructed
clock \(\chi\). Its coefficient contains \(D^2b_{\rm adv}\)
and needs cancellation or a separate bound to act in fast
\(H^1\) at the current background orders. Full existence,
finite-time stability and physical clearance remain open.

The exact equations and whole-root bound pass 8/8.
The separate potential-graph, periodic-mean and whole-root
checks pass 6/6. R-tau UNADOPTED. Review DEFERRED.
physics_pass=false. gate_effect=NONE.

- [Calculation receipt](../../../Analysis/MasterTests/outputs/rtau_reciprocal_mixed_core_v1_20261129/receipt.json)
- [Separate audit receipt](../../../Analysis/MasterTests/outputs/rtau_reciprocal_mixed_core_audit_v1_20261129/receipt.json)
