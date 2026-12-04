# A09.2 material-rate and canonical-current differences

This comparison uses the original R-tau planar equations on a shared compatible chart. It supplies two-state source estimates in physical Sobolev variables on a bounded smooth branch. `physics_pass=false`, `gate_effect=NONE`. Rule-9 review is deferred.

## Reconstruct the material metric rate from canonical data

Use the normal material rates \(Y\) of the ordinary sector and the exact affine Legendre row \(\pi_o=M_oY+B_o\), where \(M_o\) and \(B_o\) are the local coefficient and offset after expressing the original rates in the normal convention. Here \(M_o\) is the full ordinary local Legendre block in that convention. This equation includes the frame slots and their mixed terms. With \(E_h\) the metric-slot extraction, use \(U=NE_hY\), where \(E_h\) includes the fixed rate convention (for a metric slot \(K_{ij}\), this is \(2K_{ij}\)). The material metric rate in coordinate time is \(U=h_t-\mathcal L_S h\). The shift cancels in the material definition, while the original reconstructed lapse still multiplies the rate. Exact subtraction gives
\[
 \Delta U=N_xE_hM_{o,x}^{-1}(\Delta\pi_o-\Delta B_o-\Delta M_o\,Y_p)
       +\Delta N\, E_hY_p .
\]
Let \(c\) be a common \(H^2\) multiplication constant for the finite-dimensional products in these slots. Then
\[
\|\Delta U\|_{H^2}\le \|E_h\|\left[c^2\|N_x\|_{H^2}\|M_{o,x}^{-1}\|_{H^2}
 (\|\Delta\pi_o\|_{H^2}+\|\Delta B_o\|_{H^2}+c\|Y_p\|_{H^2}\|\Delta M_o\|_{H^2})
 +c\|\Delta N\|_{H^2}\|Y_p\|_{H^2}\right].
\]
This is an instantaneous difference estimate. It requires no time derivative of lapse, shift or momenta. The lapse uses the [original fixed-charge mean reconstruction](RES001_RTAU_CLOCK_MEAN_ELIMINATION_V1_REPORT_2026-12-01.md), including its finite mean. The offset uses first ordinary gradients, so \(\Delta q_o\in H^3\) suffices. Pointwise invertibility alone does not bound \(\|M_o^{-1}\|_{H^2}\). Given a uniform inverse bound on a smooth bounded coefficient set, spatial derivatives satisfy \(D(M_o^{-1})=-M_o^{-1}(DM_o)M_o^{-1}\) and its differentiated identity, giving an \(H^2\) multiplier from the supplied \(H^2\) coefficients.

For the eliminated momenta use the [original chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md), \(e=A(v_m+k_m)\), and put \(H=\langle\Omega A\rangle\). Its finite equation gives
\[
 H_x\Delta k_m=\Delta\eta-\langle\Omega_x A_x\Delta v_m+\Delta(\Omega A)v_{m,p}\rangle-\Delta H\,k_{m,p}.
\]
Apply the mean bound and then the product inequality to \(\Delta e=A_x(\Delta v_m+\Delta k_m)+\Delta A(v_{m,p}+k_{m,p})\). The difference of the longitudinal primitive is controlled from \(\Delta j_0\in H^1\) by a gain of one derivative, with the transported defect profile and its mean retained. In particular
\[
 \Delta(\pi_\psi s)=\pi_{\psi,x}\Delta s+\Delta\pi_\psi s_p
\]
enters this primitive at \(H^1\). Its \(H^2\) contribution to the eliminated momentum therefore only costs a fast \(H^1\) difference. This uses the original finite inverse and the normalized primitive. A bound on the free ordinary momentum alone without its reconstruction would miss this term.

## Canonical fast current after subtracting its second derivative

Write the original momentum rate as \(dD^2 Z+B_\pi\), where
\[
 B_\pi=(Dd)DZ+D(S^z\pi_\psi-MF_s-2\beta dZs)
   +\beta M(E-\Sigma)-\beta L_{\rm reg},\qquad
 L_{\rm reg}=b_{\rm reg}MZ^2/2-d(DZ)s+\beta dZs^2.
\]
The difference of \((Dd)DZ\) has the \(H^1\) bound
\[
 C_1(\|d_x\|_{H^2}\|\Delta Z\|_{H^2}+\|Z_p\|_{H^2}\|\Delta d\|_{H^2}).
\]
The difference of the other divergence terms is controlled in \(H^1\) by their flux differences in \(H^2\). In particular the Legendre map \(F_p(p,s,q)=\pi_\psi/v\) gives a smooth local \(H^2\) map for \(F_s\) and \(E\) on the positive branch where \(F_{pp}\) is bounded away from zero. The reconstructed \(M,d,S^z\) differences are required in \(H^2\). The density term requires the actual \(\Delta\Sigma\) in \(H^1\), and the explicit regulator terms require at most \(\Delta Z\) in \(H^2\). All product differences follow by the telescoping product identity in the [two-state material owner](RES001_RTAU_MATERIAL_DIFFERENCE_V1_REPORT_2026-12-04.md) norms. The additional coefficient-difference term from the principal part is \(\Delta d,D^2Z_p\), bounded by \(C_1\|\Delta d\|_{H^1}\|Z_p\|_{H^3}\). The same differentiated-order accounting applies to the corresponding \(\Delta c\,D^2\pi_{\psi,p}\) term in the clock equation.

Consequently these rows need at most fast \(H^2\) differences after separating the displayed leading pair, provided the ordinary \(H^3/H^2\) differences, original lapse, shift, density and finite reconstruction obey the stated norms. The material metric rate is no longer an independent input once the reconstructed canonical slots are controlled. This establishes the relevant spatial order of these source comparisons. What remains is a quantified reconstruction bound in the propagated norm, including the finite projection terms, and the forced estimate for the differentiated coupled error. No numerical chart residence claim follows.
