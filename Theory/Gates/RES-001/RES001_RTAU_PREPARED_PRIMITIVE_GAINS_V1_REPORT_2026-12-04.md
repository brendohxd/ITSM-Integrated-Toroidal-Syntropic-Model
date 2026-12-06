# A09.2 prepared momentum and curvature primitive gains

This bounds two spatial reconstruction terms on the original fixed-charge prepared slice. The bounds use the registered canonical and weighted gauge variables. The curvature calculation uses the canonical lapse flux directly. This avoids bounding two separately differentiated curvature terms which belong to that same flux. \(\texttt{physics\_pass=false}\), \(\texttt{gate\_effect=NONE}\). Rule-9 review is deferred.

## Curvature flux without a differentiated lower source

In the original native coordinate, write \(M=Nv\) and \(F=N(\pi^{\mathsf T}B-K_0)\) for the lapse improvement flux, with \(K_0\) the curvature contribution in the [canonical density](RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md). In coordinate action slots the original normalized density is
\[
 M\Sigma_o={\cal L}_{\rm raw}-\pi^{\mathsf T}(q_t-\mathcal L_S q)-D_zF .
\]
In the [isolated ordinary action](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md), the differential evaluates \(\delta F\) at independent canonical momentum. With \(R_q=({\cal L}_{\rm raw})_q+\pi^{\mathsf T}\partial_q(\mathcal L_S q)\), \(R_d=({\cal L}_{\rm raw})_{D_zq}+S^z\pi^{\mathsf T}\), and \(u_c=q_t-\mathcal L_S q\), the original density equation gives
\[
 D_z\delta F=R_q\delta q+R_dD_z\delta q-u_c^{\mathsf T}\delta\pi_o
                  -M\delta\Sigma_o-\Sigma_o\delta M .
\]
Here \(u_c\) is the material coordinate rate; no time derivative of \(\delta q\) enters the right side. The variation of lapse is included in \(\delta M\) and in the action coefficients. The \(\delta S,D_z\delta S\) contributions cancel between the canonical terms. Compute \(\delta F=P_zD_z\delta F+\langle\delta F\rangle_z\). The mean is the one in the original flux \(\delta F=F_q\delta q+F_dD_z\delta q+F_\pi\delta\pi_o\), evaluated on the compatible data. This is a bound for an already compatible perturbation. Projecting a nonzero mean out of the source would leave an original constraint residual.

Split the raw gradient variation into the principal reconstruction \(X_{\rm pr}\) and its trace tail. In this split \(F_dX_{\rm pr}+F_\pi\delta\pi_o=0\), with the same actual frame coefficient as the curvature row. For the fixed transverse trace section \(\tau\), the lower gradient tail is therefore
\[
 x_1=\tau (F_d\tau)^{-1}(\delta F-F_q\delta q).
\]
The prepared trace denominator is nonzero. The periodic primitive has gain \(P_z:L^2\to H^1\) at most \(\sqrt{2}\), and its constant mode is the original flux mean above. The receipt gives whole-circle upper caps for \(R_q,R_d,u_c,M,\Sigma_o M_q\), the value and derivative of \(F_q\) and of \(\tau/(F_d\tau)\), and the value caps of \(F_d,F_\pi\). For the component sum input \(d_z=\|\delta q\|_{H^1}+\|\delta\pi_o\|_2+\|\delta\Sigma_o\|_2\), use \(\|x_1\|_{H^1}\le G_{\rm trace} d_z\), where \(G_{\rm trace}\) is the receipt's assembled gradient-tail cap. The ordinary flux uses this tail after the same derivative-coordinate conversion as the underlying local operator.

## Momentum primitive and its finite mean

Use the exact \(J_\Omega\) map and physical mean \(\eta\) of the [tangent reconstruction](RES001_RTAU_PHYSICAL_TANGENT_RATE_LIFT_V1_REPORT_2026-12-01.md). At the prepared adapted diagonal metric, \(U_m=W^{-1}h^{-1}\), with \(W=\operatorname{diag}(1,1,2)\); the multiplier gain in \(H^1\) is at most three and its pointwise norm is below two. The prepared weights have \(\|\Omega\|_\infty\le2\), and \(\|H_\Omega\|\le3\). Consequently
\[
 \|J_\Omega g\|_{H^1}\le 39\|g\|_{H^1},\qquad
 \|r_m\|_{H^1}\le39(\|K_m\|_{H^1}+2\|\varrho\|_2)
       +9\left(|\eta|+|\langle\Omega A_m\delta\pi_F\rangle|\right).
\]
The first bound follows by estimating the single weighted scalar or vector mean before applying \(U_m\). This spends the weak momentum norm in the mean pairing, and no derivative of the free weak momentum is needed. The \(L^2\) source \(\varrho\) keeps the clock momentum and slope terms. Its \(Dq_E=0\) cancellation applies only to the eliminated metric slots in the actual adapted gauge. Neither the momentum mean nor the curvature flux mean is set to zero.

## Use in the work estimate

These are cutoff-independent spatial reconstruction bounds at the anchor. To apply them in the symmetric work, convert both tails to the same raw or adapted slots as the local flux gains, and compute the principal, ordinary, potential and finite terms in the same positive form. Their coefficient drift and the higher forced-error comparison are still required on a common moving domain. No renewal or physical admission follows from a prepared spatial bound.
