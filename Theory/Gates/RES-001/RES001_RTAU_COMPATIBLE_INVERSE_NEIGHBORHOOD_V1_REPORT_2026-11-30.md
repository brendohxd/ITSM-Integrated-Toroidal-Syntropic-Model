# A09.2 quantitative spatial conditions for the compatible inverses

30 November 2026. A measured coefficient distance at most \(10^{-9}\)
in the norms below ensures an adapted weak projected inverse bound of
215. A separate physical input neighborhood gives a uniform weak-source
right inverse for the four original residuals using explicit moving
columns. Both estimates retain the original mean normalizations. These
conditions concern supplied spatial data. Their duration along the
actual planar solution and the strong fixed-complement chart are open.

## Adapted prepared inverse and the auxiliary mean correction

Start with the [original projected inverse](RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md)
and the [fixed adapted nonlinear chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md).
Use \(D=\partial_x\), \(dx=Jdz\) with the frozen prepared Jacobian,
and \(\rho_J=U(1/J)\), where \(U\) pulls original-coordinate scalars
to the adapted coordinate. A density pulls back by \(T=U/J\), with the
division by the pulled-back \(J\) understood. Use sum norms on
\(H^1\times H^2_0\) and \(H^{-1}\times L^2_0\).

The original and adapted \(H^1,H^2\) pullback and inverse norms are
below two. In the (H^2) estimate, \(D_x^2 U f\) combines the pulled
back \(f_{zz}/J^2\) and \(-J_z f_z/J^3\); the measure is \(Jdz\).
Here \(J,J^{-1}<1.001\) and \(|J_z|<0.001\). The weighted sum of the
three square norms gives a bound below two in both directions. The
\(H^{-1}\) scalar pullback bound follows by duality with the Jacobian
multiplier, with the same margin. The \(L^2\) density pullback and
inverse also have norm below two. For the clock domain subtract the
ordinary mean in the destination coordinate. The inverse pulls back
and subtracts the original mean. The block depends on its spatial
derivatives, so these constant adjustments preserve it. With the
original momentum profiles and means transported together, the
conjugated prepared inverse therefore has bound 200.

The adapted auxiliary row uses the ordinary mean-free projection
\(Q_x\). For its unprojected density row \(R\),
\[
 Q_x T R=T Q_z R+\langle R\rangle_z(\rho_J-1).
\]
The raw mean at the anchor, with \(\delta Z\) held fixed in this block,
is \(-\langle v^{(z)} Z f\rangle_z\), where \(v^{(z)}\) is the volume
density in the original coordinate. The divergence and the
pure clock contribution integrate to zero. The trace section gives
\(\delta v^{(z)}=v^{(z)} f\). The [prepared spatial caps](RES001_RTAU_PREPARED_SOBOLEV_CAPS_V1_REPORT_2026-11-30.md)
give \(\|Z\|_{H^3}<0.001148\), and \(\|g\|_\infty\le2\|g\|_{H^1}\)
in the normalized periodic norm. Thus the mean functional on adapted
\(f\) has norm below 0.005, including the pullback to the original
mean, and \(\|\rho_J-1\|_2<0.001\). The finite-rank difference has norm
below \(5\times10^{-6}\). The Neumann bound for the actual adapted
prepared inverse is consequently below 201. The removed mean is
retained as an original auxiliary residual.

## Projected-block coefficient distance

Use \(B=W h\), \(W=\operatorname{diag}(1,1,2)\), \(A=B^{-\mathsf T}\) and
\(\Omega=\operatorname{diag}(1/J,1/J,1/J^2)\), with the inherited weights
in the fixed adapted chart. Let
\[
 P_\rho g=P(g-\rho_J\langle g\rangle_x),\qquad
 P_A k=A\big[k-\langle\Omega A\rangle_x^{-1}\langle\Omega A k\rangle_x\big].
\]
Here \(P\) is the ordinary zero-mean periodic primitive. Its \(L^2\)
operator norm is at most one. On splitting \(g\) into its mean and
mean-free parts, the input to \(P\) has operator norm at most
\((1+\|\rho_J-1\|_2^2)^{1/2}\), so \(\|P_\rho\|\le2\).

