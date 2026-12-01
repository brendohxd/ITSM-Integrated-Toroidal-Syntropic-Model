# A09.2 uniform projected constraint and weighted Green inverses

1 December 2026. The actual fixed-adapted projected constraint block has
inverse norm below 202 throughout the certified compatible spatial ball.
The weighted Green inverse and its time term also have uniform bounds on
that ball. The full momentum-to-potential inverse still requires the bounds
on its coupled source and output maps.

## Weak block drift in the canonical action

Use the fixed adapted coordinate, fixed trace section and inherited canonical
slot factors of the [prepared projected block](RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_REPORT_2026-11-30.md).
Its domain is (H^1\times H^2_0), its target (H^{-1}\times L^2_0),
both with sum norms. The clock mean is supplied separately. The two
unprojected range defects are still computed in their original mean rows.
In particular the auxiliary projection is applied to the *density* source.

In the [canonical density](RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md),
write (R={\cal L}-\pi^{\mathsf T}u), (I=\pi^{\mathsf T}B-K_0),
and (\Sigma_o=(R-DI)/v). The full differential is
\[
 \delta\Sigma_o=v^{-1}\left[
 {\cal L}_q\cdot\delta q+{\cal L}_{Dq}\cdot D\delta q
     -u\cdot\delta\pi-D\delta I\right]
      -\Sigma_o\,\delta v/v .
\]
The (\delta u) term cancels by the ordinary Legendre equation. The
improvement is differentiated as
\(\delta I=B\cdot\delta\pi+\pi\cdot B_q\delta q-\delta K_0\).
For (f,\chi\) in the projected block, inject (\delta q=\tau_* f)
and use the eliminated canonical momentum (P_A\mathcal M(f,\chi))
from the prepared block throughout. In particular
\(\mathcal M\) contains the (\pi_\psi D\chi\) source and the
metric derivative \(-T_B f\). The compensated trace still subtracts
\(\alpha D\chi\), where \(\alpha=-(p F_{ps}+F_s)\). The auxiliary
row is (Q_x[-D(V D\chi)-(v_h\tau_*)Z f-D((V_h\tau_*)D\psi f)]).
This weak assembly only needs the derivative improvement in (H^{-1}).

Complexify the strong reconstructed inputs in the adapted chart, including
the proper clock rate as a separate (L^\infty) slot when evaluating
\(\alpha\). Use the component sum norm with the ordinary configuration
in (H^3), ordinary canonical momenta in (H^2), and the independent
\(Z,\pi_\psi) and reconstructed clock in their inherited strong spaces.
On the (10^{-60}) input ball use the geometry and ordinary material
inverses of the [strong trace](RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md)
and [uniform background](RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md)
owners. This smaller ball also lies in the complex force branch with radius
\(10^{-13}\). It leaves the inverse of the momentum mean matrix
\(\langle\Omega A\rangle\) below six by the Neumann estimate about its
prepared bound of three. The nearby metric gives \(\|A\|\le3\), so the
weighted momentum projection has norm at most \(3(1+6\cdot2\cdot3)=111\).
Allow twice the prepared caps for \(s_0,s_1,\pi_\psi,T_B\), and the
transported primitive bound two. The momentum column thus has norm below
\(10^5\); the complete configuration and momentum injection is below
\(10^6\). These estimates use the original transported weights without
setting the weighted source mean equal to the ordinary mean.

The actual ordinary local partials have (H^2) multiplier cap
\(2\cdot10^{18}\) with the material rates bounded by ten on this ball.
The curvature and lapse-lift partials, including the canonical momentum
products in the improvement, give the conservative cap \(10^9\) per
coefficient. The (H^1) bound \(10^{16}\) for \(\Sigma_o\) follows by
applying (D:H^2\to H^1) to the improvement and multiplying by
\(v^{-1}\). For the resulting weak rows use the one-dimensional product
bound and its dual, including multiplication by \(v^{-1}\) after the
divergence. A factor 100 covers the twelve coefficients in each sum
and another factor 100 covers metric products and weak multipliers.
The auxiliary row has cap \(10^6\) from its divergence products with
\(H^2\) coefficients. For the clock coefficient, two-variable Cauchy
estimates on the force branch give the envelope
\(2\cdot16\cdot100/(10^{-13})^2+2\cdot100/10^{-13}\).
These pieces bound the analytic operator by \(10^{35}\) on the declared
input ball. Analyticity is in the weak operator topology, after the
divergence acts, and does not rely on pointwise second derivatives of
the perturbations. The fixed spatial projection acts on a common space.

The reconstructed strong field movement is below \(10^{-340}\), and the
additional pointwise proper rate brings the input movement below
\(2\cdot10^{-129}\). The Cauchy difference bound is therefore below
\(10^{-32}\) for the weak block. Its prepared inverse has norm below 201
in this chart, including the finite-rank change of auxiliary projection.
The Neumann estimate and resolvent identity give
\(\|\mathbb A^{-1}\|<202\) and
\(\|\mathbb A^{-1}-\mathbb A_*^{-1}\|<10^{-28}\).

## Weighted Green operator and its time term

Use \(P_\Delta=-D(VD)\), \(B_v f=v(f-\langle vf\rangle/\langle v\rangle)\)
and \(P_\Delta G=B_v\), with ordinary mean zero for the output. The
compatible geometry gives \(V,v\ge1/2\), \(\|v\|_{H^2}<2\) and
\(\|DV\|_\infty<4\). Coercivity on mean-zero functions bounds the weak
inverse of \(P_\Delta\) by four. In (H^{-1}), use the (H^1) dual
multiplier bound 32 for (v) and the rank-one bound eight for its
weighted mean. The same cap 40 works in (L^2). Consequently
\(\|G\|_{H^{-1}\to H^1}\le160\). For (L^2) sources solve
\(D^2\Phi=-(B_v f+(DV)D\Phi)/V\), giving
\(\|G\|_{L^2\to H^2}<2000\).

At fixed input differentiate the numerator and denominator of the
weighted mean and the stiffness separately. With the original output
mean fixed, \(P_\Delta G_t=(B_v)_t-(P_\Delta)_t G\). The (H^{-1})
norm of \((B_v)_t\) is bounded by \(128\|v_t\|_{H^2}\) using the dual
product and the three terms from the normalized rank-one operator.
With \(C_h=26+16(521)+4(260)\), the metric owner gives
\(\|v_t\|_{H^2}\le6 C_h\) and \(\|V_t\|_\infty\le28 C_h\).
The divergence rate has norm at most \(\|V_t\|_\infty\) from (H^1)
to (H^{-1}), hence \(\|G_t\|_{H^{-1}\to H^1}<10^{10}\).

## Evidence and scope

The [majorant receipt](../../../Analysis/MasterTests/outputs/rtau_projected_green_on_actual_ball_v1_20261201/receipt.json)
and [separate exact controls](../../../Analysis/MasterTests/outputs/rtau_projected_green_on_actual_ball_audit_v1_20261201/receipt.json)
verify the bounds and independently differentiate a weighted periodic
Green fixture, the momentum mean and a canonical Legendre variation.
Next bound the two source/output legs and direct coefficient drift of
\(\mathcal C=\mathcal D+\mathcal R\mathbb A^{-1}\mathcal S_Y\) in common
coordinates, retaining the fixed Jacobian factors at the prepared anchor.
The full mixed energy, duration, coupling error and physical window remain
open. R-tau remains unadopted. Review deferred, physics_pass=false,
gate_effect=NONE.
