# A09.2 lapse, shift and density differences on the compatible graph

This closes the spatial-order comparison for three reconstructed inputs in the fast source. Work on the unchanged R-tau equations and in the same fixed kernel chart, with both endpoints satisfying the original equations defining the chart. Quantitative constants below use the supplied branch norms and positive margins. `physics_pass=false`, `gate_effect=NONE`. Rule-9 review is deferred.

## The lapse difference is a normalized charge difference

Write \(N=I_*\bar N/\bar I\) from the [original charge owner](RES001_RTAU_CLOCK_MEAN_ELIMINATION_V1_REPORT_2026-12-01.md). Use \(J=v(\Sigma_o-E-b Z^2/2)-bZ R_{\rm aux}\), so \(\bar I=\langle\bar N J\rangle\). The auxiliary residual term is retained in this identity. Its difference vanishes for two exactly compatible endpoints. The exact subtraction for the lapse and the charge is
\[
 \Delta N=\frac{I_*}{\bar I_x}\Delta\bar N-\frac{N_p}{\bar I_x}\Delta\bar I,
 \qquad \Delta\bar I=\langle\bar N_x\Delta J+\Delta\bar N J_p\rangle.
\]
In particular, with \(\bar I_x\ge i_0>0\),
\[
 \|\Delta N\|_{H^2}\le i_0^{-1}(I_*\|\Delta\bar N\|_{H^2}+\|N_p\|_{H^2}(\|\bar N_x\|_2\|\Delta J\|_2+\|J_p\|_2\|\Delta\bar N\|_2)).
\]
The exact exponential secant for \(\Delta\bar N\) uses the difference of the normalized clock profile \(\chi_0\) in \(H^2\). The auxiliary primitive and the fixed weighted zero-mean condition bound this profile difference by the \(H^1\) difference of its slope. For \(\Delta J\), the smooth force Legendre inverse and the local terms need only lower fast norms. On the exact spatial graph the [density owner](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md) gives
\[
 \Delta\Sigma_o=\Delta w_*+T_{\xi,*}\Delta\pi_\psi+\alpha_* D\Delta\psi.
\]
This identity uses the fixed chart coordinate \(w_*\). If the evolution estimate is written for the moving compensated density, its differing correction coefficients and rates must still be transferred. The lapse gradient in the normalized ordinary inputs uses \(DN=-\beta Ns\), which gives an \(H^2\) difference from \(\Delta N,\Delta s\in H^2\) without differentiating the charge integral in space. The lapse and density formulas retain the normalization that would be lost by fixing the clock mean.

## The periodic shift gains one derivative from the rate triple

Use the [mixed metric gauge owner](RES001_RTAU_PLANAR_GAUGE_DOMAIN_V3_REPORT_2026-11-19.md). Let \(K=h^{-1}\), \(M_h=\langle K\rangle\), \(R=\operatorname{diag}(1,1,1/2)\), and \(u_g\) be the ungauged metric-rate triple, including the canonical and background-chart terms in that owner. With \(d_g=M_h^{-1}\langle KR u_g\rangle\), the shift is \(S=P[K(d_g-Ru_g)]+H\). Here \(P\) is the zero-mean primitive and \(H\) is the prescribed harmonic shift. Exact subtraction gives
\[
 \Delta d_g=M_{h,x}^{-1}\langle K_x R\Delta u_g+\Delta K(Ru_{g,p}-d_{g,p})\rangle,
\]
\[
 D\Delta S=K_x(\Delta d_g-R\Delta u_g)+\Delta K(d_{g,p}-Ru_{g,p}).
\]
The right side of the last equation has zero mean by the first equation. With \(c_P=(1+k_*^{-2})^{1/2}\) and the periodic \(H^1\) product constant \(C_1\),
\[
 \|\Delta S\|_{H^2}\le |\Delta H|+c_P C_1\left[\|K_x\|_{H^1}(|\Delta d_g|+\|R\|\|\Delta u_g\|_{H^1})+\|\Delta K\|_{H^1}\|d_{g,p}-Ru_{g,p}\|_{H^1}\right].
\]
The finite equation bounds \(|\Delta d_g|\) by Cauchy–Schwarz and \(\|M_{h,x}^{-1}\|\), at most the upper spectral bound of \(h_x\) on the real positive branch. The difference of the harmonic shifts is zero for a comparison using the same prescribed harmonic datum. The modulus-rate difference generally survives, including under the same harmonic datum. This estimate only needs \(\Delta u_g\) in \(H^1\), so the shift term itself does not require an extra ordinary derivative.

## Remaining comparison

The spatial-order bounds for the direct reconstructed sources now use the original lapse, shift and density. The finite chart projection and the transfer from the evolving mixed norm to the required ordinary and fast state differences still need quantitative bounds on the displaced domain. In particular the weaker mixed energy cannot simply be substituted into these inequalities for ordinary \(H^3/H^2\) state errors. The differentiated forced estimate must retain that ordinary recovery, the defect derivative and the drift of the reconstruction. No transition or extension of residence has been certified.
