# A09.2 reconstructed-field bound for the fixed constraint complement

30 November 2026. In the frozen adapted coordinate, a strong
reconstructed-field displacement of at most \(10^{-17}\) in the
declared sum norm implies all seven small coefficient-distance
conditions of the fixed-complement estimate. The bound uses the
actual R-tau ordinary momentum map on the continuum prepared root.
It is a sufficient spatial bound in normalized variables.

## Ordinary material-rate block on a certified box

Use the twelve independent ordinary material rates
\(U=q_t-\mathcal L_S q\) and canonical \(\pi\). Use the original
R-tau action route with the combined clock-spatial regulator. Its
regulator and force have no ordinary temporal momentum. The full
action remains necessary for their canonical Euler contributions
and the constraint and evolution equations.

At fixed configurations and gradients, the ordinary momentum map
\(\Pi(q,D_zq,U)\) is affine in \(U\). The extrinsic curvature
uses \(U_h/(2N)\), the frame rate uses
\((U_V+\gamma h^{iz}D_zN)/N\), and the three scalar rates use
\(U_A/N\). The actual ADM, frame, canonical scalar and current
alignment terms are at most quadratic in these velocities.
Their coefficients are independent of \(U\).
The lapse \(N=\exp(-2\psi/5)\) and its retained derivative enter
the two field-input partials of the ordinary Legendre map.

The calculation takes a whole-circle hull of 32 interval cells,
using the exact-root enclosures for the material rates. It pads each
raw configuration and gradient component by \(10^{-7}\) on either
side. Evaluate \(H=\Pi_U\) and
\(B=D_{(q,D_zq)}\Pi|_{U_*}\) on that box. The midpoint inverse is
used only as a numerical preconditioner \(C\). Outward evaluation of
\(\|I-CH\|_\infty\) gives less than 0.011546. The inverse bound
\(\|C\|_\infty/(1-\|I-CH\|_\infty)\) is below 7 and the row-sum bound
on \(B\) is below 2. On the original exact root every retained
component of \(|U_*|\) is below 3.

For a neighboring raw input, denote by \(d_z\) the maximum of the
pointwise component differences of \(q,D_zq,\pi\) from the exact root.
At a given spatial point hold \(U_*\) fixed along the field-input
segment. Affinity gives the exact relation
\[
 H(q,D_zq)(U-U_*)=(\pi-\pi_*)-
   [\Pi(q,D_zq,U_*)-\Pi(q_*,D_zq_*,U_*)].
\]
Hence \(\|\Delta U\|_{\infty,\mathrm{slots}}\le21d_z\).
The box bound uses the inverse of the full ordinary temporal block,
with its actual metric and frame couplings.

## Transfer to the original fixed-complement tolerances

Use
\[
 R=\|q_o-q_{o,*}\|_{H^3_x}
   +\|\pi_o-\pi_{o,*}\|_{H^2_x}
   +\|\psi-\psi_*\|_{H^4_x}
\]
for **reconstructed** fields, with original moduli and all finite mean
components included in their physical fields. The shell of auxiliary
and independent clock momentum conditions from the
[fixed-complement owner](RES001_RTAU_FIXED_COMPLEMENT_V1_REPORT_2026-11-30.md)
is inherited.

For the frozen Jacobian \(dx=Jdz\), a configuration of slot power
\(r\in\{-2,-1,0,1\}\) is \(q^{\rm ad}=J^r q^{\rm raw}\) and its
canonical density is \(\pi^{\rm ad}=J^{-1-r}\pi^{\rm raw}\).
Retain the gradient correction
\[
 D_zq^{\rm raw}=J^{1-r}D_xq^{\rm ad}
                  -rJ^{-r-1}(D_z J) q^{\rm ad}.
\]
From the pinned \(\lambda\) profile, \(J,J^{-1}<1.001\) and
\(|D_zJ|<0.001\). The normalized Sobolev sup embedding with constant
two then gives \(d_z\le8R\), including the scalar clock.

The raw metric box has eigenvalues in \((0.9,1.1)\) and the lapse
is above 0.9, so \(|M_{\rm raw}^{-1}|<2\). Its derivative row norm in
the raw config slots is below 32 using
\(M_{\rm raw}^{-1}=\exp(2\psi/5)(\det h)^{-1/2}\) and
\(\delta\log\det h=\operatorname{tr}(h^{-1}\delta h)\).
Since \(U^{\rm ad}/M_{\rm ad}=J^{r+1}U^{\rm raw}/M_{\rm raw}\),
the prepared-to-neighbor differences of \(b_m,U_r/M,U_{v_c}/M\)
are each bounded by
\[
 3\cdot 2(2\cdot21+3\cdot32)\,8R=6624R .
\]
This bound keeps the same coordinate and shift-normalized velocity
convention as the four-column inverse.

For the remaining coefficients use the adapted metric itself.
On \(R\le10^{-17}\) its inverse spectral norm is below two and the
anchor \(\|D_x h_*\|_{L^2,F}\) below one, by the explicit prepared
diagonal profiles. The adapted metric Frobenius displacement is
bounded by \(2R\) in \(H^3\) and \(4R\) in sup norm. The resolvent
gives \(\|A-A_*\|_\infty\le16R\). For
\(a=(\det h)^{-1/2}=v^{-1}\) the first and second Frobenius
derivative norms on the segment are bounded by 4 and 10. This
follows by differentiating the trace formula above with
\(a<2,\|h^{-1}\|<2\). Therefore
\(\|\Delta a\|_{L^2}\le8R\) and
\(\|D_x\Delta a\|_2\le4\cdot2R+10\cdot4R\).
Use \(\|\Delta a\|_{H^1}\le64R\).
The two undifferentiated scalar \(H^1\) differences are at most \(R\).
At \(R\le10^{-17}\) the largest of these seven caps is below \(10^{-13}\).

## Verification and scope

The [frozen specification](RES001_RTAU_FIXED_COEFFICIENT_LIFT_V1_SPEC_2026-11-30.md),
[outward ordinary Legendre calculation](../../../Analysis/MasterTests/outputs/rtau_fixed_coefficient_lift_v1_20261130/receipt.json)
and [separate mixed-metric and affine control](../../../Analysis/MasterTests/outputs/rtau_fixed_coefficient_lift_audit_v1_20261130/receipt.json)
test the stated coefficient lift. The primary run passes 5/5
checks with 965 pinned inputs and the separate audit passes 6/6
with 967. Both receipts replayed byte for byte. The audit checks the original
nonzero lapse-gradient chain, affine rate inversion, the reservoir
row, and both canonical and gradient coordinate factors. It uses the
stored outward caps \(7\) and \(2\) to sharpen the main receipt's
deliberately looser \(10^{-19}\) allowance to \(10^{-17}\).

This supplies the displacement criterion for the fixed-complement
tolerances. The full projected/energy coefficient conditions, the
conversion from an independent source-chart displacement to \(R\),
and uniform evolution constants over the same chart require separate
estimates. Numerical duration, uniqueness and physical clearance
remain open. Review DEFERRED, physics_pass=false, gate_effect=NONE.
