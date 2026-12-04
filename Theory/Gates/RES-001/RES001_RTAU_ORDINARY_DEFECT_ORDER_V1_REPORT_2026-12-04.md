# A09.2 higher ordinary defect on the registered predictor

This establishes the spatial order and zero-initial-defect scaling of the higher ordinary forcing required by the [coupled error criterion](RES001_RTAU_COUPLED_ERROR_BOOTSTRAP_V1_REPORT_2026-12-04.md). It uses the unchanged R-tau action and the actual higher reconstruction of the first predictor. `physics_pass=false`, `gate_effect=NONE`. Rule-9 review is deferred.

## Original rate slots at the higher predictor order

The [higher static predictor](RES001_RTAU_HIGHER_STATIC_PREDICTOR_V1_REPORT_2026-12-04.md) supplies \(q_o\in H^4\), \(\pi_o,w_*\in H^3\), \(Z,\pi_\psi\in H^4\) and the reconstructed \(\psi\in H^5\). These are source and reconstructed orders, including the canonical elimination. The fixed-charge lapse has \(DN=-\beta N D\psi\), with the original spatially constant charge factor. On the regular Legendre branch the shifted normal variables use the complete input \(q_t-S^z Dq-JDS+B DN\), as in the [original ordinary rate owner](RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md). Inverting the ordinary Legendre map gives normal rates in \(H^3\); the lapse-gradient lift is retained when returning to coordinate rates. The weighted periodic gauge solve gives \(DS\in H^3\) and \(S\in H^4\) by the normalized primitive. Its harmonic datum is included. The ordinary rate orders follow:

| Source | Available order on the higher reconstruction | Term setting the order |
|---|---|---|
| \((q_o)_t\) | \(H^3\) | Material rates and original Lie and lapse lifts |
| \((\pi_o)_t\) | \(H^2\) | Divergence of the original Euler flux, which is \(H^3\) |
| \(Z_t, (\pi_\psi)_t\) | \(H^2\) | Second derivatives in the reciprocal pair |
| \((w_*)_t\) | \(H^2\) | Conserved density current and the two fixed compensations |

For the last row, \(\rho=\Sigma_o-E-bZ^2/2\) on the original auxiliary equation and \(\Sigma_o\) uses the exact fixed-chart density dictionary. Thus \(I=M\rho\in H^3\). In the conserved flux, \(Dp\) and \(DZ\) use the current proper clock and fast auxiliary data, and the extrinsic-curvature contraction uses the full mixed metric. Their products are \(H^3\), yielding \(I_t\in H^2\). The term \(\rho_t=I_t/M-\rho M_t/M\) retains \(M_t/M=v_t/v-\beta\psi_t\). The Legendre identity for \(E_t\) uses \((\pi_\psi)_t\), \((q_o)_t\), \(v_t/v\) and \(D\psi_t\) and avoids differentiating the proper clock force twice in time. The frozen chart term \(T_{\xi,*}(\pi_\psi)_t\) uses the transported weighted primitive and prepared multipliers, and \(\alpha_*D\psi_t\) uses the reconstructed clock gradient. The same orders hold for the first differential on the higher input space. This uses products, analytic local composition on the positive branches, derivatives with their stated loss, and bounded normalized inverses.

## Fixed-coordinate ordinary defect and transport

Let \(A(z)\) be the original rate in fixed ambient source slots, evaluated at the supplied trace and shape \(z\) with the original charge reconstruction. Use the order table also for the extension on the supplied-trace disk, evaluating its density rate by the stated original stress/current expressions and the anchored density input. It agrees with the action rate on the exact compatible graph. Use \(Y_{o,r}=H^3(q_{o,F})\times H^2(\pi_{o,F},w_*)\) augmented by the ordinary finite fields, and let \(X\) be the weak source norm, with all fast slots. Both \(A\) and its first directional derivative map the higher input space into the combined target \((Y_{o,r},X)\) in the sense that their ordinary output is measured in \(Y_{o,r}\) and their full output in \(X\).

The fixed finite correction \(P_3=I-D\ell_3\) extends this bound from the ambient rate to the ordinary reduced rate. For any ambient rate \(a\),
\[
 \|(P_3a)_o\|_{Y_{o,r}}\le \|a_o\|_{Y_{o,r}}+\|D_o\|_{\mathbb R^3\to Y_{o,r}}\|\ell_3\|_{X\to\mathbb R^3}\|a\|_X.
\]
The smooth finite columns mean this bound spends only the weak rate for the finite correction. The ordinary work coordinates include \(D\Delta q_{o,F}\), so \(Y_{o,r}\) provides precisely the ordinary \(H^2\) work order including the density and stationary directions. If \(\mathcal T_o(t)\) is the actual moving ordinary work map, use its \(Y_{o,r}\)-to-work bound (and any mixed map contribution from the rate comparison separately). The full Schur energy requires its own metric and source constants.

Since the predictor is affine in the fixed reference coordinates, its ordinary reduced defect is zero at the root and
\[
 \delta_o'(t)=-(P_3DA(z(tv))Dz(tv)v)_o .
\]
Let \(L_o,L_X\) bound the two output norms of \(DA\) on the predictor, and \(J_o\) bound the ordinary work map there. The higher static contraction gives \(\|Dz\|<2\), and the prepared high kernel direction fits \(10^3\). Hence
\[
 \int_0^T\|\mathcal T_o(t)\delta_o(t)\|_{\rm work}\,dt
 \le 10^3 J_o\big(L_o+\|D_o\|\|\ell_3\|L_X\big)T^2 .
\]
This estimate uses the derivative of the *fixed* source defect and then applies the work map; it needs no derivative of the work map in this particular forcing. Its time derivative still enters the homogeneous moving work estimate. On the registered segment the explicit time factor \(10^3 T^2\) is \(10^{-799}\), upstream of the unsupplied product of operator caps. This is no numerical enclosure until those caps are evaluated.

## Effect on the coupled comparison

The ordinary forcing has the required spatial order on the registered predictor, with an integral quadratic in time. The fast absolute \(H^3\) rate gap found earlier is irrelevant to this particular forcing: the finite ordinary repair takes the fast rate only in the weak norm. Numerical ordinary forcing constants, the mixed secant bound, and a useful growth estimate remain open. No chart transition or extension of residence is established.
