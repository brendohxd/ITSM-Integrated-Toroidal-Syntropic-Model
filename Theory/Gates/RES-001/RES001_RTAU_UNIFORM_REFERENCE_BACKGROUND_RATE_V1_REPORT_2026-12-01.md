# A09.2 uniform actual compatible background vector field

1 December 2026. The actual R-tau background vector field is uniformly
bounded in the mixed reference norm on the certified compatible spatial
ball. The bound includes ordinary material and canonical Euler rates,
the anchored corrected density, and all finite means and clock and
auxiliary rates. Its very conservative cap \(10^{129}\) is an a priori
bound for the actual vector field. A meaningful evolution interval
requires the coupled energy, cutoff recovery and error estimates.

## Ordinary Euler rate at fixed original action inputs

Use the [uniform clock and auxiliary rates](RES001_RTAU_UNIFORM_FAST_BACKGROUND_RATE_V1_REPORT_2026-12-01.md)
on the compatible kernel ball of radius \(10^{-441}\).
Use the normalized ordinary quadratic expression \({\cal L}(q,Dq,u)\)
and curvature lapse flux \(K_0(q,Dq)\) of the
[scalar trace owner](RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md).
To avoid identifying \(K_0\) with extrinsic curvature, denote the
latter by \(K_{ij}\). The frame lapse lift is \(B(q)\).
Write the ordinary Lie map as \(S^zDq+J(q)DS\).
For fixed \(q_t,N,DN,S,DS\) the ordinary part of the clock-gauge action
is \(N{\cal L}-DN\,K_0\) with
\(u=(q_t-S^zDq-J(q)DS+B(q)DN)/N\). Its canonical momentum is
\(\pi_o={\cal L}_u\). The exact local and spatial Euler arrays are
\[
 \begin{aligned}
 {\cal E}_q&=N{\cal L}_q-(DN)(K_0)_q
        +\pi_o\cdot[-J_q DS+B_q DN]+(MF+L_{\rm reg})_q,\\
 {\cal E}_{Dq}&=N{\cal L}_{Dq}-(DN)(K_0)_{Dq}-S^z\pi_o,\\
 (\pi_o)_t&={\cal E}_q-D{\cal E}_{Dq},\qquad M=Nv .
 \end{aligned}
\]
The local force and spatial regulator terms have no ordinary
\(Dq\) column. They contribute to \({\cal E}_q\), including the
\(DZ\) regulator term. On the clock gauge the original dust
action's ordinary variation vanishes on its multiplier branch.
The lapse and clock variations still carry the original matter and
regulator terms. The Euler formulas vary the original field slots,
including the modulus and off-diagonal metric slots.

Use the unital \(H^2\) multiplier norm of the scalar trace proof.
The actual \(u\) component \(H^2\) cap nine gives multiplier cap
144. The same constant, affine and Hessian ordinary coefficients
then bound \({\cal L}\) by \(10^{13}\) in multiplier norm.
This envelope also applies when \(q,Dq\) are varied independently
in complex \(H^2\) balls of radius \(10^{-5}\) about the prepared
first jets. The geometric denominators and metric, frame and scalar
gradient caps follow from the same multiplier-ball estimates.
The Cauchy bound for a partial of \({\cal L}\) at the compatible
data is \(2\cdot10^{18}\). The corresponding partials of the
curvature lapse flux and the frame lapse lift have caps
\(4\cdot10^6\) and \(8\cdot10^5\).
The force \(F\) is holomorphic with pointwise bound 100 in the
positive-branch \(10^{-13}\) box of the compatible chart.
For an ordinary configuration partial at fixed proper rate and slope,
apply the pointwise Cauchy formula through order three and the spatial
chain rule through order two. With sum input \(H^2\) norms below 100,
the sufficient bound per \(\|F_{q_i}\|_{H^2}\) is \(10^{60}\).
The explicit regulator products use the same metric, lapse and clock
norms. In particular no high derivative of \(DZ\) enters their
ordinary local row.

The normal material rate and original Lie shift give
\(\|(q_o)_{i,t}\|_{H^2}\le26+16(521)3+4(260)<30000\),
with the three mixed/longitudinal moduli included.
The products in both ordinary Euler arrays are in \(H^2\).
The sufficient per-component momentum cap is \(10^{62}\)
in \(H^1\), after the flux divergence. The bounds retain the
original gauge-fixed harmonic in the actual shift.

## General planar clock flux and anchored density

Put \(\kappa=h^{zz}\), \(p=(\psi_t-S^zD\psi)/N\),
\(s=D\psi\), \(K_{ij}=U_{h,ij}/(2N)\), and
\(K^{zz}=h^{zi}K_{ij}h^{jz}\). Use the original
[covariant normal-clock current](RES001_R4C1_RTAU_CLOCK_FLUX_V1_REPORT_2026-11-01.md).
In the fixed adapted planar chart it gives
\[
 I_t=D(IS^z+MF^z),\qquad
 F^z=bN[\kappa(ZDp-pDZ)
       +Z(\operatorname{tr}(h^{-1}K)\kappa-2K^{zz})s],
 \qquad I=M\rho .
\]
In particular the extrinsic-curvature contraction raises both indices.
The mixed-metric control checks its difference from retaining only
the diagonal extrinsic-curvature entry.
The fast owner gives \(H^2\) cap 26 for each \(K_{ij}\) and
matrix inverse multiplier bound two. Thus the displayed
extrinsic combination has \(H^2\) cap 520. With
\(\|Z\|_{H^3}<0.002,\ \|s\|_{H^3}<0.001,\ \|p\|_{H^3}<2\),
the current satisfies \(\|F^z\|_{H^2}<2\).

