# A09.2 ordinary forcing in the mixed time-tangent norm

30 November 2026. On the supplied compatible general-planar branch in the
moving inverse neighborhood, the differentiated ordinary Schur flux has
an \(H^1\) remainder. The projected gradient, momentum and corrected
density equations have \(L^2\) remainders, as required by the ordinary
side of the reciprocal mixed energy. The fast constraint-induced
\(H^1\) forcing and an actual compatible evolution interval remain open.
R-tau remains unadopted. Review deferred, physics_pass=false, gate_effect=NONE.

## State and reconstruction used in the bound

Use the fixed adapted periodic chart of the
[nonlinear ordinary flux owner](RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_REPORT_2026-11-30.md).
Let \(y_o\) consist of the eight projected ordinary gradients, nine
free momenta and corrected density \(w^{[\delta]}\) at the supplied
state. Let \((\zeta,\xi)=(\delta Z,\delta\pi_\psi)\). Use
\[
 \mathcal N_\delta=\|y_o\|_2+\|\zeta\|_{H^1}+\|\xi\|_{H^1}
                       +|\mathfrak m_\delta|,
\]
where \(\mathfrak m_\delta\) carries the inherited finite mean,
modulus and harmonic data. For the time tangent these are the
differentiated original values or gauge rates. The exact original
range and charge conditions are imposed on compatible tangents.

The [moving projected reconstruction](RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md)
provides \(\delta q_o\in H^1,\ \delta\pi_o\in L^2,\ \chi=\delta\psi\in H^2\)
with norms bounded by \(C\mathcal N_\delta\). Its weak trace and strong
auxiliary targets are \(H^{-1}\) and \(L^2_0\) respectively. The free
gradient is integrated with its own mean; its derivative enters
the weak trace source in \(H^{-1}\). The eliminated momenta use the
original periodic momentum reconstruction. These uses require the
bounded inverse and the stipulated coefficient/Legendre margins.
They do not assert that the inverse persists for an unknown evolution.
Reconstruct \(\delta\Sigma=w^{[\delta]}+c_\Sigma\mathcal P\xi+\alpha D\chi\)
in \(L^2\) using the original normalized primitive \(\mathcal P\), or its
fixed pullback, with all original mean terms. The principal margin of
the ordinary Ward symmetrizer is inherited separately.

## Both smoothing currents retain their gain after differentiation

The momentum current \(c=J^\mathsf{T}\pi_o\) obeys
\[
 D\delta c=e_z(\delta\pi_o\cdot Dq_o+\pi_o\cdot D\delta q_o
                   +\xi\,s+\pi_\psi D\chi).
\]
Its right side is \(L^2\); its mean vanishes on the differentiated
original range. The mean of \(\delta c\) includes both \(J^\mathsf T\delta\pi_o\)
and \((\delta J)^\mathsf T\pi_o\) and is bounded by the reconstructed data.
For \(g=C_h:Dh-b\cdot\pi_V\),
\[
 \begin{split}
 D\delta g={}&\delta\Sigma-\delta L_\Sigma
       +(D\delta C_h):Dh+(DC_h):D\delta h\\
       &-(D\delta b)\cdot\pi_V-(Db)\cdot\delta\pi_V .
 \end{split}
\]
Here \(\delta L_\Sigma\in L^2\) by the smooth ordinary Legendre
inverse and the one-dimensional product estimate for \(D\delta q_o\)
and \(\delta\pi_o\) against supplied \(H^2\) coefficients. Both
\(\delta C_h,\delta b\) are \(H^1\). The curvature current mean
is that of \(\delta C_h:Dh+C_h:D\delta h-\delta b\cdot\pi_V-b\cdot\delta\pi_V\).
Consequently \(\|\delta c\|_{H^1}+\|\delta g\|_{H^1}\le C\mathcal N_\delta\)
with the original means retained. This argument uses the projected
inverse to bound \(\delta q_o\), so it never assumes that the trace
gradient can be bounded by its own primitive without inversion.

For the actual metric-weighted shift let \(K=h^{-1}\), \(R\) be the
inverse metric slot-factor matrix and \(b_m\) the three material
modulus slots. Then
\[
 \delta d_*=\langle K\rangle^{-1}
   \langle (\delta K)(Rb_m-d_*)+KR\,\delta b_m\rangle,\qquad
 D\delta S=(\delta K)(d_*-Rb_m)+K(\delta d_*-R\,\delta b_m).
\]
The material Legendre differential gives \(\delta b_m\in L^2\).
The mean of \(D\delta S\) is zero by this formula. The harmonic
\(\delta S\) remains a finite datum, so \(\|\delta S\|_{H^1}\) and
\(|\delta d_*|\) are bounded by \(C\mathcal N_\delta\).
Lapse normalization is differentiated using its original law,
including its finite normalization partner if supplied.

