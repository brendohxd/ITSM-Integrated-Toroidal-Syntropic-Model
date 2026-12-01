# A09.2 exact strong clock and momentum reconstruction

30 November 2026. The projected auxiliary equation can be integrated
exactly at finite amplitude. The resulting clock field and the
three eliminated canonical momenta obey explicit strong displacement
bounds in the trial metric, free fields and original mean data.
This reduces the projected implicit reconstruction to one scalar
trace equation. The original auxiliary and longitudinal means and
the two charges remain finite residuals.

## Ball and geometry

Use the [fixed adapted nonlinear chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md).
Let \(d_0\) be the sum of the \(H^3_x\) component norms of the
supplied ordinary configuration change (including the trial trace
and metric moduli), \(H^2_x\) component norms of the free canonical
momentum change, \(H^3_x\) changes in \(Z,\pi_\psi\), and absolute
clock mean and original eliminated momentum mean changes. Use
\(\ell^1\) for vectors of component norms and mean coordinates.
The ball about the exact root has \(d_0\le10^{-8}\).
An estimate between two inputs on this ball uses \(d_0\) for
their distance when a pair is under discussion.

At the anchor \(h_*=\operatorname{diag}(e^{2\lambda},e^{2\lambda},
\bar a^2)\). The analytic prepared derivatives
\(|D_z^j\lambda|\le1/13000\) through order three and
\(D_x=J^{-1}D_z,\ D_zJ/J=D_z\lambda,\ J^{\pm1}<1.001\)
bound each metric entry's \(H^3\) deviation from the identity
below \(1/2000\). For example, the third derivative of \(\lambda\)
in the adapted coordinate contains
\(J^{-3}(\lambda_{zzz}-4\lambda_z\lambda_{zz}+2\lambda_z^3)\).
The exponential chain uses the four bounds for the value and
derivatives of \(2\lambda\), with the periodic Bessel weights.
Thus the whole ball fits a maximum entry bound \(d_h=3/5000\)
on \(h-I\). The same profile gives
\(\|\rho_J-1\|_{H^2}<0.001\) for the anchored weight \(\rho_J=1/J\).

Use the scalar \(H^3\) product constant 32 and \(H^2\) constant 16
from the [strong inverse owner](RES001_RTAU_STRONG_PROJECTED_INVERSE_V1_REPORT_2026-11-30.md).
The determinant and each cofactor differ from their constant
identity values by norms bounded by
\[
 3d_h+6(32)d_h^2+6(32)^2d_h^3,\qquad
 2d_h+2(32)d_h^2 ,
\]
respectively. Their derivative bounds per maximum \(H^3\) entry
variation are obtained by differentiating these majorants.
For a scalar power \((1+a)^p\), \(p\in\{1/2,-1/2,-1\}\),
use coefficients of magnitude at most one and \(32\|a\|_{H^3}<1\).
Its deviation from one is at most \(\|a\|/(1-32\|a\|)\) and
its derivative bound is \((1-32\|a\|)^{-2}\).
Combining them for \(v=\sqrt{\det h}\),
\(V^{-1}=v/\operatorname{cof}_{zz}(h)\) and \(h^{-1}\) gives

| Map | \(H^3\) deviation from the constant value | Lipschitz bound per maximum metric-entry \(H^3\) change |
|---|---:|---:|
| \(v\) | \(0.003\) | 5 |
| \(V^{-1}\) | \(0.004\) | 12 |
| Each entry of \(h^{-1}\) | \(0.004\) | 10 |

These conditions permit arbitrary small admissible mixed metric
perturbations in the fixed planar chart.

## Exact finite-amplitude clock integration

Write \(Q_0=1-\langle\cdot\rangle_x\) and let \(P\) be the
ordinary periodic zero-mean primitive. With \(A_-=-vZ-D(V D\psi)\),
set
\[
 B=-P Q_0(vZ),\qquad
 c=-\frac{\langle V^{-1}B\rangle}{\langle V^{-1}\rangle},
 \qquad T=V^{-1}(B+c).
\]
Then \(\langle T\rangle=0\) and \(D(V T)=-Q_0(vZ)\).
For the prescribed clock mean \(m\) and fixed normalized clock
weight \(\omega\), write
\[
 \Psi(q,Z,m)=m+P T-\langle\omega P T\rangle .
\]
Here \(m\) includes the anchor mean. Both the ordinary and original
transported scalar mean have \(\|\omega\|_2<2\).
This is the unique periodic solution of \(Q_0 A_-=0\) with the
supplied mean. Its unprojected residual is exactly
\(R_{\rm aux}=-\langle vZ\rangle_x\). The operation therefore
preserves the compatibility equation for the original mean.

Since \(\|Z\|_{H^3}<0.002\), one has \(\|B\|_{H^3}<0.003\)
and \(|c|<1/80000\) on the ball. For two states write
\(H=\max_{ij}\|\Delta h_{ij}\|_{H^3}\) and
\(S=\|\Delta Z\|_{H^3}\). The product and primitive give
\(\|\Delta B\|_{H^3}\le2S+H\). The mean-free \(B\) makes
\[
 |\Delta c|\le0.01\|\Delta B\|_{H^3}+0.05H,
 \qquad \|\Delta T\|_{H^3}\le2\|\Delta B\|_{H^3}+2H .
\]
The primitive and final mean adjustment give
\(\|\Delta\Psi\|_{H^4}\le|\Delta m|+24(S+H)\).