On the physical auxiliary row use \(\rho=\Sigma_o-E-bZ^2/2\),
\(E=pF_p-F,\ \pi_\psi=vF_p\). The original anchored reconstruction
gives \(\|\rho\|_{H^1}<140\) using the prepared density, full
force and regulator. For the time-rate retain
\[
 \begin{aligned}
 \rho_t&=I_t/M-\rho(M_t/M),\qquad M_t/M=v_t/v-\beta\psi_t,\\
 E_t&=(p/v)(\pi_\psi)_t-pF_p(v_t/v)
                        -F_{q_o}\cdot(q_o)_t-F_sD\psi_t,\\
 (w_*)_t&=\rho_t+E_t+bZ Z_t
                         -T_{\xi,*}(\pi_\psi)_t-\alpha_*D\psi_t .
 \end{aligned}
\]
The exact Legendre identity eliminates the unneeded proper-rate
acceleration. The two starred compensations are the fixed
reference-source dictionary. The weighted periodic primitive and its
original mean remain present. Its anchored coefficient caps give
sufficient norms 16 on \(T_{\xi,*}:H^1\to L^2\) and two on the
\(\alpha_*\) multiplier. Hence \(\|(w_*)_t\|_{L^2}<10^{67}\)
from the actual current, force and earlier fast-rate estimates.

## Weak reference extraction with original residuals

Use the component sum of the free configuration \(H^1\) norm, free
momentum \(L^2\) norm, corrected-density \(L^2\) norm,
independent \(Z,\pi_\psi\) \(H^1\) norms, and original finite
mean components. The fixed transverse trace removal on the prepared
section takes the difference of the two transverse diagonal slots
and retains the remaining slots. All finite moduli are included in
the configuration and the original weighted eliminated means are
\(\langle\Omega\pi_e\rangle\). Collecting their time rates and
the fixed normalized clock mean gives ambient weak-source rate
below \(10^{68}\).

To extract the actual reference velocity use
\(\ell_*=D\mathcal R(0)\), with the four original residuals
of the compatible chart, and
\[
 P_*=1-D_0(\ell_*D_0)^{-1}\ell_* .
\]
On a general weak source variation of norm \(d\), hold the trace
and mean-free clock unknowns fixed first. The differentiated periodic
momentum map uses the original weighted primitive, inverse metric and
normalizer. At the prepared point \(\|\delta j_0\|_2\le8d\),
\(\|\delta\ell_{\rm frame}\|_2\le8d\) and the contribution
\(\delta A A_*^{-1}e_*\) is bounded by \(128d\).
The inherited multiplier, primitive and constant-amplitude bounds
then give \(\|\delta\pi_e\|_2\le4096d\) for this external source.

For the external projected trace derivative, vary
\(v^{-1}[{\cal L}-\pi_o\cdot u-D\bar B]\).
The local Legendre variation is
\({\cal L}_q\delta q+{\cal L}_{Dq}D\delta q-u\cdot\delta\pi_o\).
The \(L^2\) improvement variation includes the normalizing volume,
the frame momentum and curvature first-gradient terms, so its
divergence is in \(H^{-1}\). Include the external auxiliary
variation \(-v\delta Z-(\delta v)Z-D(\delta V D\psi)\), and the
anchored trace compensation. The resulting pair of external
sources is bounded by \(10^{22}d\) in \(H^{-1}\times L^2\).
The prepared weak projected inverse cap 215 and the explicit
momentum reconstruction with the solved trace and clock put the
combined physical weak output \(H^1(q),L^2(\pi_o),H^2(\psi)\)
below \(10^{30}d\), with the other source variations included.
This accounts for the derivative through the projected solution.

The original phase and longitudinal residuals use those
reconstructed fields. The clock residual variation uses the full
\(\delta I\) from \(I=M(\Sigma_o-E-bZ^2/2)-bNZ R_{\rm aux}\),
including \(-bNZ\delta R_{\rm aux}\). For this scalar integral
the force first partials have pointwise cap \(2(100)/10^{-13}\);
their spatial multipliers at higher orders are unnecessary.
The auxiliary mean derivative and the remaining products give
\(\|\ell_*\|_{\rm weak\to\ell^\infty}<10^{50}\).
Combining the weak column cap \(10^5\) and the actual root
amplitude inverse cap 450000 gives \(\|P_*\|<10^{61}\).
On the nonlinear compatible graph \(s=x+D_0g(x)\) one has \(x=P_*s\)
identically, so its actual vector field is \(P_*s_t\).
The uniform reference rate therefore satisfies
\(\|F(x)\|_{\rm mixed}<10^{129}\) throughout the declared ball.

## Verification and remaining evolution estimates

The [specification](RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_SPEC_2026-12-01.md),
[calculation](../../../Analysis/MasterTests/outputs/rtau_uniform_reference_background_rate_v1_20261201/receipt.json)
and [separate Euler, clock-current and kernel audit](../../../Analysis/MasterTests/outputs/rtau_uniform_reference_background_rate_audit_v1_20261201/receipt.json)
give 5/5 and 5/5 checks with 995 and 997 pins. Both replayed
byte for byte. The independent controls test the two lapse and
shift derivative terms, the mixed extrinsic flux, the Legendre
density derivative and the finite source extraction.

This supplies the uniform actual reference rate before the
Galerkin energy projection. The projected rate estimate still
needs quantified mixed metric equivalence, the energy derivative
including the projection work, and the higher ordinary and fast
recovery constants. The numerical residence interval, dynamical
coupling error, uniqueness and physical EFT validity remain open.
Review DEFERRED, physics_pass=false, gate_effect=NONE.
