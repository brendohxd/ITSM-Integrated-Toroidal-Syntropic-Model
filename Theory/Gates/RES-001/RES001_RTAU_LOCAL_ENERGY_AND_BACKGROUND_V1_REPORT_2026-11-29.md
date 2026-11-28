# Local R-tau energy test and a sufficient background regularity bound

29 November 2026. A09.2. The local physical-gradient energy moves
the quadratic high/low term from the graph coefficient rate into
the variation of the reciprocal force equation. Its leading
matrix element is unchanged on the registered compatible packets.
For the graph energy, a separate stronger background gives an
explicit sufficient bound at perturbation regularity \(H^1\).
The stronger background's existence and persistence remain open.

The [contract](RES001_RTAU_LOCAL_ENERGY_AND_BACKGROUND_V1_SPEC_2026-11-29.md)
uses the actual prepared coefficients and the
[opposite-frequency packets](RES001_RTAU_FAST_CUBIC_CORRECTION_V1_REPORT_2026-11-29.md).

## Local energy and the reciprocal force equation

Use the actual normalization \(a_\phi=1/L_{\dot\psi\dot\psi}\),
\(v=\sqrt{\det h}\), \(g=bNv\), \(\kappa=h^{zz}\),
\(d=g\kappa\), \(P=-D(v\kappa D)\), \(L=v^{-1}P\).
Write \(\omega=\sqrt{\kappa a_\phi d}\). The existing
[local derivative weight](RES001_RTAU_COUPLED_REGULARITY_V2_REPORT_2026-11-19.md)
gives the doubled energy

\[
 E_\ell[F]=\langle F,H_0 F\rangle+
             \langle DF,\omega H_0 DF\rangle,\qquad
 H_0=\operatorname{diag}(g,a_\phi),\quad F=(Z,\xi).
\]

It acts in the physical force coordinates. The lower weight
retains the periodic means. Freeze the probes at the prepared
instant, and vary the energy's time derivative under the reciprocal
equation \(F_t=(L(a_\phi\xi),-L^*(g Z))\), with the geometry
variation and the force-mass rate from the original action.
This subtotal includes both variation of the weight and variation
of the reciprocal generator.

Let \(G_0=(0,\xi_0)\) be the fixed low force probe in the compatible
lift. In cell 2 use the previous phase gradient
\((D\theta)^2=\omega^{-1}\) and amplitude \(\beta\). The high probe
has \(Z_-=\beta e^{-in\theta}/n\) to leading order. The background
packet on the other branch has
\(\xi_+=i\omega\beta e^{in\theta}/(n\kappa a_\phi)\) to leading
order. With \(a_\Pi=\partial_{\Pi_\psi}a_\phi\), one obtains

\[
 \delta a_\phi = \frac{i a_\Pi\omega\beta}{n\kappa a_\phi}
                    e^{in\theta}+R_a .
\]

The smooth finite-rank corrections and the clock-gradient and metric
inputs give \(\|R_a\|_{H^3}=O(n)\), with \(O(n^{-2})\) in \(L^2\).
In particular the total \(\delta a_\phi\) is \(O(n^{-1})\) in
\(L^\infty\). The interval branch and exact compatible lift are as in
the cubic test. The available \(H^1\) geometry rates are uniformly
bounded, while the force-mass rate variation is \(O(n)\) in \(L^2\).
Since exactly one derivative falls on each probe in the local
weight, its entire coefficient-rate matrix element is \(O(n)\)
on the high/low pair. Terms from a variation of the energy weight
against the original reciprocal generator are also \(O(n)\);
the rate of the high probe is \(O(n^2)\) in \(H^1\), multiplied
by \(O(n^{-1})\) coefficient variation.

The varied generator acting on the low momentum contains
\(L((\delta a_\phi)\xi_0)\) in its first row. Applying the energy's
external derivative gives the leading term
\(-\kappa D^3((\delta a_\phi)\xi_0)\). Geometry variations of the
divergence and the reverse \(Z\)-to-momentum row do not contain this
third derivative of \(\delta a_\phi\). Their contributions are
\(O(n)\) or smaller: the metric variation has its first three
derivatives controlled by the compatible elliptic lift, the lapse
variation by the clock configuration, and the low field and its
weights are smooth. Terms involving the part \(R_a\) are \(O(n)\)
in the required differentiated equation. The leading generator
matrix element is

\[
 \left\langle D Z_-,\,\omega g\,D L((\delta a_\phi)\xi_0)\right\rangle
    =i n^2\left\langle \frac{g a_\Pi}{a_\phi}\beta^2\xi_0\right\rangle
       +O(n).
\]

Brackets here are the complex bilinear extension of the real
form. The coefficient is nonzero by the strict rate enclosure on
the support and the choice of \(\xi_0\). It equals the graph
coefficient in the preceding cubic test, after putting its
normalized low input \(g_0=\sqrt{a_\phi}\xi_0\). Expanding
\(L(a_\phi\xi)\) shows that the order-zero spatial multiplier
\(-(\kappa D^2a_\phi+\ell D a_\phi)\xi\), with
\(\ell=D(v\kappa)/v\), is essential here. Dropping it falsely
removes the leading variation on the low probe.

This decides the local reciprocal subtotal. Other action,
reconstruction and moving-domain contributions in the full
linearized evolution can still enter a combined calculation.

## Sufficient graph bound on a separately supplied background