## Original weighted momentum reconstruction

Use \(W=\operatorname{diag}(1,1,2)\),
\(A=W^{-1}h^{-1}\), \(L=\langle\Omega A\rangle\), and
\[
 j_0=\pi_F\cdot Dq_F+\pi_\psi D\Psi,\quad
 v_m=e_z P_\rho j_0-\ell,\quad
 \ell=-V_{\rm frame}^z\pi_V,\quad
 e=A(v_m+L^{-1}(\eta-\langle\Omega A v_m\rangle)).
\]
The primitive is \(P_\rho j_0=P(j_0-\rho_J\langle j_0\rangle)\).
In particular \(\langle\Omega e\rangle=\eta\), the two transverse
rows are exact and the remaining original local momentum
residual is \(-e_z\rho_J\langle j_0\rangle\).

Use \(A_0=W^{-1}\) for the constant comparison. The metric entry
bounds give multiplication norms below two for \(A\) and three for
\(A^{-1}\) on \((H^2)^3\) in the component sum norm, and a difference
norm \(480H\) for \(\Delta A\).
Since \(\|\Omega-I\|\le(1.001)^2-1\) and \(\|\Omega\|\le2\),
the resolvent at \(A_0\) gives \(|L^{-1}|_1<3\).
\(\|P_\rho\|_{H^2\to H^2}<2\).
Let \(d\) include the full \(H^4\) reconstructed clock difference
alongside ordinary configuration, free and clock momenta, and
\(\eta\) differences from \(d_0\). The prepared groups give
\(\|\pi_F\|_{H^2,1}<8,\|q_F\|_{H^3,1}<9,\|\pi_\psi\|_{H^2}<1\),
\(\|D\Psi\|_{H^2}<1,\|V_{\rm frame}^z\|_{H^2}<1\).
Hence \(\|\Delta j_0\|_{H^2}\le144d\) and
\(\|\Delta\ell\|_{H^2,1}\le128d\), giving
\(\|\Delta v_m\|_{H^2,1}\le500d\).

For two full reconstructions use the exact identity
\[
 g=(A_1-A_2)A_2^{-1}e_2+A_1(v_{m,1}-v_{m,2}),\qquad
 e_1-e_2=g+A_1 L_1^{-1}(\eta_1-\eta_2-\langle\Omega g\rangle).
\]
Initially apply this with the actual root as the second state, where
\(\|e_*\|_{H^2,1}<3.5\). The resulting Lipschitz cap
\(13(480\cdot3\cdot4+2\cdot500)+6<100000\) and \(d\le25d_0\)
put \(\|e_1\|_{H^2,1}<4\) throughout the ball. The same identity
then gives the pairwise bound \(100000d\). This avoids a bound on
the constant computed using a large independent bound on \(v_m\).

The combined reconstructed displacement satisfies
\(R\le 3000000d_0\) in the norm of the
[reconstructed field allowance](RES001_RTAU_FIXED_COEFFICIENT_LIFT_V1_REPORT_2026-11-30.md).
Thus an input displacement of at most \(10^{-24}\), **with the trial
trace counted as input**, meets the \(R\le10^{-17}\) criterion for
the seven fixed-complement distances. The two mean corrections
and all canonical current sources enter this estimate.

## Scalar trace solve and verification

Substitute these exact maps into
\(\Sigma_o-\Sigma_{o,*}-w_*-T_{\xi,*}(\pi_\psi-\pi_{\psi,*})
-\alpha_*D(\Psi-\psi_*)\). This is the one remaining projected
equation for the transverse trace. Its root derivative is
\(\mathbb A_{11}-\mathbb A_{12}\mathbb A_{22}^{-1}\mathbb A_{21}\).
This follows by differentiating the exact projected auxiliary
equation with \(Z\) and the mean fixed. The trace component of the
already verified strong joint inverse with right side \((r,0)\)
gives an \(H^1\to H^3\) inverse cap 15142920 for this Schur operator
at the root. The original finite residuals still have to be solved.

The [specification](RES001_RTAU_STRONG_CLOCK_MOMENTUM_LIFT_V1_SPEC_2026-11-30.md),
[majorants](../../../Analysis/MasterTests/outputs/rtau_strong_clock_momentum_lift_v1_20261130/receipt.json)
and [separate non-diagonal periodic and Schur controls](../../../Analysis/MasterTests/outputs/rtau_strong_clock_momentum_lift_audit_v1_20261130/receipt.json)
give 7/7 and 5/5 checks with 971 and 973 pinned inputs. Both replayed
byte for byte. The fixture keeps a nonzero original auxiliary
mean and detects a nonperiodic clock slope when the weighted
constant is omitted.

A uniform nonlinear derivative bound for the reduced trace and
the finite residual solve is needed to remove the supplied-trace
condition. The independent source-chart radius, uniform evolution
rates, time of residence, uniqueness and physical validity remain
open. Review DEFERRED, physics_pass=false, gate_effect=NONE.
