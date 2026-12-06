# A09.2 prepared Green geometry work in the mixed energy

4 December 2026. Evaluate the geometric, normalization and mass terms in
the [material Green identity](RES001_RTAU_MATERIAL_GREEN_WORK_V1_REPORT_2026-12-01.md)
at the original prepared event. Use the same fixed adapted chart,
constraints, charges, shift and finite partners as the
[prepared low-order work](RES001_RTAU_PREPARED_LOW_ORDER_WORK_V1_REPORT_2026-12-04.md).
The term containing the material derivative of the source is treated
separately below.

## Control the background transport multipliers

Write \(b=S^x+e\), \(T=\partial_t-bD\), \(P=-D(VD)\),
\(\nu=Tv-vDb\), \(W=TV+VDb\), and
\(\eta=T\log a+Db\). For the adapted \(e\) and \(\log a\), use their
original formulas \(-NF_{ps}/F_{pp}\) and
\(\log N-\log v-\log F_{pp}\), with their fixed coordinate factors.

The [positive force branch](RES001_RTAU_FINITE_COMPATIBLE_RADIUS_V1_REPORT_2026-11-30.md)
has radius \(10^{-13}\) and envelope 100. Spatial composition of
\(F_{pp},F_{ps}\) uses force derivatives through order four.
Using the same directional allowance \(100(8/10^{-13})^4\) as the
[spatial potential owner](RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md),
allow it also on the fourth derivative acting on two spatial slot jets.
With the \(10^4\) sum bound on the proper and geometric inputs in
\(H^2\) from the [second-change owner](RES001_RTAU_SECOND_CHANGE_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md),
the first and second spatial derivatives cost at most
\(100(8/10^{-13})^4(2\cdot10^4+2\cdot10^8)\) in their summed
\(L^2\) estimates. The quadratic term uses
\(\|Du\|_\infty\le2\|u\|_{H^2}\).
The [prepared graph rates](RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_REPORT_2026-12-01.md)
give \(F_{pp}>2.99\), first derivative cap \(0.01\), and unit
first-jet caps on the other force partials. Applying the quotient
and logarithm rules, even a factor \(10^3\) on the summed derivative
estimate covers normalization, the near-identity metric/lapse and
fixed chart factors. With the prepared shift jets included,
\(\|b\|_{H^2},\|\log a\|_{H^2}<10^{71}\).

The geometric \(H^2\) and time \(H^1\) caps \(10^4,10^8\) of the
material Green owner bound \(v,V\) and their relevant inverses and
rates here. The graph estimate supplies
\(\|\partial_t\log a\|_{H^1}<8\cdot10^6\). With multiplier gain
at most four times the \(H^1\) norm, the definitions give
\[
 \|\nu/v\|_{H^1},\ \|W\|_{H^1}<10^{81},\qquad
 \|\eta\|_{H^1}<10^{143}.
\]

## Pair the geometric part using the existing potential

The original inverse identity gives
\[
 H_{\rm geo}
 =P^{-1}_{\ell}\left[
   (I-v\langle\cdot\rangle/\langle v\rangle)
   (\nu/v)P\Phi+D(WD\Phi)\right]
   -\ell(bD\Phi)-\eta\Phi .
\]
Keep both the density range projection and the fixed inherited output
mean \(\ell\). The input to \(P^{-1}_\ell\) has ordinary integral zero.
The density inverse and output normalization give gain at most 12.
The rank-one projection costs at most five in \(H^{-1}\), since
\(v\le2\), \(\langle v\rangle\ge1/2\) and it multiplies a scalar
mean. The constant \(\ell(bD\Phi)\) costs at most
\(4\|b\|_{H^2}\|\Phi\|_{H^1}\) by the prepared inverse Jacobian
weight and periodic embedding. The estimate uses \(\|P\|_{H^1\to
H^{-1}}\le2\) and yields \(\|H_{\rm geo}\|_{H^1}<10^{145}\|\Phi\|_{H^1}\).

Recover \(\Phi=\widehat Y-a\xi\) exactly from the incoming potential
slot. Use the original inverse estimate with \(K=10^{102}\):
\[
\|\widehat Y\|_{H^1}\le8K Z_T,\qquad
\|\xi\|_{H^1}\le20(8+33\cdot10^{37})K Z_T .
\]
The graph multiplier of \(a\) costs at most one. Thus
\(\|\Phi\|_{H^1}<10^{142}Z_T\), including its affine response and
the finite data. Inserting \(H_{\rm geo}\) in the second fast slot
and using the same two changes and energy pairing gives
\[
 |2\operatorname{Re}\langle S\widehat u,
           T_2 T_1(0,0,H_{\rm geo})\rangle|
 <10^{398}\mathcal E .
\]
This isolated contribution fits the \(10^{401}\) first-segment rate
criterion at the prepared event.

## Remaining source-rate requirement

The complementary term is exactly \(G(TF_*)\), with the subtracted
ordinary reverse flux and the original weighted source/output means.
Using the inherited \(480\) transfer from \(H^{-1}\) to \(H^1\),
a bound \(\|TF_*\|_{H^{-1}}\le10^{285}Z_T\) would place its isolated
paired contribution below \(10^{399}\mathcal E\) under the same
prepared normalization. This is a sufficient target for that term,
not an estimate for it. The existing differentiated source and slot
majorants do not meet the target. In particular the static affine
source only gives a weak source norm and cannot on its own justify
applying a spatial derivative in the advection part of \(TF_*\).
The first-force shift term remains in its original row.

Complete source work, uniform extension over the moving domain,
strong forced error and the \(t=0.05\) benchmark remain open.
Rule-9 review is deferred, \(\texttt{physics\_pass=false}\),
\(\texttt{gate\_effect=NONE}\).
