# A09.2 ordinary projection transfer at the Fourier edge

30 November 2026. Eliminating the finite fast trial equations leaves
an explicit fast-to-ordinary transfer in the nonlinear energy projection.
The actual prepared R-tau mixed metric has a nonconstant principal
cross coefficient. An independent conservative control with this
order structure has an ordinary projected rate growing as the square
of the cutoff in \(H^2\), even at uniformly bounded fast \(H^3\).
An exact correction using the projected fast rate removes the transfer
in that control. This localizes a gap in the direct higher ordinary
estimate. It does not establish an R-tau physical high-mode instability
or rule out a uniform coupled energy. R-tau remains unadopted.
Review deferred, physics_pass=false, gate_effect=NONE.

## Finite Schur equation in the compatible projection

Use the [fixed compatible trial spaces](RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_REPORT_2026-11-30.md)
and energy \(a_x\) of the [nonlinear projected rate](RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md).
Split the finite compatible trial space into a fast trial sector
\(\mathcal V_f\) and an ordinary/finite complement with injection \(E_o\).
For example, it can be built from the finite-band corrected fast
and ordinary vectors, resolving any overlap in the fixed
finite-dimensional repair sector. This retains all original
mean and constraint data. Let \(P_f^a\) be the \(a_x\)-orthogonal
projection onto \(\mathcal V_f\), and \(Q_f^a=I-P_f^a\).
For the projected rate \(v=E_o v_o+v_f\) the exact ordinary
weak equation is
\[
  a_x(Q_f^a E_o w, Q_f^a E_o v_o)
              =a_x(E_o w,Q_f^a\mathcal F(x)).
\]
This follows by testing the full rate equation with \(Q_f^a E_o w\).
The ordinary compressed mass is
\(M_{oo}-M_{of}M_{ff}^{-1}M_{fo}\).
Thus fast residuals outside the fast trial space can enter
through the off-diagonal metric even when all fast Galerkin
equations have been imposed. Their boundedness as an ordinary
\(L^2\) functional follows from the mixed estimate. A stronger
ordinary \(H^2\) bound needs an additional argument.

## Actual nonconstant prepared mixed metric coefficient

In [the first periodic change](RES001_RTAU_RECIPROCAL_MIXED_CORE_V1_REPORT_2026-11-29.md)
the reverse component in potential coordinates is
\(iP\widehat C_{fo}\), with clock-momentum output. The ordinary
geometry potential and the second periodic change take ordinary
\(L^2\) input into fast \(H^2\) at the smooth anchor. Pairing
these corrections against the fast graph costs only a fast
\(L^2\) input, by the local principal-form comparison in the
[discrete fast recovery](RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_REPORT_2026-11-30.md).
For the reverse first change, \(DP=I-M_0\) instead gives
\[
   \langle \mu_Y\, (i\widehat C_{fo}o)_Y\,D(a_\phi\xi)\rangle,
   \qquad \mu_Y=V\sqrt g/(v\sqrt{a_\phi}),\quad
   g=b_{\rm reg}Nv ,
\]
up to lower-order pairings, including the original mean term.
Here \(o\) denotes the ordinary vector. The coefficients may be
written in real gradient coordinates with the inherited constant
Fourier factors. The leading dependence on a fast derivative
cannot be removed by estimating all the coordinate changes as
ordinary \(H^2\) smoothing.

For a concrete actual column, take the free transverse frame
gradient \(D V^x\) at the two original coordinate nodes \(z=0,\pi\).
The prepared \(s=D\psi\) vanishes there. The actual generic
[reverse coefficient](RES001_RTAU_NORMAL_FORM_TIME_DRIFT_V1_REPORT_2026-11-14.md)
reduces to \(B_{fo,1}=-\kappa a_\phi T_q L_o\),
and the potential change then has coefficient \(-a_\phi T_q L_o\)
in its second fast row. The free-gradient injection has unit
\(V^x\) entry. All metric-gauge terms proportional to \(s\)
vanish at these nodes by the profile, not by an omission
of the gauge away from them. At fixed metric and \(s=0\),
write \(p>0\) for proper clock rate, \(A_h=e^\lambda\) for the
conformal scale, and \(\mathbf w=A_h\mathbf V\). The actual
force function and derivatives at the nodes are
\[
 \begin{split}
 F&=\tfrac12 K_Q(1+|\mathbf w|^2)p^2
                 -A p^3|\mathbf w|^3,\\
 F_{pV^x}&=A_h w_x(2K_Qp-9A p^2|\mathbf w|),\\
 F_{pp}&=K_Q(1+|\mathbf w|^2)-6A p|\mathbf w|^3 .
 \end{split}
\]
Since \(a_\phi T_q=N F_{pV^x}/F_{pp}\), the full canonical
density normalization cancels exactly in this ratio. The
positive gap and frozen profiles give
\(N,A_h\in[0.99,1.01]\), \(p\in[0.19,0.21]\), and
\(|\mathbf w|\le10^{-4}\). With the registered \(K_Q=3\) and
\(A=2/7\) the magnitude of \(a_\phi T_q/w_x\) is in
\((0.37,0.43)\). The two \(w_x\) values are \(3/74000\) and
\(1/74000\). The extra local cross weight \(\mu_Y a_\phi
=\kappa N\sqrt{b_{\rm reg}/F_{pp}}\) is within factors \(0.9,1.1\)
of \(\sqrt{b_{\rm reg}/3}\) at both nodes, also in the fixed
adapted chart. The resulting intervals do not overlap.
This proves nonconstancy of the prepared leading metric
coefficient without using an uncertain Fourier differentiation
of a coefficient interval. It is a statement about the
actual operator coefficient, not about a particular finite
R-tau trajectory.

