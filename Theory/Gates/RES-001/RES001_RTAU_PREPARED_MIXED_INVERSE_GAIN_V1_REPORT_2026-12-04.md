# A09.2 prepared mixed inverse with the ordinary reverse flux retained

This combines the prepared affine potential with the original periodic inverse changes. It supplies an incoming norm bound at the prepared event. The original charge and range restrictions still apply. Rule-9 review is deferred. \(\texttt{physics\_pass=false}\), \(\texttt{gate\_effect=NONE}\).

## Add the reverse flux subtraction explicitly

The [prepared affine potential](RES001_RTAU_PREPARED_AFFINE_POTENTIAL_GAIN_V1_REPORT_2026-12-04.md) evaluated the combined spatial flux with \(J_*,R_*\). In the physical mixed energy the registered first-order ordinary reverse derivative has already been extracted. The [ordinary geometry owner](RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md) uses \(J_1=J_*-J_o o\), \(R_1=R_*-v^{-1}(DJ_o)o\). Hence the source of the spatial lift for that energy differs from the combined source by
\[
 \mathcal R-(R_*-v^{-1}DJ_*)=v^{-1}J_o Do.
\]
Both coefficient-gradient terms are needed to reach this expression. This distinction vanishes in the homogeneous \(Y\) column, where \(o=0\), but the affine held column needs the extra term. The previous spatial estimate is used for the combined source only.

The additional term is bounded on the weak ordinary norm using \(D:L^2\to H^{-1}\), multiplier duality and the original \(G\). Quote the coefficients first in the native chart using the free canonical principal slots. At the prepared root, the curvature injection \(L_o\) has the fixed free embedding plus a trace section times the frame momentum and the curvature contraction, with denominator \(F_d\tau\). The [primitive coefficient receipt](../../../Analysis/MasterTests/outputs/rtau_prepared_primitive_gains_v1_20261204/receipt.json) gives gain four for \(\tau/(F_d\tau)\) from its value and derivative bounds. The rows \(F_d=-M C_h\), \(F_\pi=M b\) are local metric and frame coefficients. Their \(W^{1,\infty}\) multiplication caps fit \(10^3\) in the component-sum spaces: the metric factors, inverse metrics and first derivatives have caps two individually, \(M=Nv\) and its derivative fit four, the prepared frame and its derivative are bounded by the high static configuration cap and periodic embedding, and the contractions in \(C_h,b\) are at most three spatial sums with symmetric-slot weights at most two. Allowing the free and native slot factors gives a sufficient \(W^{1,\infty}\) cap \(10^5\) for \(L_o\).

The momentum injection \(L_p\) uses the unit free block and the eliminated leading \(A V^z_{\rm frame}\delta\pi_V\). The measured geometry and \(H^3\) frame bound give cap \(10^3\), including the native slot factors. The [weighted shift calculation](RES001_RTAU_PREPARED_WEIGHTED_SHIFT_GAIN_V1_REPORT_2026-12-04.md) bounds the native velocity derivatives with respect to \(\pi,Dq\) by eight and two in \(W^{1,\infty}\). Removing the native advection adds at most two to the second multiplier. Thus \(\|U_o\|_{W^{1,\infty}}\le 8\cdot10^3+4\cdot10^5\); an extra configuration coefficient does not enter this principal map. In
\[
 J_o=VB_\chi L_o+VsN_h(U_{o,h}-eL_h)
\]
use the prepared caps \(10^4\) for \(B_\chi\), \(100\) for \(e\), \(32\) for the log-stiffness metric map \(N_h\), and \(100\) for \(V\) and \(Vs\) in the same multiplier norm. These give \(\|J_o\|_{W^{1,\infty}}<10^{16}\). This bound uses the untransformed principal ordinary input, before its energy normalization.

As in the established affine extraction, convert the ordinary free gradients to configurations by integrating them with their original finite values. The free momenta and density are read in their fixed slots. At the prepared slice the difference between the fixed and moving density dictionaries vanishes. For \((o,\zeta,\mathfrak m)\) in the untransformed adapted slots, a cost \(10^4\) covers the fixed native conversion, the trace-free extraction and sum-norm conversions, and the periodic integration with its finite data. This is a bound on the held *source* variables before the spatial solve. It does not treat physical reconstructed fields as independent. Use the same \(10^4\) as a cost from the adapted \(o\) into the \(L^2\) input of the displayed native \(J_o\) bound. Then add the correction using \(v^{-1}\) multiplier 100, \(G:H^{-1}\to H^1\) cap \(10^5\), and the native-to-adapted scalar \(H^1\) gain at most 16. With the combined affine estimate, the resulting full held potential has adapted norm below \(10^{37}(\|o\|_2+\|\zeta\|_{H^1}+|\mathfrak m|)\). The potential still has its original fixed output mean.

## Invert the prepared normalization

Write \(Z_T=\|\widehat u\|_{\mathcal X}+|\mathfrak m|\) with \(\widehat u=T_2T_1(o,X,\widehat Y)\). The [first change](RES001_RTAU_FIRST_MIXED_CHANGE_NEIGHBORHOOD_V1_REPORT_2026-12-01.md) has inverse bound two, and the [second change](RES001_RTAU_SECOND_CHANGE_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md) has inverse bound \(10^{174}\). Allow a common sum-norm conversion to bound \(\|o\|+\|X\|+\|\widehat Y\|\) by \(8\cdot10^{174}Z_T\). The finite block is unchanged by both periodic changes. The inverse weights on \(j,a\) are below four in \(H^1\). In particular
\[
 \|o\|+\|\zeta\|+|\mathfrak m|\le 33\cdot10^{174}Z_T,\quad
 \|\xi\|\le20\big(\|\widehat Y\|+10^{37}(\|o\|+\|\zeta\|+|\mathfrak m|)\big).
\]
Here 20 uses the original \(I+\mathcal C\) inverse below five after coordinate transport. It does not apply the small homogeneous correction bound to the held source. Consequently the prepared incoming norm satisfies
\[
 \mathcal N_\delta=\|o\|+\|\zeta\|+\|\xi\|+|\mathfrak m|<10^{214} Z_T .
\]

This replaces the \(10^{370}\) incoming cap for this prepared estimate only. It uses the existing broad second inverse and says nothing about control of its rate on a moving domain. The local source work and the material derivative of the potential still have to be paired in the complete energy. The chart transition and benchmark interval remain open.
