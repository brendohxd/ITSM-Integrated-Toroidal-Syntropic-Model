# A09.2 uniform actual clock and auxiliary background rates

1 December 2026. The original clock configuration, canonical clock
momentum and auxiliary background velocities have quantitative strong
norm caps throughout the certified compatible spatial neighborhood.
This gives a uniform bound on the actual clock and auxiliary part of
the action vector field, with original shift and regulator terms.
The coupled vector field derivative and residence estimates are open.

## Prepared ordinary and clock data

Use the [full compatible spatial chart](RES001_RTAU_FINITE_COMPATIBLE_RADIUS_V1_REPORT_2026-11-30.md)
and [prepared spatial bounds](RES001_RTAU_PREPARED_SOBOLEV_CAPS_V1_REPORT_2026-11-30.md).
The 32-cell calculation evaluates the twelve normalized ordinary rates
\(u=(U+B D_xN)/N\), \(U=q_t-\mathcal L_S q\), and the actual
force \(F\) and partial \(F_s\) (\(s=D_x\psi\)).
Here \(B\) has its original frame lapse-gradient slots.
It retains all components of the shift derivative and uses the
physical slot factors in the frozen adapted chart. For example
the original longitudinal frame component includes
\(-\beta\gamma a^{-2}D_z\psi\) before conversion. The force slope
partial transforms by \(J\) and is evaluated at fixed proper rate.
The outward upper caps on the exact prepared state are
\[
 \max_i\|u_{i,*}\|_{H^2}<8,\quad
 \|F_*\|_{H^2}<1,\quad \|(F_s)_*\|_{H^2}<1 .
\]
The outward dyadic values for these groups are stored individually.
For \(p_*=(\partial_t\psi_*-S^z_*D_z\psi_*)/N_*\),
the original clock profile and certified shift through order three
give \(\|p_*\|_{H^3_x}<1\). The raw lapse inverse is bounded by
1.002 and its first three raw derivatives by 0.002 here using
the analytic clock profile. The conversion uses
\(D_x=J^{-1}D_z\) in every derivative, including its first- and
second-derivative corrections at third order.

## Transfer to all compatible states in the source ball

Use \(r_x=10^{-441}\) from the compatible chart, with projected
source displacement bounded by \(2r_x\). The
[scalar trace solve](RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md)
has a numerical uniform source-to-\(H^3\) trace Lipschitz bound.
Multiply the resulting supplied-field displacement by the exact
[clock and momentum reconstruction cap](RES001_RTAU_STRONG_CLOCK_MOMENTUM_LIFT_V1_REPORT_2026-11-30.md).
This gives a combined strong reconstructed field displacement
below \(10^{-340}\), also allowing the independent \(Z,\pi_\psi\)
displacements. The componentwise norm is used in the estimates
below. The usual Hilbert norm of a single component is unchanged.

For the ordinary rates use \(u=H^{-1}(\pi_o-P_0)\) in the
original normalized Legendre map of the scalar trace owner.
On this neighborhood the multiplier inverse of \(H\) is at most
twice its prepared multiplier bound. For fields \(q,q_*\)
the difference equation has the exact right side
\[
 \pi_o-\pi_{o,*}-[P_0(q)-P_0(q_*)]-[H(q)-H(q_*)]u_* .
\]
The assembly includes the spatial gradients in both coefficients.
The derivative bounds for \(H,P_0\) follow by Cauchy on the
same \(10^{-5}\) complex configuration ball used for spatial trace
solvability. The product with the prepared \(u_*\) uses the
component upper multiplier cap \(16\cdot8\).
The calculated \(\|u-u_*\|_{H^2}\) cap per component is below one.

For the clock and force, use the pointwise analytic maps
\((h,V_{\rm frame},s,\pi_\psi)\mapsto(p,F,F_s)\) on the clock
input box of radius \(10^{-48}\) from the finite-compatible proof.
Their sup bounds are below \(10^4\) there by the explicit force
and \(p\)-branch estimates. Cauchy bounds up to four component
derivatives on the inner box are \(10^4(8/10^{-48})^4\).
These bounds are local in the pointwise input values. The branches
on adjacent spatial points agree locally because the original
scalar equation and its simple root select the same analytic
solution. For a composition difference integrate the first input
derivative on the segment, then use the spatial chain rule
through order three. If the sum of the input \(H^3\) norms is at
most 100, its \(H^3\) multiplier costs at most
\(32\cdot8(1+200)^3\) times the pointwise derivative bound.
The resulting difference norms are below one, in \(H^3\)
for \(p\) and in \(H^2\) for \(F,F_s\).
Thus in the actual compatible neighborhood
\[
 \|u_i\|_{H^2}<9,\quad
 \|p\|_{H^3}<2,\quad
 \|F\|_{H^2},\|F_s\|_{H^2}<2,\quad
 \|Z\|_{H^3}<0.002,\quad
 \|\pi_\psi\|_{H^3}<1,\quad
 \|\psi\|_{H^4}<0.001 .
\]

