# A09.2 prepared weighted shift and modulus gains

This calculates the prepared-slice shift response after full canonical elimination, retaining the original weighted mean and the finite modulus rates. The mixed action export uses the native periodic coordinate \(z\). The fixed adapted coordinate \(x\) has \(dx/dz=a/\bar a\). `physics_pass=false`, `gate_effect=NONE`. Rule-9 review is deferred.

## Raw canonical input to the material metric rate

The [original ordinary rate](RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md) uses \(u=N^{-1}(q_t-\mathcal L_S q+B DN)\). At fixed physical fields and canonical momenta, the ordinary shift part of the coordinate velocity variation is therefore \(\mathcal L_{\delta S}q\). The force dependence on the clock velocity does not alter this ordinary statement. Subtract the varied Lie term before imposing the gauge. For the three mixed/longitudinal metric slots of the shift equation, the ungauged rate variation is
\[
 \delta b_z=E_h\left[K_v^{-1}(\delta\pi-H_{vq}\delta q-H_{v,Dq}\partial_z\delta q)
                 -S^z\partial_z\delta q-(\delta J_{\rm Lie})\partial_z S\right],
\]
where the raw Hessian is evaluated at the *actual* shift and \(K_v=H_{vv}\) includes the clock slot. The lapse was substituted in the same original action and varies through the field input. Here \(J_{\rm Lie}\) is the metric Lie-gradient map from the [gauge owner](RES001_RTAU_PLANAR_GAUGE_DOMAIN_V3_REPORT_2026-11-19.md). The last term is required even when the harmonic shift variation is zero. The fixed spatial coordinate transformation takes the displayed tensor rate triple to \(\delta b_x\). It has \(H^1\) operator gain at most 16. The diagonal factors are \(a/\bar a\) to powers \(-1,-1,-2\), with value and first native derivative below two, and the Jacobian and its inverse are bounded by two. The same 16 bounds its \(L^2\) gain.

The receipt bounds the raw multipliers (K_v^{-1},-K_v^{-1}H_{vq},-K_v^{-1}H_{v,Dq}) and their spatial derivatives across the full prepared circle. For (H^1) use the sum of value and derivative caps. Separate the principal inputs and reconstructed (H^1) tails (p_1,x_1) of the raw momentum and first-gradient slots as in the [static flux work](RES001_RTAU_STATIC_SCHUR_FLUX_WORK_V1_REPORT_2026-12-04.md). For the corresponding (b_1) after this separation, use
\[
 \|b_1\|_{H^1_x}\le16\left[(k_0+k_1)\|p_1\|_{H^1_z}
 +(g_0+g_1+2)\|x_1\|_{H^1_z}+(q_0+q_1+8)\|\delta q\|_{H^1_z}\right].
\]
The pairs (k,q,g) are the receipt caps. The additions cover the shift advection multiplier and the varied metric Lie-gradient term. The prepared shift value and derivatives through order two are below (1/10) per component in the native coordinate, and the Lie-gradient contribution is (W\delta h\,\partial_z S) on the metric triple, with (\|W\|=2). These bounds fit the stated constants with the symmetric metric slot weights. Use the same bound with (L^2) for the full (\delta b_x) by replacing (p_1,x_1) with the complete raw momentum and first gradient and keeping the displayed larger constants.

## Weighted gauge and finite part

Write (K_h=h^{-1}) in the adapted coordinate, (R=\operatorname{diag}(1,1,1/2)), and (s=D_xS). The exact gauge differential is
\[
 h D_x\delta S=\delta d-R\delta b_x-\delta h,s,
 \qquad \delta d=\langle K_h\rangle^{-1}\langle K_h(R\delta b_x+\delta h,s)\rangle.
\]
It follows either from direct differentiation of (K_h(d-Rb_x)), or from the differential of (hs=d-Rb_x) and the periodicity of (\delta S). The modulus-rate difference is (W\delta d), and the prescribed harmonic shift difference is retained separately. Since the adapted prepared metric is \(\operatorname{diag}(a^2,a^2,\bar a^2)\), use (\tfrac12 I\le h\le2I), (\|D_xK_h\|_\infty\le1). The prepared shift derivative satisfies (\|s\|_\infty+\|D_xs\|_\infty<1). This follows by differentiating the fixed pullback (S_x^{\rm ad}= (a/\bar a)S_z^{\rm raw}) in the longitudinal slot and the unscaled transverse slots, using the original shift-jet caps and (a=e^{\cos z/13000}). With 
\(B=\|\delta b_x\|_2+\|\delta h\|_{2,F}\),
\[
 |\delta d|\le4B,\qquad \|\delta S-\delta H\|_{H^1}\le3 B.
\]
The second inequality uses the coercive pairing against the mean-free (D_x\delta S) and the first nonzero periodic frequency. It avoids multiplying the full shift norm by the upper bound on (\delta d). For (\delta b_x=b_{\rm pr}+b_1), the gradient tail after the local principal contribution (-K_h R b_{\rm pr}) is bounded by
\[
 \|D_x\delta S+K_h R b_{\rm pr}\|_{H^1}
 \le3(4B+\|b_1\|_{H^1}+\|\delta h\|_{H^1,F}).
\]
The tail need not separately have zero mean. Its finite term enforces periodicity of the *sum*. This allows the shift-gradient flux to use only (H^1) tails and weak norms on the principal data. It would be incorrect to assume an (H^1) bound on the full shift gradient from the mixed weak state alone.

The result supplies one prepared weighted reconstruction term for the direct Schur work. The constraint tails, moving coordinate work, potential and finite energy pairing still require joint numerical bounds. No chart transition or benchmark interval is certified.