## Ordinary evolution in fixed tangent slots

The affine Schur offsets depend on the fields, the lapse and its
gradient, \((c,g)\) and the spatially constant modulus rates. Their
differentials are \(H^1\) by the bounds above and the \(H^1\) algebra.
In the Legendre/flux identity write
\[
 \delta u=U_o\,\delta Y+(\delta U_o)Y+\delta r_u,\qquad
 \delta\Phi_F=\Phi_o\,\delta Y+(\delta\Phi_o)Y+\delta r_{\Phi,1}.
\]
The first terms have the Ward principal coefficients. The two
remaining terms in each row lie in \(H^1\) with norm at most
\(C\mathcal N_\delta\). In particular they contain the moving mass,
trace section and projection. For the tangent gradient slot
\(\mathcal R D\delta q_F\), \(\delta F\) differs by \((\delta\mathcal R)X\).
Its spatial derivative is \(L^2\). Its time derivative is also
\(L^2\), since the exact material/gauge velocity differential gives
\(\delta q_{o,t}\in L^2\), while \(X_t\in H^1\) on the supplied branch.
The spatial and material derivatives of the stationary-complement
basis are included. This converts the differentiated nonlinear
coordinates to the actual tangent slots without changing the
principal Ward system.

Differentiating the projected Euler rows gives the divergences of
these \(H^1\) remainders, the advective commutators, the shift
variation and the local action terms. \(\delta S\in H^1\),
\(D\delta S\in L^2\), and background gradients and material rates are
bounded multipliers at these orders. The local regulator variation is
\[
 -\delta[(\partial_{q_o}d)s]\,DZ
           -(\partial_{q_o}d)s\,D\zeta.
\]
The second term is the identified ordinary-from-fast gradient;
if kept in the reciprocal core it is counted there once. Each part
is \(L^2\), including \(D\zeta\). Gradient and momentum forcing thus
fit the mixed energy's ordinary norm.

## Corrected density in the same norm

Use the complete
[two-step density source](RES001_RTAU_STRONG_DENSITY_L2_SOURCE_V1_REPORT_2026-11-04.md).
The raw density variation has the explicit fast derivatives
\(a_\Sigma D\zeta\) and \(N\alpha D\delta p\), where \(p\) is the proper
clock velocity. The first cancels against the clock current primitive
because \(c_\Sigma d_{\rm fast}=a_\Sigma\). The second cancels with
\(\alpha D(\chi_t-S^zD\chi)\) using exact canonical clock kinematics.
The primitive mean terms, \(c_{\Sigma,t}\), \(\alpha_t\), transport
commutator and the gauge term \(D(s\,\delta S)\) all remain. In particular
\(c_{\Sigma,t}\) only needs \(L^2\), since \(\mathcal P\xi\) is bounded
in supremum norm. The α-rate multiplier has the same \(L^2\) allowance
against \(D\chi\in H^1\); both rates come from the actual supplied
material and canonical time rates. The current and reaction remainders,
after removing those explicit derivatives, are \(L^2\) by the same
reconstructed state and action-product estimates. The Ward defect
vanishes for exact compatible background and tangent only.

Thus, in the registered ordinary slots, including the density row,
\[
 \|R_o^\delta\|_2\le C\mathcal N_\delta.
\]
The constant depends on the supplied Sobolev bounds and positive inverse
margins. This result gives no numeric time estimate. The actual same-action
time tangent uses \(\chi=\psi_t,\zeta=Z_t,\xi=\pi_{\psi,t}\) and the
differentiated original gauge and charge equations.

## Verification and next deciding calculation

The [frozen contract](RES001_RTAU_ORDINARY_MIXED_TANGENT_V1_SPEC_2026-11-30.md)
checks the differentiated constraint path against the exact direct linear
solve. The [calculation](../../../Analysis/MasterTests/outputs/rtau_ordinary_mixed_tangent_v1_20261130/receipt.json)
passed 6/6 with 843 pins; the separate
[periodic control](../../../Analysis/MasterTests/outputs/rtau_ordinary_mixed_tangent_audit_v1_20261130/receipt.json)
passed 5/5 with 845 pins. Both replayed byte for byte. The fixtures check
the algebra and omission tests; the bounds follow from the analytic
estimates above.

Next test the residual fast source in \(H^1\) after the existing
potential and reciprocal conjugation. In particular carry the
differentiated auxiliary stiffness, reconstructed shift and clock means
together with the already registered first-order cross terms. Full mixed
closure and residence in the physical-domain candidate remain open.
