# A09.2 weak time rate of the eliminated momentum remainder

30 November 2026. The actual planar momentum constraint determines the
time derivative of its eliminated-momentum remainder in \(L^2\) from
the weak free-momentum rate, the \(L^2\) configuration rate and the
three original mean rates. This is a constraint-map component of the
material metric calculation on compatible supplied data.

## Nonconformal canonical split

In the original planar chart let \(B\) be the field part of the spatial
Lie generator multiplying \(D S^i\). Let \(\pi\) denote full background
canonical momentum with the action's coordinate-density convention.
The differentiated momentum constraint reads
\[
 D(B^\mathsf{T}\delta\pi+(\delta B)^\mathsf{T}\pi)
   = e_z\rho,\qquad
 \rho=\delta\pi\cdot Dq+\pi\cdot D\delta q,\qquad
 e_z=(0,0,1)^\mathsf{T}.
\]
The three eliminated momenta are those paired with \(h_{xz},h_{yz},h_{zz}\),
with independent symmetric components counted once. For these
configurations the Lie-gradient columns are \(h_{xi},h_{yi},2h_{zi}\).
Thus \(B^\mathsf{T}\delta\pi=E\delta\pi_E+F f\),
\(E=h\,\operatorname{diag}(1,1,2)\), \(f=\delta\pi_{\rm free}\).
The remaining block \(F\) keeps every free canonical component.
At the conformal event this reduces to the previously verified
three scalar equations, including the longitudinal source and the
full variation of the field-dependent generator.

Set \(U=E^{-1}\), \(A=-UF\), \(r=\delta\pi_E-Af\),
\(K=-(\delta B)^\mathsf{T}\pi\), and \(\ell=Dq_E\). Then
\[
 \rho=\rho_0+\ell\cdot r,\qquad
 \rho_0=f\cdot(Dq_{\rm free}+A^\mathsf{T}\ell)+\pi\cdot D\delta q.
\]
The \(r\) term is part of the longitudinal constraint even when its
operator norm is small.

## Normalized rate solve

Write \(\langle\cdot\rangle\) for ordinary periodic averaging and
\(P=D^{-1}(1-\langle\cdot\rangle)\) for the fixed-coordinate zero-mean
primitive. Define
\[
 H=\langle U\rangle^{-1},\qquad
 J y=U(y-H\langle Uy\rangle),\qquad
 \eta=\langle\delta\pi_E\rangle .
\]
Where \(h\) is positive, \(\langle U\rangle=
\operatorname{diag}(1,1,1/2)\langle h^{-1}\rangle\) is invertible.
Solving the integrated equation and its original mean gives
\[
 r=J K+JP(e_z\rho)+UH(\eta-\langle Af\rangle).
\]
This formula acts on the compatible image, including
\(\langle\rho\rangle=0\). In the weak derivative the zero mode of the
original longitudinal equation and the global charge constraints must
still be transported.

Let \(\mathcal K r=JP[e_z(\ell\cdot r)]\). Differentiating the fixed
coordinate integral equation gives
\[
 \begin{aligned}
 (I-\mathcal K)r_t={}&J_t K+J K_t+J_tP(e_z\rho)\\
 &+JP[e_z(\rho_{0,t}+\ell_t\cdot r)]\\
 &+(UH)_t(\eta-\langle Af\rangle)
    +UH(\eta_t-\langle A_t f+A f_t\rangle).
 \end{aligned}
\]
Here \(H_t=-H\langle U_t\rangle H\) enters both \(J_t\) and \((UH)_t\).
The right side contains \(f_t\) and \(\delta q_t\) as inputs and contains
no eliminated momentum rate. In particular the \(r_t\) contribution
to \(\rho_t\) is on the left. Dropping it can change the rate even
when the prepared feedback is small.

On the supplied stronger branch \(A,U\in H^2\) or better and \(A_t,U_t
\in H^1\) or better, \(\pi_t\in L^2\), and \(\ell_t\in H^1\) suffice
for the estimate. Given \(\delta q\in H^1\), \(\delta q_t\in L^2\),
\(f\in L^2\), \(f_t\in H^{-1}\), and finite \(\eta_t\), one has
\(K_t\in L^2\) and \(\rho_{0,t}\in H^{-1}\). The contribution
\(\pi\cdot D\delta q_t\) uses the bounded \(H^1\) multiplier on \(H^{-1}\).
The contribution \(\pi_t\cdot D\delta q\) lies in \(L^1\subset H^{-1}\).
The free rate in \(\langle A f_t\rangle\) is paired with \(A\) in
\(H^1\). The primitive maps \(H^{-1}\) to \(L^2\) with norm at most
\(\sqrt 2\) in the normalized periodic Bessel norms. Hence the displayed
right side is bounded in \(L^2\) without differentiating an arbitrary
\(L^2\) momentum. Where \(\|\mathcal K\|_{L^2\to L^2}<1\) the bound
for \(r_t\) is the right-side norm divided by \(1-\|\mathcal K\|\).

## Prepared feedback bound and evidence

On \(h=\exp(2\lambda)I\), \(\lambda=\cos z/13000\), only the \(h_{zz}\)
entry contributes to \(\ell\). With \(c=(1-2/13000)^{-1}\) one has
\[
 \|U\|_\infty\le c,\quad \|H\|\le 2c,\quad
 \|\ell\|_\infty\le 2c/13000,\quad
 \|\mathcal K\|\le c(1+2c^2)\,2c/13000<0.0005 .
\]
This gives an inverse norm below \(2000/1999\) at the prepared event.
On a supplied nonconformal continuation one can use
\(\|U\|_\infty(1+\|H\|\|U\|_\infty)\|\ell\|_\infty<1\) as a sufficient
criterion. No time extension of the prepared bound is assumed.

- [Calculation receipt](../../../Analysis/MasterTests/outputs/rtau_weak_momentum_remainder_rate_v1_20261130/receipt.json)
  includes the exact nonconformal tensor contractions and outward
  rational feedback cap.
- [Independent periodic audit](../../../Analysis/MasterTests/outputs/rtau_weak_momentum_remainder_rate_audit_v1_20261130/receipt.json)
  checks a nonconformal solution and detects both a missing feedback rate
  and a missing original mean rate.

Next apply this \(L^2\) rate to the ordinary Legendre remainder and
derive the companion weak rate of the gradient trace remainder from
the moving trace equation, with its range and mean. The full material
metric lift, coupled \(H^1\) estimate and physical time window remain
open. Review DEFERRED. physics_pass=false, gate_effect=NONE.