For trace and clock variations \((f,\chi)\) use the fixed trace
section \(\tau_*\) and the [actual normalized other-action operator](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md).
Differentiating the exact eliminated momentum and its mean gives
\[
 \delta e=P_A\mathcal M(f,\chi),\qquad
 \mathcal M(f,\chi)=e_z P_\rho(s_0 f+s_1 Df+\pi_\psi D\chi)-T_B f,
\]
where \(s_0=\pi_F\cdot D\tau_*\), \(s_1=\pi_F\cdot\tau_*\) and
\(T_B=(D_h B^{\mathsf T}[\tau_*])e\). The free frame momentum term has
zero variation in these two unknowns. The \(-T_Bf\) term is the
derivative of the inverse metric in eliminated momentum. The trace
and raw auxiliary rows are
\[
\begin{aligned}
 \mathcal A_1 &=a_2 D^2 f+a_1 Df+a_0 f-b_m\cdot\delta e-\alpha D\chi,\\
 \mathcal A_2 &=Q_x[-D(V D\chi)-H_a f-D(G_a f)],\\
 b_m&=U_e/M,\qquad H_a=(v_h\tau_*) Z,\qquad G_a=(V_h\tau_*)D\psi.
\end{aligned}
\]
The only direct clock term in the trace is the declared density
compensation. The original momentum contribution retains its separate
clock column. \(M=Nv\) and \(U_e\) is the three-slot eliminated material
metric rate. The auxiliary expression is the derivative of the signed
raw row \(-vZ-D(V D\psi)\) with source \(Z\) fixed.

Measure distance from the exact prepared coefficients as follows.
The table means every listed norm is at most the same \(\delta\).

| Coefficient differences | Norm |
|---|---|
| \(A,a_1,a_0,\alpha,s_0,s_1,\pi_\psi,T_B,b_m,H_a\) | \(L^\infty\) in value |
| \(a_2,V,G_a\) | Maximum of value and first derivative sup norms |

The prepared diagonal metric gives \(\|A_*\|\le2\) and
\(\|\langle\Omega A_*\rangle^{-1}\|\le3\), with \(\|\Omega\|\le2\).
The original-profile interval caps give \(\|\pi_o\|_\infty<4\),
\(\|\pi_\psi\|_\infty<2\), \(\|\tau_*\|_\infty<2\) and
\(\|D\tau_*\|_\infty<1\). The prepared material metric rates follow from
the actual raw conformal velocity and the shift. The combination
\(1.001^3(2\|\dot\lambda\|_\infty+2\|S\|_\infty/13000
+4\|DS\|_\infty)\) bounds the adapted eliminated rate norm below four,
where shift caps are component sup norms. Since \(M>1/2\) at the
prepared event, \(\|b_{m,*}\|_\infty<20\). These give
\(\|(s_0,s_1,\pi_\psi,T_B)_*\|\) component bounds \((4,8,2,16)\).

For \(\delta\le10^{-9}\), \(\|A\|\le3\) and the weighted mean inverse
is bounded by four. Expanding exactly the difference between the two
normalized momentum projections, with the weighted-mean resolvent,
gives \(\|P_A\|\le75\) and
\(\|P_A-P_{A,*}\|\le325\delta\). The source terms obey
\(\|\mathcal M_*\|\le44\) and
\(\|\mathcal M-\mathcal M_*\|\le7\delta\) in the sum unknown norm.
The variable coefficient \(\Delta a_2 D^2 f\) is estimated by writing
\(D(\Delta a_2 D f)-(D\Delta a_2)Df\) in \(H^{-1}\). Together the
local trace terms cost at most \(5\delta\), and the auxiliary difference
costs at most \(5\delta\) in \(L^2\). Expanding the momentum product gives
\[
 \|\mathbb A-\mathbb A_*\|
 \le[5+75(44+7)+20(325\cdot44+75\cdot7)+5]\delta=300335\delta.
\]
Thus \(\|\mathbb A^{-1}\|\le201/(1-201\cdot300335\delta)<215\).
This applies before imposing the original residual rows.

## Uniform right inverse for the original finite residuals

Consider compatible planar backgrounds in this projected neighborhood
with the original constraints, including the auxiliary range. Require
\(r,u,v_c\) to stay within \(10^{-5}\) in \(H^1_x\) of their prepared
profiles. Here \(v_c\) is the imaginary condensate, while \(v\) denotes
volume. Require \(\|U_r-U_{r,*}\|_\infty\le0.01\), each of
\(\|U_r\|_\infty,\|U_{v_c}\|_\infty,\|U_e\|_\infty\le4\),
\(M\ge1/2\), and \(\|1/v\|_{H^1}\le2\). The prepared caps and original
profiles put the prepared state inside these conditions.

