# A09.2 numerical higher joint inverse at the prepared root

The three fixed shape correction columns fit a source norm cap
\(5\times10^{12}\) at the higher spatial order, including their
original weighted means. Combined with the extra-order projected
inverse, the prepared trace-and-shape inverse on its original
complement has a sum-norm cap \(2\times10^{24}\).

## Higher source bounds for the original columns

Use the [fixed complement owner](RES001_RTAU_FIXED_COMPLEMENT_V1_REPORT_2026-11-30.md)
and the [original four profiles](RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_REPORT_2026-11-30.md).
The new 32-cell outward enclosure gives upper caps of 10 for the
group of five material ratios in \(H^3\), 40 for the sine profile
in \(H^3\), 0.01 for the two source gradients in \(H^2\), 0.01
for \(\rho_J-1\) in \(H^2\), and 2 for the diagonal momentum
matrix in \(H^3\). The measured values are tighter than these rounded
inputs. Keep the adapted component weights used by the previous owner.

For a free momentum profile \(p_F\), its longitudinal source is the
product with the original field gradient. Its \(H^2\) norm is bounded
by \(16\cdot40\cdot0.01\). Use the original \(P_\rho\) primitive
and normalization. Its \(H^2\to H^3\) cap of four follows from the
mean subtraction and Fourier multiplier. Then the eliminated momentum
is bounded by \(32\cdot2\cdot4\cdot16\cdot40\cdot0.01<1639\)
in \(H^3\), using the diagonal multiplier. Retain its finite weighted
mean with norm below twice this cap. The attached density source
is the original fixed-geometry material contraction, with cap
\(32\cdot10(40+1639)\) in \(H^3\). A sum cap of \(10^6\) covers
each momentum column. The original auxiliary column is \(1/v_*\),
bounded by two already in \(H^3\), with the other sources zero.

Apply the prepared residual-to-amplitude cap 450000 to the same four
columns, target the three shape rows with zero clock-charge residual,
then remove the scalar clock mean as in the [joint shape owner](RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md).
Even allowing a factor three for mean removal gives
\(3(3\cdot10^6+2)450000<5\cdot10^{12}\).

## Joint assembly at the prepared root

The fixed momentum columns were constructed with unchanged ordinary
configuration and clock, exactly reconstructed eliminated momentum,
and their actual other-action density variation supplied as the
independent density source. The projected trace variation therefore
vanishes on each. In the auxiliary column \(v_*\delta Z=1\) is
removed by the projected auxiliary equation, but its original finite
auxiliary residual remains. Its projected clock and trace variations
vanish. Changing the free scalar clock mean has no effect on the
projected trace row. Consequently \(B_sD_s=0\) at the prepared root
for this specific source-column map. This identity concerns the original
paired columns, including their density sources. It is not used at a
displaced point.

For the exact block solve take \(f=A^{-1}r\) and
\(y=D_s(g_s-CA^{-1}r)\). On the projected trace solution, the pure
trace contribution to the original auxiliary and longitudinal residuals
is bounded by 20 times the lower solution norm, from the fixed
complement owner's 0.1 and 17 bounds. The pure trace has zero phase
variation at the prepared trace section. The lower inverse is below
\(1.45\times10^8\). Thus the combined trace and source gain is
bounded by \(10^{24}+5\cdot10^{12}(1+20\cdot1.45\cdot10^8)<2\cdot10^{24}\).
This uses the higher cap for \(f\) and the lower cap for the finite
functional. The original clock charge and lapse are reconstructed
after the shape solve, with the off-auxiliary current retained.
The stated inverse cap is for trace and shape coordinates before
that reconstruction.

The prepared finite and projected inverse estimates now use the
higher norm together. A displaced inverse still needs a bound on the
variation of the original joint derivative and a higher norm bound
for the full predictor direction. No trajectory, chart renewal, or
residence through \(t=0.05\) is established here.

[Interval receipt](../../../Analysis/MasterTests/outputs/rtau_high_finite_columns_v1_20261204/receipt.json).
Review DEFERRED, physics_pass=false, gate_effect=NONE.
