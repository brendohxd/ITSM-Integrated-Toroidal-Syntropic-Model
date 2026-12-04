# A09.2 finite chart correction and differentiated defect transfer

Keep the unchanged compatible R-tau graph, including the original charges and gauge. Use the weak reference source norm \(X\) of the [reference rate owner](RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md) and let \(Y\) denote the strong source norm. `physics_pass=false`, `gate_effect=NONE`. Rule-9 review is deferred.

## Finite chart drift is controlled by the weak error

The [constraint chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md) defines \(\Gamma(x)=x+D_0g(x)\) on the weak kernel as well as the strong kernel, with the same finite correction where the neighborhoods coincide. The finite shape columns \(D_0\) are smooth and fixed. Take the strong endpoints in that common domain and estimate the finite map on a convex ball of radius \(r\) in the weak domain. Write \(G_2=\sup\|D^2 g\|_{X\times X\to\mathbb R^4}\) and \(B_Y=\|D_0\|_{\mathbb R^4\to Y}\). Use the original residual derivative formula for \(D^2g\). Since \(Dg(0)=0\), the two-state and velocity transfers are
\[
 \|D_0(g(x)-g(p))\|_Y\le B_Y G_2 r\|x-p\|_X,
\]
\[
 \|D_0(Dg(x)x'-Dg(p)p')\|_Y\le B_YG_2\left(r\|x'-p'\|_X+\|p'\|_X\|x-p\|_X\right).
\]
The second term follows by subtracting the derivatives before estimating. Thus the finite correction by itself introduces no strong spatial norm on the right. This applies to the correction shaped by \(D_0\). Independent physical zero modes and the finite partners in the evolution norm remain part of the comparison. The known root projection cap \(\|P_*\|<10^{61}\) on \(X\) cannot replace a uniform bound on \(G_2\). The higher static Cauchy bound has a different input norm.

In particular, \(P_*D\Gamma(x)=P_*\) and \(P_*D^2\Gamma(x)=0\) identically, where \(P_*=1-D_0(\ell_*D_0)^{-1}\ell_*\). This cancellation concerns reference source coordinates only. The term \(D_0D^2g(x)[x',x']\) still appears when reconstructing physical acceleration. Using the finite high-norm cap as a multiplicative loss on every reduced forcing term would charge for a term annihilated by the exact projection.

## Transfer the known physical defect derivative in the correct order

Let \(s\) extract the original ambient weak source variables from the physical ones, including the fixed-chart density and weighted means. Write \(\Psi(p)\) for the physical predictor, \(d=\partial_t\Psi(p)-\mathcal V(\Psi(p))\) for its physical defect in the [weak defect owner](RES001_RTAU_PREDICTOR_DEFECT_V1_REPORT_2026-12-01.md), and \(J_p=Ds(\Psi(p))\) for the corresponding source extraction. Use the same original source rates on both sides. The exact reference defect is \(\delta=P_*J_p d\), so
\[
 \delta'=P_*J_p d'+P_*\dot J_p d.
\]
The root projection is fixed, whereas extraction can vary, for example through an original state-dependent weight in an eliminated momentum mean or a change from the compensated density to the fixed density source. On a trajectory where \(J_p,\dot J_p\) have compatible operator caps \(J_0,J_1\) from the physical weak rate norm into \(X\), integrating the published \(\|d'\|<10^{368}\) and \(\|d\|<10^{368}t\) gives
\[
 \int_0^T\|\delta'\|_X\,dt <10^{429}(J_0 T+J_1 T^2/2).
\]
At the registered endpoint \(T=10^{-401}\) the two coefficients in this upper envelope are \(10^{28}\) and \(5\cdot 10^{-374}\), respectively. Even the subcase \(J_0=1,J_1=0\) would leave a large envelope from this multiplication of published caps. This is a comparison of sufficient upper bounds. It places no lower bound on the actual forcing. To improve this budget, estimate the paired projected action on \(d'\) before taking the global projection cap, or bound \(\delta'\) directly in the fixed kernel. An integrated bound on \(d\) alone supplies no bound on \(\delta'\).

## Consequence for renewal

The finite complement can be separated from the spatial recovery in the differentiated comparison. The remaining magnitude problem is the actual projected differentiated forcing, plus the ordinary spatial recovery and Schur work in the propagated norm. The preceding bounds do not certify residence or a new overlap, and do not address physical admission.
