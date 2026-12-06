# A09.2 prepared weak canonical reconstruction from measured lapse-flux coefficients

This redoes the spatial input estimate used upstream of the ordinary, potential and finite work. It uses the prepared projected inverse and original momentum mean. It applies on the registered prepared slice in the native coordinate, including the compatible restriction with both charges. Rule-9 review is deferred. \(\texttt{physics\_pass=false}\), \(\texttt{gate\_effect=NONE}\).

## Bound the projected source before solving

Use an adapted weak source input of size \(d\) as in the [reference-rate owner](RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md). This includes free configuration and metric moduli, free momentum, corrected density, the two independent clock/auxiliary source fields, clock mean, and weighted eliminated momentum means. Hold the transverse trace and mean-free clock unknowns fixed. That owner gives the original weighted external momentum estimate \(\|\delta\pi_e\|_2\le4096d\). Use the original fixed slot factors with coordinate norm cost at most 16 in the spatial norms at issue. In the native coordinate this puts the full external \(\delta\pi_o\) below \(10^5d\), the configuration and supplied constant clock field below \(32d\) in \(H^1\), and each external fast field below \(16d\) in its declared norm. The lifted constant clock field has no gradient derivative. The factor 32 allows for the free metric embedding as well as the supplied mean. Do not add the external momentum estimate again after the projected solve except as this fixed external term.

The [prepared primitive](RES001_RTAU_PREPARED_PRIMITIVE_GAINS_V1_REPORT_2026-12-04.md) supplies local bounds over the whole native periodic domain for the canonical density differential
\[
 M\,\delta\Sigma_{\rm ext}
 = R_q\delta q+R_dD_z\delta q-u_c^{\mathsf T}\delta\pi_o
 -D_z\big(F_q\delta q+F_dD_z\delta q+F_\pi\delta\pi_o\big)-\Sigma_o\delta M .
\]
The divergence acts in \(H^{-1}\), so its input needs only \(L^2\). The inverse measure \(M^{-1}\) is bounded by four as an \(H^1\) multiplier, and hence by four on the dual space. This follows at the prepared slice from \(N,v\in(0.99,1.01)\) and their first derivative bounds of \(0.02\). The canonical compensations in the density target are retained. Use cap 16 on the transported \(T_{\xi,*}\) and two on \(\alpha_*\) in the original adapted norm, as in the reference-rate owner. The native target has at most the conversion cost 16. Adding the external trace contribution to that target gives a source in \(H^{-1}\) below \(2\cdot 10^6d\). In particular neither the derivative of external momentum nor a large analytic bound for the derivative of the action is required.

The native auxiliary input is the projected density row
\[
 Q_0[-v\delta Z-(\delta v) Z-D_z((\delta V)D_z\psi)] .
\]
At the prepared diagonal metric, the maps \(\delta v=\tfrac12 v\,\mathrm{tr}(h^{-1}\delta h)\) and \(\delta V=\delta(vh^{zz})\) have \(H^1\) gains below 32 each from the component sum configuration norm. Indeed \(v,V,h^{-1}\) have pointwise norms below two in these components, and their first spatial derivatives have magnitude below one. Equivalently one may use the cofactor formula for \(V\). The background \(D_z\psi\) has value plus first derivative below one from the prepared high static clock norm and fixed Jacobian. Together with \(|Z|<1\) and \(|v|<2\), the raw auxiliary source costs less than \(10^4d\) in \(L^2\). The transported clock mean remains in the trace input and the original auxiliary mean residual is retained by the projected extension.

## Actual anchor inverse and scope

Apply the [prepared raw projected inverse](RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md) of norm below 50 in the same \(H^{-1}\times L^2_0\) sum. Then \(\|f\|_{H^1}+\|\chi_0\|_{H^2}<2\cdot10^8d\). The projected reconstruction of the eliminated momenta from these two fields and the trace injection has gain below \(10^6\) by the [original weighted Green and momentum construction](RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md). With the fixed external terms included, the native reconstructed fields \((\delta q,\delta\pi_o,\chi)\) in \(H^1,L^2,H^2\) have joint norm below \(3\cdot10^{14}d\). The result respects the original charge convention. A perturbation without its supplied finite data is a different input to the map.

The measured static density row is therefore enough for a much smaller spatial lift at this event. This estimate precedes the inverse of the two periodic energy changes and the affine potential lift. Those steps must still be measured or bounded in the same norm. The result is not a new global energy equivalence or a propagated solution error. The chart transition remains uncertified.
