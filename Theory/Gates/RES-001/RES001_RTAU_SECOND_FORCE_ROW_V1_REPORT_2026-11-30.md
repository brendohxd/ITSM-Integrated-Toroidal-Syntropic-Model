# A09.2 second canonical force row and its remaining weak coefficient rate

30 November 2026. The full canonical clock momentum row splits into
the reciprocal divergence, advection, an \(H^1\) remainder and an
explicit ordinary-to-force multiplier on the supplied mixed domain.
Its time derivative contains a coefficient that is still too weak
for the existing second periodic transformation estimate.

## Exact canonical split

Use \(D=\partial_z\), \(v=\sqrt{\det h}\), \(M=Nv\),
\(\kappa=h^{zz}\), \(V=v\kappa\), \(s=D\psi\), \(j=b_{\rm reg}N\),
and \(d=jV\). The background momentum is \(\pi=v F_p\), with
\(F\) the full force function of proper clock rate \(p\), \(s\), and the
remaining fields. Write \(E=pF_p-F\), \(\xi=\delta\pi\),
\(\zeta=\delta Z\), \(\chi=\delta\psi\), and \(\sigma=\delta S^z\).
The regularized current being varied is
\[
 \pi_t=D(S^z\pi-MF_s+dDZ-2\beta dZs)
   +\beta M(E-\Sigma)-\beta L_{\rm reg},\quad
 L_{\rm reg}=b_{\rm reg} MZ^2/2-d(DZ)s+\beta dZs^2 .
\]
The Legendre response gives
\(\delta F_p=\xi/v-F_p\delta v/v\) and hence
\(\delta E=p(\xi/v-F_p\delta v/v)-F_sD\chi-F_q\delta q\).
Let \(\mathcal F_q\delta q\) denote the local field part of
\(\delta(MF_s)\) after solving the proper clock variation at fixed
\(\xi,D\chi\), with the lapse and measure included. Let
\(d_q\delta q=\delta d\), including its lapse contribution.
Define
\[
 C_s=-M(F_{ss}-F_{sp}^2/F_{pp})-2\beta dZ,\qquad
 C_q=(DZ-2\beta Zs)d_q-\mathcal F_q .
\]
With \(b_{\rm adv}=S^z-NF_{sp}/F_{pp}\), the full variation is
\[
 \begin{aligned}
 \xi_t={}&D(b_{\rm adv}\xi)+D(V D(j\zeta))
  +D(\pi\sigma+C_sD\chi+C_q\delta q)
  -\beta M w+C_\zeta\zeta+Q_{\rm loc},\\
 C_\zeta={}&-\beta D(ds)-\beta b_{\rm reg}MZ-\beta^2 ds^2,\\
 Q_{\rm loc}={}&\beta\delta M(E-\Sigma)
       +\beta M(\delta E-T_\xi\xi-\alpha D\chi)\\
    &-\beta\big[b_{\rm reg}Z^2\delta M/2+
          (-DZ\,s+\beta Zs^2)\delta d+
          (-dDZ+2\beta dZs)D\chi\big].
 \end{aligned}
\]
Here \(\delta\Sigma=w+T_\xi\xi+\alpha D\chi\) is the inherited
compensated other-action source. The term \(-\beta M w\) has the
same sign as the direct density column in the reciprocal-core report.
The regulator piece \(+\beta ds D\zeta\) from the local variation
combines with the \(-2\beta ds D\zeta\) in the flux. Using
\(Dj=-\beta js\), the surviving derivative is exactly the
first-derivative contribution of \(D(V D(j\zeta))\). The
remaining zeroth-order \(\zeta\) coefficient must still be carried.

## Ordinary multiplier from the three flux terms

In the fixed adapted planar gauge use \(K=h^{-1}\),
\(R=\operatorname{diag}(1,1,1/2)\) and the material metric rates
\(b_m=(U_{xz},U_{yz},U_{zz})\).
Since \(DS=K(d_*-Rb_m)\), the linearized shift is
\[
 D\delta S=K(\delta d_*-R\,\delta b_m)-K(\delta h)DS,\qquad
 \delta d_*=\langle K\rangle^{-1}
        \langle K R\,\delta b_m+K(\delta h)DS\rangle .
\]
The weighted constant enforces periodicity. The reconstructed shift
itself retains its harmonic input. A representation in original
coordinates uses the existing tensor and derivative pullbacks and
transports the original means. In the fixed adapted gauge,
\(D\sigma=W_S o+r_S\), where \(W_S\) is the longitudinal component
of \(-KR(U_o)_{xz,yz,zz}\) from the ordinary material velocity
injection. The constant, metric variation, and Legendre tail together
give \(r_S\in H^1\) under the supplied bounds.