Let \(V_\Delta=v\kappa\), \(r=\sqrt g/v\), \(s=\sqrt{a_\phi}\).
The two graph blocks use \((m,o)=(r,s)\) and \((s,r)\) respectively.
At fixed physical fast fields let \(p=j F_i\), with \(j=bN\) or
\(a_\phi\) for the two blocks. In this potential variable the
interpolation infimum uses the squared norms

\[
 L_t(p)=\|p/m\|_2^2,\qquad
 G_t(p)=L_t(p)+\|oP p\|_2^2
\]

with fixed domains \(L^2\) and \(H^2\), respectively. Both
positive periodic kernels remain present. On a smooth supplied
background with uniform positive coefficients, let
\(\nu=\inf V_\Delta\),
\(C_P=(1+\sqrt2)/\nu+\|D V_\Delta\|_\infty/\nu^2\)
and let \(C_e=(\sum_{n\in\mathbb Z}(1+n^2)^{-1})^{1/2}\).
The prior elliptic bound and Poincaré give
\(\|p-\langle p\rangle\|_{H^2}\le(C_P+\nu^{-1})\|Pp\|_2\).
Product differentiation therefore gives

\[
\begin{aligned}
 \|\dot Pp\|_2
 &\le (C_P+\nu^{-1})
    (\|\dot V_\Delta\|_\infty+C_e\|D\dot V_\Delta\|_2)
      \|Pp\|_2 ,\\
 \Gamma_{m,o}
 &=\|\dot m/m\|_\infty+\|\dot o/o\|_\infty
   +\frac{\|o\|_\infty}{\inf o}
      (C_P+\nu^{-1})(\|\dot V_\Delta\|_\infty
                           +C_e\|D\dot V_\Delta\|_2).
\end{aligned}
\]

At fixed \(p\), the absolute derivatives of \(L_t,G_t\) are
bounded by \(2\Gamma_{m,o}\) times their respective values.
Integrating the finite-time comparison transfers the same
relative bound to each quadratic interpolation infimum and then
to its integral. This uses simultaneous bounds for both norms and
does not differentiate a moving operator domain. The resulting
graph form \(Q_{m,o}(p)\) satisfies
\(|\partial_t Q_{m,o}(p)|\le 2\Gamma_{m,o}Q_{m,o}(p)\)
at fixed \(p\). From the
[frozen graph equivalence](RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_REPORT_2026-11-28.md),
write \(c\|p\|_{H^1}^2\le Q_{m,o}(p)\le C\|p\|_{H^1}^2\),
where \(c=\alpha_m/\|m\|_\infty\) and \(C=\beta_m/\inf m\).

At fixed physical field there is also \(\dot p=\eta p\),
\(\eta=\dot j/j\). The form Cauchy–Schwarz inequality and the
periodic \(H^1\) product bound therefore give the sufficient
coefficient drift constant

\[
 K_{m,o}
 =2\left[\Gamma_{m,o}+
   \sqrt{C/c}\,(\|\eta\|_\infty+C_e\|D\eta\|_2)\right].
\]

For smooth perturbative solutions of the reciprocal block, its
instantaneous generator is skew in its graph metric and supplies
zero to the energy derivative. Thus the doubled fast graph energy
obeys \(E_g'\le\max K_{m,o}\,E_g\), with an additive source bounded
by the product of the graph norms of state and source, times two.
This is an a priori estimate for that subsystem on a supplied
background and does not bound a coupled source automatically.

## Spatial regularity sufficient for the actual rate identities

At a compatible background with \(q\in H^3\), canonical momenta
in \(H^2\) and \(Z\in H^3\), within the certified positive Legendre
branch, the material rates are \(H^2\) by composition in the
full Legendre map. The periodic shift gradient is \(H^2\) from
its weighted primitive, so the shift is \(H^3\) after retaining
its harmonic part. This gives \(q_t\in H^2\) and \(D\psi_t\in H^1\)
in the original fixed chart. The compensated other-action
density uses at most two spatial derivatives of the configuration
and one of canonical momentum, so is \(H^1\).

In the [actual clock current](RES001_RTAU_ACTUAL_FORCE_PAIR_V1_SPEC_2026-11-05.md)
the flux pieces \(S\Pi_\psi\), \(M F_s\), \(d D Z\) and \(-2\beta d ZD\psi\)
are \(H^2\) under these hypotheses, and the local regulator and density
pieces are at least \(H^1\). Therefore \(\Pi_{\psi,t}\in H^1\),
and the exact Legendre chain gives \(a_{\phi,t}\in H^1\).
The lapse and spatial geometry rates also supply all terms of
\(K_{m,o}\). This gives a concrete background-to-perturbation
regularity split. A proof that the stronger background exists
over a nonzero interval, transports every constraint and charge,
and controls the ordinary and mixed source terms is still required.

The exact identities pass 6/6. The separate Fourier and positive
graph controls pass 6/6. The numerical graph control uses
manufactured positive coefficients. It supports the implementation
checks, while the continuum bounds follow from the proof above.
R-tau UNADOPTED. Review DEFERRED. physics_pass=false. gate_effect=NONE.

- [Calculation receipt](../../../Analysis/MasterTests/outputs/rtau_local_energy_and_background_v1_20261129/receipt.json)
- [Separate audit receipt](../../../Analysis/MasterTests/outputs/rtau_local_energy_and_background_audit_v1_20261129/receipt.json)
