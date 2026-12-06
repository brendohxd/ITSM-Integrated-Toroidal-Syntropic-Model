# A09.2 lower joint inverse and directional reconstruction

5 December 2026. Use the registered prepared branch, trace and original three finite rows, fixed charges, weighted means and source normalization in the [joint shape graph](RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md). Retain the same lapse, shift and action-rate reconstruction as the [mixed secant calculation](RES001_RTAU_MIXED_SECANT_BUDGET_V1_REPORT_2026-12-05.md). Bound the two chain-rule terms separately on the registered lower graph of radius \(10^{-310}\), subject to its inherited positive charge and reconstruction conditions.

## Trace and finite shape inverse

Let \(\Phi=(S,G)\) denote the original residual with projected trace output in \(H^1\), and put \(A=S_f,\ B=S_y,\ C=G_f,\ E=G_y\) at the anchor. The lower source-column cap is \(\|D\|\le 9\cdot10^{10}\), with the clock mean removed. The [prepared higher joint owner](RES001_RTAU_PREPARED_HIGH_JOINT_CAP_V1_REPORT_2026-12-04.md) proves \(BD=0\) for these same paired columns and their attached canonical density sources, and supplies the lower trace inverse cap \(1.45\cdot10^8\) and pure-trace finite residual cap 20 in the lower solution norm. The original identity \((E-CA^{-1}B)D=I\) therefore gives \(ED=I\). For the trace and finite residuals \((r,g)\), the inverse is

\[
f=A^{-1}r,\qquad y=D(g-CA^{-1}r).
\]

Its lower sum-norm gain is bounded by \(1.45\cdot10^8+9\cdot10^{10}(1+20\cdot1.45\cdot10^8)<10^{21}\). Away from the anchor use the actual joint derivative, with the original complement fixed. The inherited residual Hessian cap \(10^{121}\) and supplied-trace displacement at most \(2\cdot10^{-310}\) give a Neumann ratio at most \(2\cdot10^{-168}\). Thus the inverse on the complement is bounded by \(2\cdot10^{21}\) on this graph. No off-anchor identity \(BD=0\) is needed.

## Directional bound

Write \(z(k)\) for the chart and \(\mathscr A(z)\) for the reconstructed rate. The twice-differentiated constraint gives

\[
D^2z[h,v]=-\bigl(D\Phi(z)|_{\mathrm{comp}}\bigr)^{-1}D^2\Phi(z)[Dz\,h,Dz\,v].
\]

With \(\|Dz\|<2\), this bounds \(\|D^2z\|\) by \(8\cdot10^{142}\). In the weak output coordinates, apply the fixed repair and readout gain \(64\cdot10^{61}\) and the predictor bound \(\|v\|\le 10^3\). The reconstruction term \(D\mathscr A\,D^2z[h,v]\), with \(\|D\mathscr A\|\le 2\cdot10^{300}\), is below \(10^{511}\|h\|\). The ambient action-rate Hessian term, with \(\|D^2\mathscr A\|\le16\cdot10^{530}\), then dominates the sum. Integrating along the fixed-coordinate kernel secant gives a total weak bound \(10^{598}\|k-k_p\|\), down from \(10^{659}\|k-k_p\|\).

Under the same hypothetical favorable work embedding and uniform prepared forward gain, the resulting rate-times-segment upper bound is \(10^{341}\). The separate differentiated-defect contribution remains bounded by \(10^{110}\) under those assumptions. These envelopes do not close the first overlap. They quantify the remaining proof obstruction and give no lower bound on the physical error. A direct derivative estimate for the actual rate and a compatible differentiated-source lift remain open, as do moving-domain work, propagated strong error and residence through \(t=0.05\).

[Receipt](../../../Analysis/MasterTests/outputs/rtau_prepared_directional_reconstruction_v1_20261205/receipt.json). Review DEFERRED, physics_pass=false, gate_effect=NONE.
