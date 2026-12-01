# A09.2 actual finite fast inverse and ordinary cutoff correction

30 November 2026. The genuine compatible Galerkin scheme has a
cutoff-independent inverse for its compressed high fast principal
operator. This gives an exact actual correction to the finite Schur
velocity equation. At the smooth prepared root the correction maps
fast \(H^3\) to ordinary \(H^2\) uniformly in the cutoff. Its weak
state derivative is bounded near the root. The higher norm estimates
of the moving terms and the remaining transport are open.
R-tau unadopted. Review deferred, physics_pass=false, gate_effect=NONE.

## Compatible high fast trial block

Use the [nonlinear projected scheme](RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md)
and the fixed finite-band repair \(P_b\) of the
[discrete fast recovery](RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_REPORT_2026-11-30.md).
Choose a fixed lower threshold \(n_b\) above the entire repair
support. Split the finite compatible trial coordinates into the two
fast Fourier slots at \(n_b\le|k|\le n\) and their complement.
Here the complement contains all ordinary variables, finite partners
and low fast slots. The fast injection \(E_f=P_b\mathfrak I_f\)
is the raw high fast slot injection with its fixed finite repair.
It has unchanged high coefficients. The complement injection \(E_o\)
can use corrected ordinary high components and the actual compatible
low block. These are a direct sum. Extraction of the high fast
coefficients, followed by subtraction of their bounded repaired
injection, gives uniformly bounded coordinate projections in the
mixed norm. The low block is fixed finite-dimensional. In estimates
of the complement, “ordinary \(H^j\)” includes the norm of this
fixed low block. All its evolution conditions are retained.

Write \(a_x\) for the full metric in the reference compatible chart
and \(\mathcal C(x)=\operatorname{diag}(\kappa a_\phi,d)\) for the two
positive scalar fast coefficients. Define the exact high principal
source and its compressed fast rate by
\[
 G_f f=P_b\mathfrak I_f\!\left(\mathcal C(x)J_0D^2f\right),
 \qquad E_f L_n f=P_f^a G_f f,\qquad
 J_0=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\]
with \(P_f^a\) the \(a_x\)-projection onto the corrected high fast
trial sector. The projection \(P_b\) on this source is the fixed
reference residual repair, independent of the time or the cutoff.
Separating this term from the actual \(\mathcal F(x)\) leaves
\(\mathcal F(x)=G_f f+R\). The frozen prepared fields, low fast
coefficients, and the nonlinear finite complement in the physical
fields contribute to \(R\), as do the original ordinary and canonical
flux terms. The extra repair on \(G_f f\) costs at most
\(C\|D^2f\|_2\) because the reference fast residual rows are bounded
on \(L^2\). This is a lower-order remainder on the bounded lower
branch of the discrete recovery proof.

Test \(L_n\) with \(E_f J_0D^2 f\), which stays in the high trial
sector by construction. The actual graph principal form and weak
metric continuity give
\[
 c\|D^2f\|_{H^1}^2
 \le C\|D^2f\|_{H^1}\big(\|L_nf\|_{H^1}+\|D^2f\|_2\big)
\]
on a sufficiently small weak neighborhood of the prepared root.
The raw fast input and its finite repairs in both the source and
test are included in this comparison. On the high band,
\(\|D^2 f\|_2\le(1+n_b^2)^{-1/2}\|D^2 f\|_{H^1}\) and
\(\|D^2 f\|_{H^1}\) is equivalent to \(\|f\|_{H^3}\).
Taking the fixed \(n_b\) sufficiently large absorbs the lower
term. Thus \(L_n:H^3_{\rm hi,n}\to H^1_{\rm hi,n}\) is injective
and, as a square finite map, invertible with
\(\|L_n^{-1}\|_{H^1\to H^3}\le C_*\), independently of \(n\).
The threshold is a mathematical choice of complement. It excludes
no mode from the full trial problem and is no physical cutoff.

## Exact actual Schur correction

Let \(D_{f,n}\) be the coefficient map of \(P_f^a\), and \(D_{o,n}\)
the coefficient map of the ordinary finite Schur solution. For
\(v=E_o v_o+E_f v_f\) the [finite Schur equation](RES001_RTAU_ORDINARY_EDGE_SCHUR_V1_REPORT_2026-11-30.md)
is equivalent to
\[
 v_o=D_{o,n}\mathcal F,\qquad
 v_f+H_n v_o=D_{f,n}\mathcal F,\qquad
 H_n=D_{f,n}E_o .
\]
The fast observation is the second displayed quantity, not
the bare high fast coefficient derivative. The complement mass
is the exact Schur mass. It is uniformly positive at the required
low norm: minimizing the full positive form over the high fast
variables leaves a lower bound from the uniformly bounded extraction
of the complement. The fast mass has the analogous positive bound
from the extraction of its own coefficients. These metric inverses
and the ordinary and fast projection maps are uniformly bounded
on their low Hilbert spaces.

Set \(B_n=D_{o,n}G_f\) and \(K_n=B_nL_n^{-1}\). This gives the
actual velocity identity
\[
 v_o-K_n(v_f+H_n v_o)=(D_{o,n}-K_nD_{f,n})R .
\]
In particular it cancels the leading high fast input in the
ordinary Schur equation for the actual operators. The uniform
weak bounds are \(H_n:L^2_o\to H^1_f\) and
\(K_n:H^1_f\to L^2_o\). The latter follows from
\(B_n:H^3_f\to L^2_o\) and the compressed inverse.
The coefficient map \(\mathcal C(x)\) is smooth into \(H^1\)
on the weak chart, and the pulled-back metric has the weak
derivative there. Differentiating the two finite Gram inverses
and \(L_n^{-1}\) by the inverse identity therefore gives
uniform directional derivatives of \(H_n,K_n\) at these weak
operator orders, controlled by the weak source-direction norm.
All cutoff and finite injection maps here are fixed when taking
the state derivative.

