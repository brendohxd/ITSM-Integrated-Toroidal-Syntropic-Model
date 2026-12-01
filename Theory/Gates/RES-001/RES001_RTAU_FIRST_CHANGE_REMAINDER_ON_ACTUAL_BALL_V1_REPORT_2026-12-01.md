# A09.2 full principal remainder of the first periodic change

1 December 2026. Both periodic changes now have a combined numerical
bound for their principal commutators, canonical reverse multiplier and
isolated time terms on the certified compatible spatial ball. The
original reconstructed force and ordinary source terms still require
their own numerical bound in the same norm.

## Exact real composition and all means

Use the fixed adapted real derivative convention of the
[first-change owner](RES001_RTAU_FIRST_MIXED_CHANGE_NEIGHBORHOOD_V1_REPORT_2026-12-01.md).
Put \(D=\partial_x\), \(P=D^{-1}(I-M_0)\) with \(M_0\) the
coordinate mean, \(A=\operatorname{diag}(0,A_f)\), and
\(B=B_d+\mathcal D\). Here \(B_d\) includes the true shift and
reciprocal stiffness drift, \(\mathcal D\) has the two first-order
cross directions, and \(G_p=-A D^2+B D\) is the corresponding
principal differential operator. Let \(G_d=-A D^2+B_dD\) and
\(T_1=I+P\mathcal K\), where
\(\mathcal D+[A,\mathcal K]=0\).

For \(F=\mathcal K A\) and \(H=\mathcal K B\) the identities
\[
 P F D^2=F D-DF+2M_0(DF)+P(D^2F),\qquad
 P H D=H-M_0 H-P(DH)
\]
hold as operator identities on smooth periodic functions. Coefficient
derivatives here denote multiplication and \(M_0\) acts on the full
product to its right. These are the real-variable counterparts of the
[original periodic composition](RES001_RTAU_PERIODIC_PRINCIPAL_COMPOSITION_V2_REPORT_2026-11-04.md).
It follows that
\[
 \begin{split}
 T_1G_p-G_dT_1={}&DF+A D\mathcal K+H-B_d\mathcal K\\
        &-2M_0(DF)-P(D^2F)-M_0H-P(DH)+B_dM_0\mathcal K .
 \end{split}
\]
In particular the factor two in the second-order mean and the
\(B_dM_0\mathcal K\) term are retained. This identity uses the left
primitive in the fixed adapted coordinate. Original momentum, auxiliary
and charge means are still evaluated in their inherited weights on the
inverse variables.

## Mixed operator bound and extraction of the reverse row

Use \(\mathcal X=L^2_o\oplus H^1_f\). The only local term on
the right with an ordinary \(L^2\) input and a required fast \(H^1\)
output is
\[
 L_{fo}=(A D\mathcal K)_{fo}
                  +\mathcal K_{fo}(B_d)_{oo}-(B_d)_{ff}\mathcal K_{fo}.
\]
Indeed \(F\) is only ordinary-from-fast. The diagonal contributions
of \(\mathcal K\mathcal D\) are bounded in the mixed norm. All terms
with \(M_0\) are bounded, including the one multiplied by \(B_d\).
For \(P(D^2F)\) the \(L^2\) coefficient multiplies the \(H^1\) fast
input and has ordinary output. For \(P(DH)\) the \(H^1\) coefficient
multiplies an \(L^2\) input and the primitive gains one derivative.
These bounds use the entire products and require no restriction on
their Fourier output.

Write \(R_b\) for all terms of the principal identity other than
\(L_{fo}\). Add the canonical second force row's reverse multiplier
\(W\) from the [second-change owner](RES001_RTAU_SECOND_CHANGE_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md).
Denote all original reconstructed forcing outside these rows by \(R_0\).
On the mixed space
\[
 T_1^{-1}-I=-P\mathcal K T_1^{-1},\qquad
 \|(T_1^{-1}-I)u\|_{H^1_o\oplus H^1_f}\le \|u\|_{\mathcal X}.
\]
This follows from the measured uniform cap \(1/4\) on \(\mathcal K\),
\(\|P\|_{L^2\to H^1}<2\), and \(\|T_1^{-1}\|_{\mathcal X}<2\).
With \(W\) and \(L_{fo}\) carrying their full \(H^1\) coefficients,
the exact change gives \(G_d+L_{fo}+W\) plus
\[
 R_bT_1^{-1}
  +L_{fo}(T_1^{-1}-I)+[P\mathcal K,W]T_1^{-1}
  +(T_1)_tT_1^{-1}+T_1 R_0 T_1^{-1}.
\]
Both terms of the commutator with \(W\) map into fast \(H^1\)
where needed. In one order the primitive acts on its \(L^2\) output.
In the other order the multiplier acts on the \(H^1\) input supplied
by the primitive. The original multiplier at the unsmoothed input
stays in \(L_{fo}+W\), which is precisely the row handled by \(T_2\).

## Numerical majorants and composition with the second change

