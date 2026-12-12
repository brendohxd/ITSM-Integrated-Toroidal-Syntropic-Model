# A04.2 spherical metric-mixing comparison

12 December 2026. Compare the archived P0-B static interpolation with
Skordis and Zlosnik's published weak-field two-potential template
(arXiv:2007.00082v3, Eq. 2 and tracking limit). This is an inverse
construction in that template, not a claim about the authors' chosen
full covariant action or the prepared ITSM FRW branch.

In the usual isolated spherical flux calculation, define
g_N = G_N M_b(<r)/r^2 and let g be the observable acceleration.
The P0-B static relation is g_N = g^2/(a0+g). Choose any tracking
coefficient lambda>0 and set c=lambda/(1+lambda). In the template
the Newton-like gradient is c*g_N with G_hat=c*G_N; the scalar
gradient is u=g-c*g_N. Require J_Y(u^2)*u=c*g_N. Then

    J_Y(u(g)^2) = c*g/[a0+(1-c)*g],
    du/dg = (1-c)+c*a0^2/(a0+g)^2 > 0.

This determines a single valued J_Y on u>0. Its small-u slope is c/a0
and its high-u limit is lambda. The resulting observable is exactly g
at every positive g_N by construction, although
du/dlambda at fixed g and g_N equals -g_N/(1+lambda)^2.
All family members recover the same G_N at high gradient, for any
positive a0. The high-gradient calibration therefore cannot determine
a0. Even supplying the entire positive spherical force curve would leave
freedom in the split between the two fields within this template.
The comparison alone makes no inference about equivalence of underlying
covariant modes, their residues, or linear cosmological observables.

The construction is specific to spherical flux. In a general geometry,
the proposed pointwise scalar gradient would be
(1-c*mu(|grad Phi|))*grad Phi, with mu(s)=s/(a0+s). For the local
test potential Phi=(x^2+2*y^2)/2, its planar curl is
2*a0*c*x*y/(sqrt(x^2+4*y^2)*(a0+sqrt(x^2+4*y^2))^2), which is
nonzero for positive x,y. The pointwise law therefore cannot be lifted
automatically to an integrable scalar field in a general geometry. This
example does not solve an aspherical boundary-value problem or a periodic
torus mean equation.

Nine executable assertions passed, including nine high-precision
bisection fixtures across three tracking values and three positive
source strengths. The numerical fixture a0=2/3 is a dimensionless
arithmetic input in chosen units, unrelated to the ITSM projection factor.
The executable receipt replayed byte for byte. The curl check separately
differentiates the fixture; its one-point value is recorded alongside it.

MAT-001 next action: pursue an independently fixed nonlinear interaction
matrix element or matter response outside the spherical force fit.
An aspherical or controlled time-dependent test could break the static
template degeneracy if a candidate supplies its physical domain and
observable map. A new parent or calibration objective requires a separate
decision. MAT-001 BLOCKED, K_Q NOT_DERIVED, V NOT_COMPUTED, review
DEFERRED, Rule9_cleared=false, physics_pass=false, gate_effect=NONE.

[Primary comparison](https://arxiv.org/pdf/2007.00082#page=2) ·
[Receipt](receipt.json) · [Curl control](curl_control.json) ·
[Prior P0-B dust decision](../MAT001_A04_METRIC_DUST_V1_2026-12-12/REPORT.md).
