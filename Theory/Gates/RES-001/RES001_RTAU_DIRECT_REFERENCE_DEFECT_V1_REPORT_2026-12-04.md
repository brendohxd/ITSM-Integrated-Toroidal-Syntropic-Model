# A09.2 direct differentiated defect in fixed source coordinates

The registered predictor has an affine coordinate in the fixed reference source kernel. Extract its defect from the original action-rate map there before differentiating. This gives an integrated weak reference derivative cap \(10^{-34}\) on \([0,10^{-401}]\). This cap is still insufficient to certify chart residence. `physics_pass=false`, `gate_effect=NONE`. Rule-9 review is deferred.

## Source projection of the same predictor

Use the combined trace/shape graph \(z(k)=k+w(k)\) and predictor \(k=tv\) from the [weak predictor owner](RES001_RTAU_PREDICTOR_DEFECT_V1_REPORT_2026-12-01.md). Let \(E\) take rates in the physical weak component sum into the zero-clock-mean source coordinates. It removes the fixed trace section, retains the free momenta, auxiliary and clock momentum slots, takes the original fixed-weight eliminated momentum means, and uses the anchored corrected-density rate \((w_*)_t\) of the [uniform reference-rate owner](RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md). This is linear in those rate slots. In particular the density slot is already the rate in the fixed source dictionary. Applying this extraction to some other density variable would require including its conversion and derivatives.

Write \(P_3=I-D\ell_3\) for the fixed projection in zero-clock-mean source space, where \(\ell_3\) is the spatially reconstructed root derivative of the three residuals and \(D\) is their three-column right inverse. In the [joint shape owner](RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md), \(D\) is formed from the original four-row right inverse evaluated on residuals \((g,0)\), followed by removal of the clock mean. The three residuals are independent of that mean. The fourth column in the old complement changes a reservoir momentum, so applying \(P_*\) indiscriminately and dropping the mean need not give \(P_3\). Instead use the bound \(\|D\|\le 2\cdot10^5\cdot450000\) in the inherited strong source norm, which also bounds its weak source norm. The uniform reference-rate owner bounds \(\|\ell_3\|<10^{50}\) by restricting the original root residual derivative to its first three rows with zero mean input. Hence \(\|P_3\|\le 1+9\cdot10^{10}\cdot10^{50}<10^{61}\) in the weak reference norm.

In particular \(P_3 E\) applied to the derivative of the reconstructed predictor gives a constant: its trace correction drops out under \(E\), its finite shape correction drops out under \(P_3\), and the charge reconstruction sets only the eliminated clock mean. Let \(u_0\) be the resulting projected initial velocity. The actual reduced defect on the first segment is therefore
\[
 \delta(t)=u_0-P_3 E (\mathcal X\circ R)(z(tv)),\qquad
 \delta'(t)=-P_3 E\,D(\mathcal X\circ R)(z(tv))Dz(tv)v.
\]
Here \(\mathcal X\) is the original rate including the reconstructed lapse and shift. The disappearance of the reconstructed predictor acceleration from this *coordinate* formula does not remove it from reconstructed physical acceleration. In particular no frozen-lapse or frozen-shift approximation is made.

## Registered cap and decision

In normalized component sums the fixed extraction has norm below 64. The transverse difference and any duplicated finite configuration slot cost at most twice the configuration norm per group, the original eliminated momentum weights have operator supremum below two in the [prepared strong rate owner](RES001_RTAU_PREPARED_STRONG_RATE_V1_REPORT_2026-11-30.md), and each of the other retained non-mean slots is a coordinate extraction. The original clock mean is omitted only in this reduced coordinate and is restored by the charge. The weak predictor owner supplies the same fixed density rate via the uniform reference-rate owner and bounds \(\|D(\mathcal X\circ R)\|\le2\cdot10^{300}\), \(\|Dz\|<2\), \(\|v\|<10^3\) on this exact segment. Composing gives
\[
 \sup_{[0,T]}\|\delta'\|_X < 10^{61}\cdot64\cdot2\cdot10^{300}\cdot2\cdot10^3 <10^{367}.
\]
Multiplication by \(T=10^{-401}\) gives the stated integral cap. The previous envelope in the [finite transfer owner](RES001_RTAU_FINITE_ERROR_TRANSFER_V1_REPORT_2026-12-04.md) applied a global projection to the differentiated physical defect. Its leading coefficient was \(10^{28}\) even at unit extraction cost. The new bound is 62 orders smaller than that coefficient because the finite and trace parts of predictor acceleration cancel before estimating.

Even under a unit propagation diagnostic, the differentiated derivative integral has an upper envelope far larger than the strong overlap radius. Those are different norms and this comparison gives no lower bound on the actual error. Ordinary higher recovery and coupled forced Schur work still need quantitative control before the rate defect can be converted to a chart-residence error. The \(t=0.05\) benchmark remains open.