Use the [original residual columns](RES001_RTAU_COMPATIBLE_GALERKIN_ENERGY_V1_REPORT_2026-11-30.md)
and the corrected negative auxiliary convention. Choose four explicit
columns with fixed configuration and zero clock canonical variations.
Their free variations are \(\delta Z=1/v\),
\(\delta\pi_r=-\sin(3z(x))\), \(\delta\pi_{v_c}=1\), and
\(\delta\pi_r=1\), respectively. For the last three take
\(\delta e=A e_z P_\rho(\delta j_0)\) and supply the corresponding
original weighted means as source data. There is no additional
constant in this particular choice of columns. Fix the source density
as the actual other-action variation of these fields. The projected
inverse recovers the selected geometry, with the original off-range
residuals retained. There is no direct lapse-gradient momentum partial
in these columns because they use no frame momentum variation. Hence
the density source uses only the relevant material momentum contraction
divided by \(M\).

In residual order auxiliary, longitudinal, phase and clock, these
columns give a lower triangular matrix. The auxiliary diagonal is
\(-1\). Its clock entry is zero on the compatible base. In fact the
original off-range current is
\(I=M(\Sigma-E-bZ^2/2)+bMZ(Z+\Delta_h\psi)\), so the derivative
at fixed canonical data is \(bM\delta Z(Z+\Delta_h\psi)\). This
cancellation uses the off-range term in the differentiated current.
The longitudinal pivot stays above \(3/46000-10^{-5}>1/20000\) by
the (L^2\) pairing with the fixed sine. Both constant momentum
columns have zero longitudinal mean because their sources are
periodic derivatives. The phase pivot stays above 0.99 by the mean
of the real condensate. The clock pivot for the unit reservoir
column is
\[
 -\langle U_r+U_e\cdot A e_z(r-\langle r\rangle_x)\rangle_x.
\]
It is below \(-0.23\) by the prepared reservoir rate, the \(0.01\)
drift and \(\|r-\langle r\rangle_x\|_\infty
\le2(1/23000+2\cdot10^{-5})\). The off-diagonal clock entries from
the sine and unit imaginary-condensate columns are below five in
magnitude. Indeed \(\|Dr\|_2,\|Dv_c\|_2<0.001\) gives eliminated
momentum norm at most 0.006 and the retained material rate bound is
four. These arguments also keep the two transverse residuals as exact
planar identities.

The residual-to-amplitude inverse has maximum-row-sum bound 450000.
The three momentum columns have weak source sum norm bounded by
\(1+8(1+0.006)+2\cdot0.006\) each. The last term bounds the finite
weighted eliminated means. The auxiliary column costs at most two.
Thus the source-column operator from amplitude max norm has bound
32. The resulting original-residual right inverse into the weak
source space has norm at most 14400000.

This right inverse uses state-dependent columns \(D_t\). For a fixed
complement \(D_0\) from the evolution, the measured additional condition
\(\|\ell_t(D_0-D_t)\|_\infty\le1/900000\) would imply a fixed-amplitude
inverse bound of 900000 by a second Neumann estimate. A proof of that
condition and the strong-radius estimates must use the same actual
chart and background. The coefficient neighborhood alone supplies
neither that proof nor a time of residence.

## Verification and next duration inputs

The [frozen specification](RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_SPEC_2026-11-30.md),
[rational bound calculation](../../../Analysis/MasterTests/outputs/rtau_compatible_inverse_neighborhood_v1_20261130/receipt.json)
and [separate mean transport and finite-row audit](../../../Analysis/MasterTests/outputs/rtau_compatible_inverse_neighborhood_audit_v1_20261130/receipt.json)
give 6/6 and 5/5 checks, with 947 and 949 pinned inputs and exact
replays. The audit detects the mean correction under coordinate
transport, the frozen weighted normalization error, and the missing
off-auxiliary charge term. The spatial criteria use the estimates
derived above.

The next quantities are a reference-state drift bound for the direct
coefficient distance and fixed-complement mismatch, and a strong
projected inverse cap. They need to be combined with the uniform
Galerkin projection and mixed evolution rates before using this
criterion to bound how long the physical solution stays inside it.
Numerical duration, uniqueness and physical EFT validity remain open.
Review DEFERRED, `physics_pass=false`, `gate_effect=NONE`.
