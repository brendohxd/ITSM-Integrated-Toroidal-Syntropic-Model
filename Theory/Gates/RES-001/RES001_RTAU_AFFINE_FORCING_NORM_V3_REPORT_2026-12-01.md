# A09.2 term-wise affine potential and mixed energy bounds

1 December 2026. On the original certified mixed energy domain, resolving
the separate operator bounds reduces the forward forcing cap from
\(10^{8600}\) to \(10^{307}\), and the recomposed homogeneous rate
cap from \(10^{28202}\) to \(10^{19557}\).
The rate still prevents validation of the full recentered segment.

## Held-component potential

Put \(Y=0\) in the full spatial reconstruction and retain
\(u_\perp=(o,\zeta,\mathfrak m_\delta)\). Use its input sum norm
\(d_\perp\). Integrate the fixed free gradients with their given constants,
add the clock mean and fixed moduli, and retain the independent momentum
and auxiliary inputs. The direct momentum reconstruction uses
\(P_A\), the normalized weighted primitive and the original prescribed
mean. The [projected and Green maps](RES001_RTAU_PROJECTED_GREEN_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md)
give the projector cost 111. The induced direct field gain can be
rounded to \(10^8\) in the raw weak product. This includes the
coordinate pullbacks and follows from the fixed gradient integrator,
the \(10^5\) momentum column, and the stated original weighted constants.
The affine constraint source keeps the trace compensation, local
Legendre variation, divergence of the improvement and the auxiliary
density row, with both original range defects as in the homogeneous
calculation. The source bound is
\[
 10^4(2\cdot10^{18}+10^9+10^{16}+10^{31})10^8 d_\perp
 < 10^{45}d_\perp .
\]
The four entries bound the ordinary local partial, improvement,
volume product with the background density, and the remaining
auxiliary and clock coefficient group. The last uses the force branch
Cauchy estimates and the cap \(10^6\) for the geometric auxiliary
source. The factors of 100 twice cover the weak products and sums.
The factor \(10^8\) also covers the direct corrected-density and
auxiliary inputs with their prescribed normalizers.

The [raw weighted potential owner](RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md)
gives the raw projected inverse cap 51 and a sufficient injection cap
\(10^6\) for the recovered trace and mean-free clock. The full field
gain is at most \(10^8+10^6(51)10^{45}\).
For a given reconstructed physical variation the action material
gain is \(128(1+2\cdot10^{23})\); the determinant and stiffness
time-rate variation costs \(10^6\) times one plus this gain. The
explicit flux and local source in the potential owner then fit
\(10^4(10^{12}+10^5)^2\) times one plus the log-rate gain.
Here \(10^{12}\) bounds the geometric and kinematic coefficients
and \(10^5\) the force, advection and clock multipliers. Products
fit this envelope in the weak divergence form, with \(\chi\in H^2\),
the volume variation, the full \(J_*,R_*\), and the normalized
rank-one source mean retained. Applying the weak Green bound \(10^5\)
and two loose raw/adapted factors 128 yields
\[
 \|\Phi^P(0,u_\perp)\|_{H^1}<10^{125}d_\perp .
\]
In particular an inverse tested only on the homogeneous \(Y\) column
does not bound the output for a finite-partner input.

## Forcing and homogeneous energy work

For the forward map use the homogeneous transported potential
norm below five, and include the two weights \(j=bN\) and
\(a=N/(vF_{pp})\). Their multipliers and inverse multipliers fit
\(10^{60}\) in the adapted norm by the positive proper branch,
metric and lapse bounds and the first spatial derivatives of
the force partials. Apply both periodic changes and the existing
square-root energy equivalence, and retain the original finite
coordinates. The previous extraction bound 32 then gives a
forward multiplier below \(10^{307}\). For time intervals within
a common certified domain this gives an unamplified forcing
integral below \(10^{-127}\) using the previous integrated
physical residual bound.

In the reverse direction use \((I+\mathcal C)^{-1}\), whose
transported norm is below five, with the improved affine
bound and both periodic inverse changes. The incoming
physical norm recovery cap \(10^{370}\) suffices.
In the [full mixed energy](RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md)
use this cap in the source work with the original
\(10^{19000}\) source bound, leaving all diagonal, time-change,
and finite work present. The [finite equations](RES001_RTAU_MIXED_FINITE_PARTNER_ENERGY_V1_REPORT_2026-12-01.md)
also accept the smaller recovery constant. This yields the
recomposed homogeneous rate cap \(10^{19557}\) on the old
domain and under the same smooth compatibility assumptions.
At the recentered segment length the new rate times duration
is still \(10^{19156}\). The bound therefore supplies a useful
direction for improving constants, with physical stability
and numerical residence left open.

The first affine rounding failed to cover the full product.
A subsequent audit required symbolic expansion before comparing
two equal factorizations. Both failed receipts are preserved.
The [corrected calculation](../../../Analysis/MasterTests/outputs/rtau_affine_forcing_norm_v3_20261201/receipt.json)
passed 6/6 and the [separate control](../../../Analysis/MasterTests/outputs/rtau_affine_forcing_norm_audit_v3_20261201/receipt.json)
passed 5/5. Both replayed byte for byte. The dominant remaining
loss is the source estimate, especially the differentiated
weighted potential in the second force equation. Test its
symmetric energy work directly before applying separate
operator-norm products. Comparison across the larger graph
and strong error recovery remain open.
Review DEFERRED, physics_pass=false, gate_effect=NONE.
