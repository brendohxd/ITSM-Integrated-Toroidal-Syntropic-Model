# A09.2 nonlinear spatial constraint chart on the prepared branch

30 November 2026. Near the exact smooth prepared R-tau root,
the projected trace and auxiliary equations have a smooth nonlinear
local chart both at the mixed tangent orders and at the higher
background orders. The full original planar momentum, auxiliary
and two fixed-charge equations then define a smooth graph over
the prepared compatible tangent kernel. This uses the four actual
complement directions and includes their nonlinear acceleration
term. The chart is spatial. Uniform nonlinear time evolution and
physical interval residence remain open.
R-tau remains unadopted. Review deferred, physics_pass=false, gate_effect=NONE.

## Exact nonlinear projected map

Work in the fixed adapted chart and let the subscript \(*\) denote
the [exact prepared root](RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_REPORT_2026-11-30.md).
Write the ordinary fields as \(q_o=q_{o,*}+k+\tau_* f\), using the
prepared transverse trace section and its pointwise complement.
The three mixed/longitudinal metric moduli in \(k\) are spatial
constants. This uses a fixed trace splitting of the configuration
chart. The actual positive full metric determines all coefficient
maps evaluated at \(q_o\). Write the clock as
\(\psi=\psi_*+m_\psi+\chi_0\), with its inherited mean partner and
zero-mean \(\chi_0\) in the appropriate normalized weight.
The joint operator on the clock depends only on its spatial
derivative, so the fixed weighted zero-mean chart and the ordinary
zero-mean chart are related by an explicit constant adjustment.

The free momenta, auxiliary \(Z\), clock momentum \(\pi_\psi\),
means and density source are independent projected coordinates.
For the eliminated momentum \(e=(\pi_{xz},\pi_{yz},\pi_{zz})\)
use \(B=W h\), \(W=\operatorname{diag}(1,1,2)\),
\(A=B^{-\mathsf T}\), and
\[
 B^\mathsf T e+\ell=c,\qquad
 j_0=\pi_F\cdot Dq_F+\pi_\psi D\psi .
\]
Here \(\ell=-V^z\pi_V\) is the free frame term. Let \(\rho_J\) be
the original normalized transported longitudinal defect profile
in this fixed chart and let \(\Omega\) be the inherited mean weights.
Use the exact nonlinear extension
\[
 \begin{aligned}
 v_m&=e_z P(j_0-\rho_J\langle j_0\rangle)-\ell,\\
 k_m&=\langle\Omega A\rangle^{-1}
                   (\eta-\langle\Omega A v_m\rangle),\\
 e&=A(v_m+k_m).
 \end{aligned}
\]
The primitive \(P\) has zero ordinary mean. This produces the
specified physical mean \(\langle\Omega e\rangle=\eta\).
The resulting original local residual is
\(C=-e_z\rho_J\langle j_0\rangle\), with the transverse rows exact.
In particular \(Dq_e=0\) is used only in the adapted gauge. No
term \(\pi_\psi D\psi\) is removed from the longitudinal source.

Let \(\Sigma_o(q_o,Dq_o,\pi_o)\) be the actual normalized
other-action density of the
[other-action owner](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md).
Its local Legendre portion contains at most first ordinary gradients
and is quadratic in the shifted material velocities. The divergence
includes the frame and curvature improvement. Denote the density
source by \(w_*\) in this chart, with zero at the exact root, and set
\[
 \Sigma_{\rm tar}
  =\Sigma_{o,*}+w_*+T_{\xi,*}(\pi_\psi-\pi_{\psi,*})
                     +\alpha_*D(\psi-\psi_*).
\]
The starred coefficients are fixed anchor coefficients that select
spatial data. The actual evolving corrected-density tangent continues
to use its moving \(T_\xi(t)\) and \(\alpha(t)\). Those two coordinates
agree to first order at the prepared root.