## Exact conservative projection control

Use one ordinary scalar \(o\), two fast fields \(f=(f_1,f_2)\),
\(Q=I-D^2\), and \(S=P(c\,\cdot)\). In the transformed variables
\(g=f+(0,S o)\) take the metric
\(\|o\|_2^2+\langle g,Qg\rangle\), with Euclidean sums over
the two fast rows. Let the generator be zero on \(o\) in these
coordinates and let the fast generator be
\(\mathsf J a Q\), \(\mathsf J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\).
It is skew in the \(Q\) pairing since \(a\) is a positive
common scalar multiplier. For the frozen variable control set
\[
 a=1+2\epsilon\cos z,\quad c=2\mu\cos z,\quad
 \epsilon=1/8,\ \mu=1/4 .
\]
Project the rate against the full pulled-back metric on the
componentwise Fourier space with cutoff \(n\), including the
zero modes. Denote its ordinary Fourier projection by \(\Pi_n\)
and \(Q_{\rm out}=I-\Pi_n\).
Fast orthogonality gives the band rate of
\(\widetilde f_2=f_2+\Pi_n S o\),
\[
   \dot{\widetilde f}_2=L_n f_1,\qquad
   L_n=\Pi_n a Q\big|_n .
\]
The ordinary equation from the finite Schur elimination is
\[
 \dot o=B_n f_1,\quad
 B_n=M_n^{-1}\Pi_n S^*Q Q_{\rm out} a Q\big|_n,\quad
 M_n=I+\Pi_n S^*Q Q_{\rm out}S\big|_n .
\]
Both directions of the fast generator are still present.
These identities follow from the same *full* orthogonality
conditions as the nonlinear projection at a frozen metric.
They do not replace the omitted tail by zero.

For \(o=f_2=0,\ f_1=n^{-3}\cos(nz)\) the state has bounded
fast \(H^3\). The outside \((n+1)\)-component of \(S\sin(nz)\)
is \(-\mu/(n+1)\) times \(\cos((n+1)z)\).
The corresponding ordinary rate has exactly the coefficient
\[
 -\frac{\mu\epsilon(1+(n+1)^2)(1+n^2)}
 {(n+1)n^3\,[1+\mu^2(1+(n+1)^2)/(n+1)^2]} .
\]
Its magnitude tends to \(\mu\epsilon/(1+\mu^2)>0\).
Consequently the ordinary rate grows as \(n^2\) in \(H^2\)
under a bounded input in the ordinary-high and fast spatial
norms. Low-norm energy conservation is exact in this control.
The growth is a failure of a direct estimate of the
ordinary rate or edge term as a bounded \(H^2\) source.
It is not growth of the ordinary high state proven along
an evolving solution.

The control supplies an exact correction. The inverse of
\(L_n\) is \(Q^{-1}(\Pi_n a|_n)^{-1}\).
The compressed positive multiplier has a uniform \(H^3\)
inverse bound, by its positive \(L^2\) gap and differentiation
of the compressed equation through order three. Derivatives
commute with the cutoff and the coefficient commutators
use the lower derivatives of the solution. The other inverse
\(M_n^{-1}\) is diagonal in this control, with positive
edge additions and a uniform bound on \(H^2\). Thus
\[
 K_n=B_n L_n^{-1}
 =M_n^{-1}\Pi_n S^*Q Q_{\rm out}a(\Pi_n a|_n)^{-1}
\]
maps \(H^3\to H^2\) uniformly, since \(S^*\) gains one
derivative. The corrected ordinary variable
\(o-K_n\widetilde f_2\) has identically zero rate. This is
an integration of the rate transfer through the compressed
fast dynamics. It explains why the uncontrolled ordinary
\(H^2\) rate alone does not reject a uniformly bounded
higher ordinary state.

## Verification and next decision

The [frozen contract](RES001_RTAU_ORDINARY_EDGE_SCHUR_V1_SPEC_2026-11-30.md),
[actual nodal and Schur receipt](../../../Analysis/MasterTests/outputs/rtau_ordinary_edge_schur_v1_20261130/receipt.json)
and [exact Fourier audit V2](../../../Analysis/MasterTests/outputs/rtau_ordinary_edge_schur_audit_v2_20261130/receipt.json)
passed 5/5 each with 891 and 893 pins and replayed byte for byte.
[Audit V1](../../../Analysis/MasterTests/outputs/rtau_ordinary_edge_schur_audit_v1_20261130/receipt.json)
is preserved at 4/5. Its finite endpoint ratio test was too high
because the first sample carries a finite-\(n\) prefactor.
V2 checks the exact scaled \(H^2\) coefficients and the correction
at every registered cutoff. The analytic formula gives the
nonvanishing limit independently of that check.

The actual R-tau next step is to derive the corresponding
Schur transfer correction using the compressed fast inverse
and original compatible chart. Its state-dependent rate,
the ordinary Ward transport and compensated density terms
must all fit the required \(H^2\) estimate. The exact
control establishes that a fast-rate correction is a candidate
and rejects treating the raw Schur transfer as bounded forcing.
Uniform nonlinear approximation, actual evolution and a
physical interval remain open.
