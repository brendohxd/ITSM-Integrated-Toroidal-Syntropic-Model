# A09.2 low-order bound for the prepared ordinary momentum work

4 December 2026. Keep the original R-tau preparation, constrained
reconstruction, fixed charges and finite partners. This calculation
tightens the second periodic change only in the mixed state norm and
propagates that improvement into the prepared static momentum insertion.
The material potential, remaining ordinary rows, finite work and strong
forced error still need their own estimates.

## Use the smoothing already present in the second change

Use the normalized periodic norms and the same frequency split as the
[second-change owner](RES001_RTAU_SECOND_CHANGE_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md).
On its compatible ball, the coefficient representation is
\(K_s=C_0(u)+C_1(u)Du\), \(K_r=R(u)DZ\), with
\(\|C_0\|+\|C_1\|\le 10^{96}\), \(\|R\|\le 10^{34}\),
\(\|Du\|_2<10^4\), and \(\|DZ\|_2<1\).
Taking the indicated multiplication norms pointwise and integrating
gives \(\|K_s\|_2<10^{96}(1+10^4)\) and
\(\|K_r\|_{H^{-1}}\le\|K_r\|_2<10^{34}\).
These use the coefficient values and one derivative of the spatial
input, with no further derivative of the coefficient representation.

For the regular leg, normalized Cauchy–Schwarz gives
\(\|K_so\|_1\le\|K_s\|_2\|o\|_2\).
The existing periodic bound is
\(\|P^2\|_{L^1\to H^1}\le4\), with the zero Fourier mode excluded
by the same \(P=D^{-1}(1-M_0)\). For the rough leg, apply the owner's
\(\|P^2\mathcal B_G\|_{L^2\to H^1}\le32\|G\|_{H^{-1}}\)
to \(G=K_r\) itself. This is a bound on the original rough leg,
with its prescribed band split unchanged.

The exact triangular change is \(T_2^{\pm1}=I\pm\mathcal U\) with
\(\mathcal U(o,f)=(0,P^2(K_s o+\mathcal B_{K_r}o))\).
Both mixed-state norms are therefore bounded by
\[
 1+4\cdot10^{96}(1+10^4)+32\cdot10^{34}<10^{102}.
\]
The finite slots retain the identity. This estimate does not replace
the bounds for \(\mathcal U\) acting on \(H^{-1}\) ordinary input,
for its time derivative, or for the spatial cancellation remainders.

## Insert the original prepared source and pair it

In the [prepared inverse proof](RES001_RTAU_PREPARED_MIXED_INVERSE_GAIN_V1_REPORT_2026-12-04.md),
write \(K=10^{102}\) wherever the mixed norm of \(T_2^{-1}\) was
used. Its ordinary, weighted fast and finite stages give
\(\mathcal N_\delta\le [33+20(8+33\cdot10^{37})]K Z_T\).
The same original lapse and shift lift, momentum mean, charge
restriction, other-action density reconstruction and raw Euler bounds
remain in the [prepared static work pairing](RES001_RTAU_PREPARED_ORDINARY_ENERGY_BUDGET_V1_REPORT_2026-12-04.md).
There the outgoing factor of \(T_2\) also costs at most \(K\).
Replacing both factors in that exact pairing yields
\[
 |2\operatorname{Re}\langle S\widehat u,T_2T_1R\rangle|
 <10^{286}\mathcal E.
\]
Here \(R\) is the prepared ordinary momentum insertion, including its
registered static reconstructed source. The new contribution fits
the first-segment sufficient rate \(10^{401}\). This replaces the
previous \(10^{430}\) bound for the same term. Neither estimate is
a measurement of actual growth.

The certificate for a moving-chart transition still lacks an assembled
common-domain work estimate for all outputs and a strong forced error
that fits the overlap. In particular this anchor estimate does not
replace the independently large published potential and finite-work
majorants. The \(t=0.05\) benchmark and physical admission remain open.
Rule-9 review is deferred. \(\texttt{physics\_pass=false}\),
\(\texttt{gate\_effect=NONE}\).