For \(v=\sqrt{\det h}, V=v h^{zz}\) define the *negative* weighted
auxiliary residual
\[
 A_-=-vZ-D(V D\psi),\qquad
 \mathcal F=(\Sigma_o-\Sigma_{\rm tar},\,Q_0 A_-),\qquad
 Q_0=I-\langle\cdot\rangle .
\]
Solve \(\mathcal F=0\) for \((f,\chi_0)\). At the exact root the
first partial derivative is the certified weak \(L_\Sigma f+
\mathcal S\chi_0\) after the same momentum extension. The other
partial derivative is \(Q_0(P_\Delta\chi_0+v A_h f)\) at
fixed \(Z\) and other sources, where \(P_\Delta=-D(VD)\) and
\(A_h=\delta L[h]\psi\). The term \(-v\,\delta Z\) belongs to
the external source. The weight derivative in \(vA_h f\)
uses \(Z_*=-\Delta_*\psi_*\). This is the lower row of the
[verified projected inverse](RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md)
with the same convention.

## Smoothness and inverse lifting at both spatial orders

At the weak work tier take \(q_o\in H^1,\ \pi_o\in L^2\),
\(Z,\pi_\psi\in H^1,\ \psi\in H^2\), and \(w_*\in L^2\).
The unknowns \((f,\chi_0)\) lie in \(H^1\times H^2_0\), with
equation values in \(H^{-1}\times L^2_0\). Metric inverse and
positive algebraic functions are smooth on the local \(H^1\)
algebra patch. The ordinary Legendre inverse is affine in the
ordinary momentum and first-gradient inputs with smooth field
coefficients. It uses local invertibility rather than an
assumption that all unreduced temporal directions are positive.
The momentum source is an \(L^1\) product, and its normalized
periodic primitive is bounded \(L^1\to L^2\). The finite weighted
momentum inverse is invertible at the root and remains so locally.
The ordinary Legendre density uses at worst \(L^2\)-by-\(L^2\)
products in \(L^1\subset H^{-1}\). Its improvement is the derivative
of an \(L^2\) flux, with smooth \(H^1\) coefficients acting by
duality on \(H^{-1}\). This gives the asserted smooth Banach
map without substituting an \(L^2\) pointwise density at the
weak tier. The auxiliary derivative has \(V D\psi\in H^1\)
and hence its weighted target lies in \(L^2\).

At the strong work tier take \(q_o\in H^3,\pi_o\in H^2\),
\(Z,\pi_\psi\in H^3,\psi\in H^4,w_*\in H^2\).
The same map is smooth from \(H^3\times H^4_0\) for the
unknowns into \(H^1\times H^2_0\). Here \(V D\psi\in H^3\)
is sufficient for the second target. The actual prepared
linear inverse also lifts to these spaces. To see this,
solve first in the certified weak spaces. On the smooth
prepared coefficients the only two-derivative trace term is
\(a_2D^2 f\) with \(a_2\) separated from zero. The momentum
primitive terms, derivative-clock source and other trace
terms lie in \(L^2\) at the weak solution order. For strong
right-hand sides this gives \(f\in H^2\). The auxiliary flux
puts \(A_h f\) in \(H^1\), so elliptic inversion of the second
row gives \(\chi_0\in H^3\). Iterating once gives \(f\in H^3\)
and \(\chi_0\in H^4\). The lower trace terms lose at most
one derivative in each step. In particular the eliminated
metric momentum enters \(\Sigma_o\) locally; its first-gradient
improvement uses the independent frame momentum. The same
bounds with the original weighted mean and positive stiffness
control the strong inverse norm. Uniqueness follows from the
weak inverse.

The implicit-function argument is local at the exact root.
At either tier, applying the fixed prepared inverse to the
nonlinear equation gives a contraction in the unknowns after
shrinking the balls so that the partial derivative differs
sufficiently little from the prepared isomorphism. Shrink
the source neighborhood as well to keep the mapping inside
the initial ball. This gives the same smooth projected
solution on the common weak/strong neighborhood by uniqueness
in the weak ball. Smoothness of the remaining scalar charges
uses the positive clock Legendre and \(Y>0\) branch near the root.
The weak result is a mathematical constraint chart. Positivity
of reconstructed pointwise density uses the stronger topology.

## Original signed residuals and the physical local graph