## Uniform higher bound at the smooth prepared root

At the smooth anchor the fixed reference residuals are smooth
dual tests in the free chart. To verify this, integrate the
linear residual formulas against their smooth volume, current
and canonical charge test factors. Any remaining dependence
through the projected trace and clock is a smooth linear test
of those two fields. Pull this test back through the adjoint
projected inverse. Its principal part is diagonal second order:
the trace and weighted auxiliary principal coefficients are
nonzero. Couplings are at most first order, with periodic
primitive terms or smooth finite smooth-test terms. In the adjoint
weak spaces, first use each diagonal principal equation with its
first-order coupled terms to obtain one derivative of regularity
when needed, then iterate. This is the same elliptic bootstrap
with the two nonzero principal coefficients as in the spatial
chart. The pulled-back tests are smooth. Fixed mean adjustments
and the longitudinal residual profile are smooth finite terms.
This argument also applies to the operators defining the linear
fixed-chart transformation at the smooth anchor.

Introduce simultaneous translations of the two high Fourier
parameter spaces, fixing the finite low block. On the original
periodic operators ordinary translations commute with \(D,P\),
the Fourier cutoffs, and the fixed band projectors. The weak
frequency-split operator is conjugated by translating its
coefficient because both its cutoff families are Fourier
multipliers. The frozen local coefficient, normalized Green,
Schur, graph metric and finite residual operators have
operator-norm derivatives under translation through order two
on their respective base spaces. For the spectral graph form
one can see this directly using the endpoint-sum minimizer
of the [metric derivative owner](RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md):
smooth translated coefficients give two bounded relative form
derivatives. Differentiate the stationary linear equation of
the minimizer in its weighted affine space. Its inverse and
the derivatives have uniform relative bounds independent of
the interpolation parameter. The envelope and its second
derivative then integrate to bounded derivatives of the \(H^1\)
graph form. Smooth fixed finite-band repairs and smooth dual
test rows also admit the two bounded translated derivatives.
Fixing the low parameter block instead of translating it
changes only a fixed finite-block term.

Compressing these translated operators gives uniformly bounded
conjugation derivatives of the low Gram matrices and Schur
maps at their base orders. At the anchor the differentiated
families for \(B_n,L_n\) have the base bounds \(H^3\to L^2\)
and \(H^3\to H^1\). Differentiating the inverses gives the
same base-order bounds on their first two conjugation
derivatives. For instance
\[
 (L_n^{-1})'= -L_n^{-1}L_n' L_n^{-1},\qquad
 (L_n^{-1})''=2L_n^{-1}L_n' L_n^{-1}L_n' L_n^{-1}
                          -L_n^{-1}L_n'' L_n^{-1}
\]
for this translation parameter. Therefore the first two
spatial commutators of \(K_n\) are uniformly \(H^1\to L^2\),
and those of \(H_n\) are uniformly \(L^2\to H^1\).
For \(T\) one of these matrices on its high bands, exactly
\[
 D^2 T u=T D^2u+2[D,T]Du+[D,[D,T]]u .
\]
On a finite low partner the generator of translation is zero
and its fixed norm is included. This proves the frozen bounds
\[
 K_n:H^3_f\longrightarrow H^2_o,\qquad
 H_n:H^2_o\longrightarrow H^3_f
\]
uniformly at the prepared state. The derivatives of the inverse
are needed even though the Fourier cutoff itself is fixed.

## Moving coordinate and remaining evolution

Write the reference state as \((o,f)\), set
\(\widetilde f=f+H_n(x)o\) and \(\widetilde o=o-K_n(x)\widetilde f\).
Along a smooth actual finite approximation the corrected velocity is
\[
 \frac{d}{dt}\widetilde o=(D_{o,n}-K_nD_{f,n})R
           -(\partial_t K_n)\widetilde f
           -K_n(\partial_t H_n)o.
\]
Both displayed connection terms remain because the Schur
observation is state-dependent. The correction at a frozen
prepared state has the required mapping orders. Its weak
moving bounds alone do not bound the two terms in \(H^2\).
The residual \(R\) also contains ordinary Ward transport and
the corrected density and physical mean equations. A proof
of the higher ordinary evolution must identify their principal
action on \(\widetilde o\) and control all projected commutators.
The exact low velocity identity alone gives no uniform nonlinear
lifespan.

The [frozen specification](RES001_RTAU_ACTUAL_CUTOFF_CORRECTION_V1_SPEC_2026-11-30.md),
[calculation](../../../Analysis/MasterTests/outputs/rtau_actual_cutoff_correction_v1_20261130/receipt.json)
and [separate commutator audit](../../../Analysis/MasterTests/outputs/rtau_actual_cutoff_correction_audit_v1_20261130/receipt.json)
passed 5/5 and 4/4 with 897 and 899 pins. Both replayed exactly.
The finite controls retain the full Schur observation, both
moving terms, and noncommuting first and second inverse rates.
The inverse and norm conclusions use the analytic arguments above.