## Physical rates with weighted periodic shift

Write \(v=\sqrt{\det h}\), \(V=vh^{zz}\), \(K=h^{-1}\),
\(W=\operatorname{diag}(1,1,2)\), \(M=Nv\), \(d=bNV\).
The geometry bounds give multiplier caps two for \(N,v,v^{-1},V\)
and \(\gamma\), a matrix row and column cap two for \(h,K\), and
\(\|\langle K\rangle^{-1}\|_\infty<2\).
They follow from the near-identity geometry of the strong lift
and the small clock profile. Since \(U=Nu-B DN\),
the material rate cap is 26 per \(H^2\) component.

For \(c=(U_{xz},U_{yz},U_{zz})\) the actual
[weighted shift](RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md)
uses the constant \(c_0=\langle K\rangle^{-1}\langle K W^{-1}c\rangle\)
and \(DS=K(c_0-W^{-1}c)\). The modulus rate is retained by this
weighted solve. It gives component \(H^2\) cap 260 for \(DS\).
The autonomous harmonic is fixed at its prepared value, with
magnitude below one from the prepared shift and adapted drift.
The primitive including that harmonic gives \(\|S^i\|_{H^3}<521\).
The metric rate \(h_t=U_h+\mathcal L_S h\) has component cap
\(C_h=26+16(521)+4(260)\) in \(H^2\), retaining both index terms
of the metric Lie derivative. Thus \(\|v_t/v\|_{H^2}\le3C_h\)
and \(\|V_t\|_{H^2}\le14C_h\) from the determinant and inverse
metric differentials.

For \(\psi_t=Np+S^zD\psi\) use the \(H^3\) product. Differentiate
the full auxiliary equation on the exact compatible graph:
\[
 Z_t=-(v_t/v)Z-v^{-1}D(V_t D\psi+V D\psi_t).
\]
Both evolving geometry terms enter. For the clock momentum use
the [original current](RES001_RTAU_ACTUAL_FORCE_PAIR_V2_REPORT_2026-11-05.md)
in its adapted form
\[
 \begin{split}
 (\pi_\psi)_t&=D(S^z\pi_\psi-MF_s+dDZ-2\beta dZ D\psi)
                  +\beta M(E-\Sigma_o)-\beta L_{\rm reg},\\
 L_{\rm reg}&=b M Z^2/2-d(DZ)D\psi+\beta d Z(D\psi)^2,\qquad
 E=p\,\pi_\psi/v-F .
 \end{split}
\]
This formula uses the combined spatial regulator on the full
planar metric, since its spatial inverse slot is \(h^{zz}\).
The other-sector lapse Euler identity supplies \(-\beta M\Sigma_o\)
and leaves the regulator lapse term. The anchored density equation
on the projection graph bounds \(\Sigma_o\) in \(H^1\) using its
prepared value \(\rho_*+E_*+bZ_*^2/2\) and the retained clock
compensations. The flux products are in \(H^2\).
The resulting uniform estimates are

| Actual background rate | Spatial norm | Upper cap |
|---|---|---:|
| Clock configuration \(\psi_t\) | \(H^3_x\) | 21 |
| Auxiliary \(Z_t\) | \(H^1_x\) | 6000 |
| Canonical clock momentum \((\pi_\psi)_t\) | \(H^1_x\) | 9000 |

The [specification](RES001_RTAU_UNIFORM_FAST_BACKGROUND_RATE_V1_SPEC_2026-12-01.md),
[calculation](../../../Analysis/MasterTests/outputs/rtau_uniform_fast_background_rate_v1_20261201/receipt.json)
and [separate gauge and current audit](../../../Analysis/MasterTests/outputs/rtau_uniform_fast_background_rate_audit_v1_20261201/receipt.json)
give 5/5 and 5/5 checks with 989 and 991 pins.
Both replayed byte for byte. The exact fixtures test omission of
the two auxiliary geometry rates, the regulator lapse source and
the weighted shift constant.

These caps hold on the known small spatial ball and supply the
clock and auxiliary part of the coupled bound. The uniform
ordinary Euler and corrected-density rates, the mixed energy
derivative and finite-cutoff recovery constants remain required
for numerical residence and a quantified coupling error.
Review DEFERRED, physics_pass=false, gate_effect=NONE.