On the projected solution set \(R_{\rm aux}=\langle A_-\rangle\).
Then \(Z+\Delta_h\psi=-R_{\rm aux}/v\). The full current
before imposing this row is
\[
 I_{\rm loc}
   =M(\Sigma_o-E-b_{\rm reg} Z^2/2)
       +b_{\rm reg} M Z(Z+\Delta_h\psi),
 \qquad M=Nv,\quad E=pF_p-F.
\]
It follows from the exact regulator contribution
\(I_{\rm reg}=b_{\rm reg}M(Z^2/2+Z\Delta_h\psi)\).
For a projected solution the last term is
\(-b_{\rm reg}NZ R_{\rm aux}\). All terms in its periodic
average are smooth at the weak tier, using the \(H^1\) measure
as a dual test for \(\Sigma_o\). The phase integral uses the
original canonical pairs. This sign convention also corrects
the earlier [trial-space report's](RES001_RTAU_COMPATIBLE_GALERKIN_ENERGY_V1_REPORT_2026-11-30.md)
label for the auxiliary probe: \(\delta Z=1/v_*\) gives
\(R_{\rm aux}^{[\delta]}=-1\), not \(+1\). The two transverse
identities, rank four, kernel and finite complement are unchanged.

Define \(\mathcal R\) of the projected source data using the
original four scalars
\[
 (R_{\rm aux},\,\langle j_0\rangle,\,
             \langle I_{\rm loc}\rangle-I_*,\,Q-Q_*).
\]
All original local constraints and the two fixed charges are
satisfied precisely when these rows vanish, together with the
already built-in gauges and primary constraints. The sign
correction leaves the matrix \(M_\ell=D\mathcal R(0)D_0\)
invertible for the preceding four smooth complement columns
\(D_0\). On the reference kernel \(\mathcal K_0=\ker D\mathcal R(0)\)
write the shifted source coordinates as
\[
 \Gamma(x)=x+D_0 g(x),\qquad x\in\mathcal K_0.
\]
The finite implicit inversion gives a unique smooth local
\(g:\mathcal K_0\to\mathbb R^4\), \(g(0)=0,\ Dg(0)=0\),
with \(\mathcal R(\Gamma(x))=0\). It operates at both tiers
and agrees on the common neighborhoods as the projected chart does.
It is a local parametrization by a fixed compatible tangent
kernel, rather than repeated projection of an evolving solution.
No spatial zero mode or global phase or clock orbit is quotiented.

For a point on the graph use
\(\mathcal M_x=D\mathcal R(\Gamma(x))D_0\), which stays invertible
locally. Differentiation gives, for \(u,v\in\mathcal K_0\),
\[
 \begin{aligned}
 Dg(x)u&=-\mathcal M_x^{-1}D\mathcal R(\Gamma(x))u,\\
 D^2g(x)[u,v]&=-\mathcal M_x^{-1}
       D^2\mathcal R(\Gamma(x))[D\Gamma(x)u,D\Gamma(x)v].
 \end{aligned}
\]
Along any smooth trial curve \(x(t)\), the differentiation of
the nonlinear finite constraint graph therefore supplies the term
\(D_0D^2g(x)[x_t,x_t]\) in its source acceleration, in addition
to \(D\Gamma(x)x_{tt}\). With the weak-tier source speed bounded,
this finite correction is bounded in the strong source tier as
well because \(D_0\) has fixed smooth columns. The projected
implicit map for the full fields still has its own derivatives,
which have to be carried into the evolution.

## Verification and remaining calculation

The [frozen contract](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_SPEC_2026-11-30.md),
[calculation](../../../Analysis/MasterTests/outputs/rtau_nonlinear_constraint_chart_v1_20261130/receipt.json)
and [weighted nonconformal audit](../../../Analysis/MasterTests/outputs/rtau_nonlinear_constraint_chart_audit_v1_20261130/receipt.json)
passed 6/6 and 4/4 with 873 and 875 pins. Both replayed byte
for byte. The fixtures check the exact auxiliary sign and
off-range charge term, the transported momentum residual,
the normalized weighted means and the nonlinear complement
acceleration. The two-tier chart follows from the inverse and
analytic regularity argument above.

Next derive the nonlinear trial evolution in this chart and
its differentiated equation. The energy estimate has to account
for variations of the reconstruction and of the approximation
metric or projection. In particular, a smooth spatial chart
alone supplies no cutoff-independent background bound,
lifespan or physical interval.