The [first-change owner](RES001_RTAU_FIRST_MIXED_CHANGE_NEIGHBORHOOD_V1_REPORT_2026-12-01.md)
gives \(\|\mathcal K\|_{H^2}<10^{150}\) and
\(\|(T_1)_t\|_{\mathcal X\to\mathcal X}<2\cdot10^{88}\).
For the remaining coefficients use the pointwise analytic
envelopes of the first and second changes on the \(10^{-61}\) disc.
For an envelope \(M\) and input \(H^2\) sum \(U\le10^4\), chain
and product estimates give the sufficient \(H^2\) cap
\(32 M(1+4U/r+32U^2/r^2)\). This counts the coefficient matrix
in Frobenius norm and keeps two derivatives of the fixed slot factors.
For \(A_f\) use \(M=32\) and for the material ordinary symbol
use \(M=10^{69}\). Include the original shift in the ordinary
symbol using its \(H^3\) cap 521. For the fast first-order
coefficient use \(B_f=(S^x+e)I-(DV/V)A_f\). The near-identity
metric and the \(H^3\) configuration place \(DV/V\) below \(10^4\)
in \(H^2\), by differentiating the determinant and reciprocal
and using the \(H^2\) product bound. The force advection \(e\)
has pointwise envelope four on the same disc. Sufficient \(H^2\)
caps for \(A_f,(B_d)_{oo},(B_d)_{ff}\) are therefore \(10^{140},
10^{206},10^{147}\). With the \(H^2\) product bound 16,
\(\mathcal D=-[A,\mathcal K]\) yields \(\|B\|_{H^2}<10^{296}\).

The same product bound gives \(\|F\|_{H^2}<10^{292}\),
\(\|H\|_{H^2}<10^{448}\), and
\(\|L_{fo}\|_{H^1}<10^{359}\). Use the second-change relation
\(L_{fo}+W=-A_f(K_s+K_r)\) at the ordinary-to-fast block
to bound \(W\), including its canonical and rough terms.
The calculation takes the full mean, first-derivative and
primitive terms of \(R_b\) with a factor 64 on the sum of the
three preceding operator majorants. For example
\(P:L^2\to H^1\) has norm below two,
\(\|g\|_\infty\le2\|g\|_{H^1}\), and \(B_d M_0\mathcal K\)
is bounded by the \(H^1\) norm of \(B_d\) times the
\(L^2\) multiplier norm of \(\mathcal K\).
The bounded reverse commutator costs at most
\(32\|W\|_{H^1}\) before applying the inverse.
Thus all displayed terms except \(T_1 R_0 T_1^{-1}\) are
bounded together by \(10^{452}\).

Composing with \(T_2^{\pm1}\) and including its isolated work
gives a combined known operator norm below \(10^{800}\).
The unestimated original source contributes at most
\(3\cdot10^{348}\|R_0\|\) in addition when it is a bounded
operator in the projected variables. An inhomogeneous finite-partner
source is transformed with the same forward maps. The known
relative energy rate is below \(10^{809}\) using the positive
diagonal energy norm bounds. These estimates are deliberately
coarse and supply no usable duration at the target time.

## Sufficient transported domain for the next evolution estimate

The smooth-data identity extends to the sufficient domain
\(T_1^{-1}(H^1_o\oplus H^3_f)\). Indeed \(T_1^{-1}u\in\mathcal X\)
and the ordinary equation of the inverse gives original ordinary
\(H^1\). The fast equation then gives original fast \(H^2\).
The combination \(f+P\mathcal K_{fo}o\) is \(H^3\). The
second derivatives in the original fast principal and reverse
first-order rows make sense as \(L^2\) quantities, and the
composition shows the needed cancellation in the mixed norm after
the isolated reverse row is treated. Imposing raw fast \(H^3\)
at this stage would restrict this sufficient domain. The audit
uses an exact Fourier series with ordinary tail \(n^{-2}\) and
raw fast tail proportional to \(n^{-3}\) whose transformed
fast part vanishes. The frequency-split \(T_2\) acts on this
domain via the same band estimates at \(H^1_o\) followed by
the two primitives and its triangular inverse. This statement
concerns the displayed spatial operators. The nonlinear physical
domain still requires the full constraint and evolution estimates.

## Evidence and remaining step

The [rational majorants](../../../Analysis/MasterTests/outputs/rtau_first_change_remainder_on_actual_ball_v1_20261201/receipt.json)
and [separate exact Laurent-polynomial audit](../../../Analysis/MasterTests/outputs/rtau_first_change_remainder_on_actual_ball_audit_v1_20261201/receipt.json)
test the two cross signs, product order, retained means, local reverse
extraction and transported domain. The calculation passed 5/5 and the
audit passed 6/6. Both replayed byte for byte. The next estimate is for the original
reconstructed \(R_0\), including the full time-dependent weighted
potential and the coupled ordinary and fast source terms. Higher
recovery, numerical residence and coupling error remain open.
R-tau remains unadopted. Review deferred, physics_pass=false,
gate_effect=NONE.
