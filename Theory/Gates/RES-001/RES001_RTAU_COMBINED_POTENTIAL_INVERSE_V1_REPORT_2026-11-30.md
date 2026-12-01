# A09.2 prepared inverse of the combined first-force potential

30 November 2026. The simultaneous clock, background geometry and
ordinary geometry change is injective with a bounded inverse on each
prepared compatible slice at fixed other coordinates. The relative
correction bound is \(0.102\) in the normalized periodic \(H^1\) norm.
The finite-time inverse remains open.

## Prepared momentum variation

Take differences of compatible prepared data at fixed corrected
density, auxiliary force \(\zeta\), free ordinary configurations and
momenta, all moduli and prescribed means. The difference in canonical
clock momentum is \(\xi\) and the incoming potential difference is
\(Y=a_\phi\xi\). Use the existing prepared positive root and original
weighted range and charge conditions.

Use \(v=\sqrt{\det h}\), \(\mathcal M=Nv\), \(V=vh^{zz}\) and
\(L=-v^{-1}D(VD)\). On the prepared geometry \(h=a^2 I\) with
\(a=\exp(\cos z/13000)\), the only ordinary configuration difference
is the transverse trace \(\delta h_{xx}=\delta h_{yy}=a^2 f\).
Thus \(\delta v/v=\delta V/V=f\), \(\delta h^{zz}=0\), and the metric
auxiliary term is \(A_h=-h^{zz}D\psi\,Df\). At fixed \(\zeta\)
this gives \(L\chi=h^{zz}D\psi\,Df\). The retained coupled
force-coordinate estimate gives \(\|\chi\|_{H^2}<0.010016\|\xi\|_2\).

The normalized other-action has no direct local clock column. The
clock source in the original momentum constraint is
\(e_z(\xi D\psi+\pi_\psi D\chi)\). Treat its normalized response
with the trace fixed, using the same eliminated-momentum feedback.
If \(U\) is the inverse eliminated block and \(H=\langle U\rangle^{-1}\),
the normalized multiplication \(y\mapsto U(y-H\langle Uy\rangle)\)
has \(L^2\) norm below \(3.01\) on this prepared metric. The
feedback bound is below \(0.0005\); the ordinary periodic primitive
has \(L^2\) norm one. Their combination bounds the clock-induced
eliminated momenta by
\[
 \|p_{e,\chi,\xi}\|_2\le
 \frac{3.01}{0.9995}
 \big(\|D\psi\|_\infty\|\xi\|_2+\|\pi_\psi\|_\infty\|D\chi\|_2\big).
\]
No new means are prescribed for this response. The normalized
trace equation includes the source \(cP\xi+\alpha D\chi\) from
the corrected density and the eliminated-momentum response with
coefficient given by the material metric rate divided by
\(\mathcal M\). Using the pinned trace inverse norm below \(3.336\)
and \(\|D\chi\|_2\le\|\chi\|_{H^2}/2\) gives
\(\|f\|_{H^1}<0.054485\|\xi\|_2\).

For the total eliminated momentum include the trace-induced pieces
of the original constraint. Its Lie-generator variation is
\(a^2f(p_{hxz},p_{hyz},0)\), and its longitudinal source is
\((p_{hxx}+p_{hyy})D(a^2f)\). Applying the same normalized
constraint inverse bounds this additional response. The actual
ordinary material Legendre inverse, including the background shift
conversion of both the zeroth and gradient coefficient rows, then
gives \(\|\delta U_{\rm ordinary}\|_2<13.1333\|\xi\|_2\).
The calculation uses the stored full-action block bounds and
recomputes the geometric and material coefficients on all
16 original whole-root cells. The wide material-rate cap enters
below multiplied by the small prepared slope or auxiliary force.

## Combined potential bound

For the spatial estimate regroup the combined correction in the
fixed-coordinate version, \(G\) of the clock-local source plus
\(L_t\chi\) and the ordinary geometry remainder. This is the same
spatial sum as the previously derived material grouping. The ordinary
principal term cancels in this difference since the independent
ordinary principal coordinates are fixed. The paired shift is
retained separately as scalar transport. The earlier clock-only
bound gives a relative correction below \(0.004\).

At the conformal first jet write \(a_t/a=\Lambda\).
Then \(L_t\chi=-2\Lambda L\chi-h^{zz}(D\Lambda)D\chi\) at this event,
and the fixed auxiliary readout improves the estimate on \(L\chi\)
by replacing it with \(h^{zz}D\psi\,Df\).
The log-volume and log-stiffness variations of the material rate
both obey
\[
 \|\delta\theta\|_2,\ \|\delta\upsilon\|_2
 \le 1.001\|\delta U_{\rm ordinary}\|_2
        +\left\|\frac{U_{xx}+U_{yy}}{2a^2}\right\|_\infty\|f\|_2 .
\]
This uses the prepared row norms of
\((\delta U_{xx}+\delta U_{yy}\pm\delta U_{zz})/(2a^2)\).
Substitute these estimates, \(m=n=f\), and \(J=VfD\psi\) into
the exact flux and local remainder of the ordinary geometry owner.
The raw clock part \(F=B_\chi\delta q\) uses
\(G L F=(1-\langle\cdot\rangle)F\) directly.
For the flux inverse use
\[
 G[-v^{-1}D j]=P[(j-c_j)/V],\qquad
 c_j=\langle j/V\rangle/\langle 1/V\rangle .
\]
Its \(L^2\to H^1\) norm is below \(3\) on the prepared geometry
by the positive bounds on \(V\). The local and \(L_t\) sources
use the existing \(G:H^{-1}\to H^1\) bound below \(3\).
The weighted mean of the local source is retained in the first row.

The combined correction difference has \(H^1\) norm below
\(0.102\|Y\|_{H^1}\) after \(a_\phi>0.333\) is used. Denoting the
output difference by \(Y_\#\), this yields
\[
 0.898\|Y\|_{H^1}\le\|Y_\#\|_{H^1}\le1.102\|Y\|_{H^1}.
\]
The inverse norm on the image of this prepared mapping is below
\(1.114\). No right to vary the input in violation of the original
constraints, or to assign an arbitrary output on that image, is
needed for the bound.

## Verification

- [Prepared coefficient and inverse calculation](../../../Analysis/MasterTests/outputs/rtau_combined_potential_inverse_v1_20261130/receipt.json),
  6/6 checks. Its interval endpoint for the relative correction is
  below \(0.101987\).
- [Independent exact periodic and rational audit](../../../Analysis/MasterTests/outputs/rtau_combined_potential_inverse_audit_v1_20261130/receipt.json),
  5/5 checks, including a separate coupled elliptic example and a
  nonconstant-stiffness flux normalization.

Both receipts replayed byte for byte.

Next assemble the remaining second force row and determine whether
the weak-rate bounds and inverse persist along an actual compatible
background. The proof covers the prepared fixed-coordinate
differences above. Review DEFERRED. physics_pass=false, gate_effect=NONE.