Use the full auxiliary relation
\(\zeta=-\kappa D^2\chi-\ell D\chi+A_h\),
\(\ell=DV/v\), and \(A_h=Q_h D\delta h+P_h\delta h\), with
\(Q_h=-\kappa s N_h\), \(N_h\delta h=\delta V/V\).
As \(D\delta q=L_o o+r_q\), with \(L_h=(L_o)_h\), this gives the
ordinary multiplication term in the \(\xi\) equation
\[
 W_{\xi,o}=\pi W_S+C_q L_o+\frac{C_s}{\kappa}Q_h L_h-\beta M e_w,
\]
where \(e_w\) selects \(w\). The other terms from \(D(C_sD\chi)\)
contain \(\zeta,D\chi,\delta h,r_q\) with \(H^1\) bounds. Derivative
coefficients in \(D(C_q\delta q)\) and \(D(\pi\sigma)\) multiply
\(H^1\) configurations or the reconstructed shift. Thus they are
also \(H^1\) on the supplied background. \(D(b_{\rm adv}\xi)\)
contributes its original zeroth-order divergence term. On multiplying
the complete row by \(a_\phi\) for the potential, the lower ordinary
row in the mixed estimate is \(a_\phi W_{\xi,o}\). It belongs
with the earlier direct-density column and is not counted twice.
The \(H^1\) rate of the first-row geometry potential gives its
additional contribution on the stated weak-rate hypotheses.

## Exact weak time-rate issue

The multiplier is spatially \(H^1\) or better under the supplied
stronger background. Its time derivative contains
\[
   a_\phi (D Z_t)\,d_q L_o .
\]
The remaining parts of this multiplier use \(Z_t\), rather than
\(D Z_t\), or the bounded rates of the actual shift, Legendre and
geometry coefficient rows. At the conformal prepared event, the
transverse trace gives \(\delta d=d f\) and the leading trace
gradient from the original longitudinal frame momentum is
\(-\gamma\,\delta\pi_{V^z}/a^3\). Thus the displayed differentiated
coefficient is present in that column with factor
\(-a_\phi d\gamma/a^3\), which is nonzero on the positive branch.

The background estimates so far give \(Z_t\in L^2\). They do
not give \(D Z_t\in L^2\). The second periodic transformation
uses \(P^2:L^1\to H^1\) for its time term. A generic weak derivative
of an \(L^2\) coefficient multiplied by an arbitrary \(L^2\)
ordinary input does not meet that estimate. For instance with
\(Z_t=\cos(nz)\) and \(o=\sin((n-1)z)\), \(P^2((DZ_t)o)\)
contains \((n/2)\cos z\). This is a functional-space rejection
control. The example is not an actual compatible R-tau high-mode
solution and establishes no instability.

An \(H^1\) bound on \(Z_t\) suffices for this specific multiplier-rate
step. In the supplied stronger geometry,
\(Z_t=L(Np)+[\,\partial_t-SD,L\,]\psi+S DZ\), and the last two
terms are \(H^1\). Therefore \(Z_t\in H^1\) is equivalent here to
\(Np\in H^3\) by elliptic regularity including the existing clock mean.
With \(s\in H^3\) from the original weighted auxiliary equation and
positive \(F_{pp}\), this identifies the additional background
clock-momentum derivative to propagate, or the term to cancel by a
different coupled transformation.

## Evidence and remaining scope

The [symbolic calculation](../../../Analysis/MasterTests/outputs/rtau_second_force_row_v1_20261130/receipt.json)
and [independent current, shift and Fourier audit](../../../Analysis/MasterTests/outputs/rtau_second_force_row_audit_v1_20261130/receipt.json)
each passed 5/5 and replayed byte for byte. The remaining task is
to prove a same-action rate estimate or a coupled cancellation for
the displayed term, retaining the actual constraint domain. Stronger
background persistence and the physical evolution window remain open.
Review DEFERRED. physics_pass=false, gate_effect=NONE.
