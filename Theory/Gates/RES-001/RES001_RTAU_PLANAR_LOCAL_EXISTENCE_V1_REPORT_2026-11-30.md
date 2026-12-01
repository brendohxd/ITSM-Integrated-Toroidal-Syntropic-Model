# A09.2 local Sobolev evolution from the exact prepared R-tau root

30 November 2026. The separated compatible approximations have
a common positive interval and a subsequential limit solving the
original constrained planar equations. This is a local existence
argument in the declared Sobolev spaces, with an unspecified interval
length \(T_*>0\). It is scoped to the prepared R-tau root and the
stated spatial and force branches. The construction retains both
charges and the compatible gauge and mean data. It does not evaluate
\(T_*\) numerically, establish \([0,0.05]\), prove uniqueness, or
supply the physical EFT validity window and transported test pair.
R-tau remains unadopted. Review deferred, physics_pass=false,
gate_effect=NONE.

## Reference spaces and actual rates

Use the [smooth exact prepared root](RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_REPORT_2026-11-30.md)
as \(x=0\) in the [compatible nonlinear chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md).
Let \(x=(o,f)\) denote its reference source increments with all
fixed finite partners included. The ordinary parameters include
the eight free gradients, nine momenta and anchored corrected
density. The two fast parameters are the independent high clock
momentum and auxiliary slots. Low fast data remain in the
finite complement. Use the norms
\[
 \mathcal X=L^2_o\oplus H^1_f,\quad
 \mathcal X_1=H^1_o\oplus H^2_f,\quad
 \mathcal Y=H^2_o\oplus H^3_f .
\]
Finite partners have their own Euclidean norm in each space.
The reference gradient, weighted means, primary constraint and
finite residual repairs are those of the compatible chart.
Choose the autonomous harmonic coordinate history using its
prepared values in the fixed adapted chart. The remaining
modulus and finite physical equations are still evolved.

Denote the actual continuum reference-chart velocity by \(F(x)\)
and its pulled-back mixed metric by \(a_x\). The compatible
finite systems use \(x_n(0)=0\) and
\[
 a_{x_n}(w,v_n-F(x_n))=0,\qquad
       v_n=\partial_t x_n,\quad w\in\mathcal V_{n,M}.
\]
Use the [separated trial bands](RES001_RTAU_BUFFERED_FAST_PROJECTION_V1_REPORT_2026-11-30.md)
with \(M\ge2n\), nested as \(n,M\) increase, and one fixed
finite repair and low sector. On sufficiently small strong
balls these give finite smooth ODEs. The reconstruction of a
smooth trial state is spatially smooth by further elliptic
bootstrapping of its trace and clock equations while the
principal trace and stiffness factors are nonzero.

The static intermediate chart has the same regularity as
the earlier weak and strong ones with one fewer derivative
than the latter. In the projected spatial equations the
unknowns are \(H^2\times H^3_0\) and targets \(L^2\times H^1_0\).
The prepared linear inverse first solves in the weak spaces,
then recovers \(D^2f\in L^2\) from the trace coefficient
and \(D^2\chi\in H^1\) from the weighted auxiliary equation.
The nonlinear map is smooth at these intermediate orders by
the periodic \(H^1\) algebra, the original momentum primitive
and the normalized other-action identity. The same implicit
construction and finite charge inversion apply. By uniqueness
in the weak spatial chart it agrees with the higher one.
Thus reconstructed \(q_o,\pi_o,\psi,Z,\pi_\psi,\Sigma\)
vary continuously there in \(H^2,H^1,H^3,H^2,H^2,H^1\),
respectively. For \(\Sigma\) use its frozen source dictionary
rather than assuming an extra derivative from the raw lapse
formula alone.

The exact force and ordinary formulas imply
\(F:\mathcal Y\to\mathcal X\) is continuously differentiable
on the local strong compatible chart. To check the order,
the ordinary velocity kinematics are \(H^2\), the derivative
of their ordinary flux gives an \(H^1\) momentum rate and
the material density rate uses \(D\Sigma\in H^1\).
All ordinary sources in the reference chart lie at least in
\(L^2\). In the fast rows the largest spatial derivatives are
\(L(Np)\) and \(D(dDZ)\), in \(H^1\) using the strong
\(H^3\) force data. The exact auxiliary and Legendre unmixing,
finite Euler means, frozen compensation and constrained
state maps preserve these orders. This uses the instantaneous
action velocity, not an estimate for an arbitrary weak
evolution. The same products at the intermediate tier give
a continuous map into
\(\mathcal X_0=L^2_o\oplus L^2_f\) with finite partners.
In particular the two fast rates then have \(L^2\), rather
than \(H^1\), spatial regularity. These statements follow
from the equations and the Sobolev products in the
[ordinary Schur energy](RES001_RTAU_FULL_SCHUR_ORDINARY_ENERGY_V1_REPORT_2026-11-30.md)
and [discrete fast recovery](RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_REPORT_2026-11-30.md).

## Anchored mixed time-rate estimate

Write \(F_*=F(0)\) and let \(v_{*,n}\) be its \(a_0\)-orthogonal
projection into the finite trial space. This is exactly
\(v_n(0)\). The prepared action jet is smooth, so \(F_*\)
has every required spatial norm. Moreover
\(\|v_{*,n}\|_{\mathcal Y}\le C\|F_*\|_{\mathcal Y}\)
uniformly. In the fixed reference parameters the two
band projectors commute with the spatial translation
generator. Through order two the prepared metric and
its two derivative commutators are bounded in the base
mixed Riesz norm. Differentiating the compressed positive
Gram equation once and twice gives the corresponding
uniform first and second Sobolev bounds for this
projection. The fixed finite partners are treated at
order zero. This uses the smooth prepared coefficient
and residual argument, not a smoothness assumption on
the moving approximate rate.

Let \(z_n=v_n-v_{*,n}\), \(d_n=v_n-F(x_n)\) and
\(E_z=a_{x_n}(z_n,z_n)\). Differentiate the same
nonlinear variational equations with a fixed test and
insert \(z_n(t)\) at its current value. The exact
[metric-defect equation](RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md)
gives
\[
\begin{split}
 \dot E_z={}&2a_x(z_n,DF(x)z_n)+Da_x[F(x)](z_n,z_n)
          +Da_x[d_n](z_n,z_n)\\
          &+2a_x(z_n,DF(x)v_{*,n})
          -2Da_x[v_n](z_n,d_n).
\end{split}
\]
Use the actual same-action mixed tangent estimate on the
first two terms, evaluated at the exact continuum jet
through the current compatible trial state. The weak
differentiability of \(a_x\) controls the terms with
\(v_n,d_n\); they have bounded \(\mathcal X\) norm on any
fixed sufficiently small strong ball by orthogonal
projection. The new term \(DF(x)v_{*,n}\) is bounded in
\(\mathcal X\) by the strong vector-field derivative and
the frozen projected jet bound. Hence, with a constant
\(C_r\) determined by the supplied strong ball of radius \(r\),
\(\dot E_z\le C_r(E_z+\sqrt{E_z})\) and \(E_z(0)=0\).
Integration by regularizing the square root at zero
gives \(\|z_n(t)\|_{\mathcal X}\le C_r t\) for \(0\le t\le1\)
while the trial stays in that ball. The higher ordinary
energy has the same square-root inequality with zero
initial increment, so \(\|o_n(t)\|_{H^2}\le C_r t\).
The bounded full trial velocity also gives
\(\|x_n(t)\|_{\mathcal X}\le C_r t\).

## Relative discrete recovery and the uniform residence time

The ordinary reconstruction can first recover the
ordinary high differences using only the intermediate
fast order. In the original differentiated momentum
and curvature primitive identities, compare their
nonlinear evaluations to the prepared values:
\[
 Dc=e_z j_0,\qquad
 Dg=\Sigma-L_\Sigma+(DC_h):Dh-(Db)\cdot\pi_V .
\]
The right-hand sides' differences are \(H^1\)
bounded by \(C_r\|x\|_{\mathcal X_1}\) by the
intermediate chart and the actual normalized means.
Consequently \(c-c_*,g-g_*\in H^2\) at that
relative order. Recover the full ordinary gradient
using the fixed trace section with the actual
\(C_h\tau_*\) denominator, and recover eliminated momenta
from \(c\) and the free momenta. Taking differences, the
local coefficient changes are \(H^2\) at intermediate
order and the prepared fields are smooth. This gives
\[
 \|q_o-q_{o,*}\|_{H^3}+\|\pi_o-\pi_{o,*}\|_{H^2}
       \le C_r(\|o\|_{H^2}+\|f\|_{H^2}).
\]
The density dictionary gives the corresponding
\(\Sigma\) bound in \(H^2\). The clock slope difference
also gains \(H^3\) from \(D(VD\psi)=-vZ\), the normalized
periodic constant and the displayed ordinary bound.
A relative estimate for the chart's finite graph follows
from its local smoothness and fixed complement.

After subtracting the exact prepared force jet, the
leading fast part of \(F(x)-F_*\) is
\(P_b\mathfrak I_f(\operatorname{diag}(\kappa a_\phi,d)J_0D^2 f)\)
in the full compatible trial notation. Its remaining
\(\mathcal X\) norm is bounded by
\(C_r(\|o\|_{H^2}+\|f\|_{H^2})\).
For the first row expand \(D^2(Np)\) using
\(\pi_\psi\) as the independent velocity coordinate.
On the fast increment the coefficient of
\(D^2\pi_\psi\) is \(a_\phi\). All remaining second
derivatives are derivatives of the geometry or
clock slope, bounded by the just-derived relative
orders. The gradients of the coefficient and the
products of first derivatives use the intermediate
forces. The prepared \(\pi_{\psi,*}\) term multiplies
the coefficient difference and is smooth. The same
expansion of \(D(dDZ)\) retains the \((Dd)DZ\)
term, and its anchored coefficient difference acts
on smooth prepared \(Z_*\). The canonical flux,
compensated density, shift drift and material
auxiliary terms use the same ordinary and clock
relative orders. Both free fast derivatives in
the finite reference repair are measured there
only in \(L^2\), as in the established recovery.
The ordinary components of \(F(x)-F_*\) have
the displayed bound at base order as well.

For the rotated second-derivative test \(w\) of
the discrete recovery, subtract the prepared
Galerkin equation but retain its metric:
\[
 a_x(w,F(x)-F_*)
   =a_x(w,v_n-v_{*,n})+(a_x-a_0)(w,v_{*,n}-F_*).
\]
The second term is bounded by
\(C_r\|x\|_\mathcal X\|w\|_\mathcal X\), using the
uniform frozen projection bound and the weak
metric differential. The elliptic compatible
test then gives the *relative* estimate
\[
 \|f\|_{H^3}\le C_r\big(\|v_n-v_{*,n}\|_{\mathcal X}
                         +\|o\|_{H^2}+\|f\|_{H^2}\big).
\]
Its lower test norm and the finite-band corrections
are controlled by the intermediate fast term.
This differs from using the absolute bound on
\(v_n\), which would give a nonzero right-hand side
at the prepared state and would not improve an
arbitrary small strong ball.

Fix a small strong radius \(r>0\) entirely in the
chart/inverse/energy neighborhoods and choose a
uniform bound \(C_r\) on that ball. Up to the first
exit \(\|f_n\|_{H^2}\le C_r\sqrt t\) by interpolation
between \(\|x_n(t)\|_\mathcal X\le C_rt\) and the
bounded strong norm. Combining the relative estimates
therefore gives
\(\|x_n(t)\|_\mathcal Y\le C_r(t+\sqrt t)\) with
a cutoff-independent constant. Choose a single
\(T_*>0\) with \(T_*\le1\) and
\(C_r(T_*+\sqrt{T_*})<r/2\).
This strictly improves the exit criterion. Each
finite ODE continues to that time, since its closed
finite ball lies inside its smooth chart with positive
Gram matrix. All strong bounds and reconstruction
margins are therefore supplied by the construction,
for every sufficiently large cutoff. The choice
establishes positivity of the interval. The underlying
local constants were not evaluated to give a duration.

## Consistency and a solution of the original equations

The finite paths are uniformly bounded in
\(L^\infty([0,T_*];\mathcal Y)\) and their rates
in \(L^\infty([0,T_*];\mathcal X)\). Finite Fourier
compactness and interpolation give a subsequence
strongly convergent in \(C([0,T_*];\mathcal X_1)\):
low Fourier components are equicontinuous and
bounded, and the intermediate norm of the tail
beyond a fixed mode tends uniformly to zero by the
strong bound. The fixed finite partners have ordinary
finite-dimensional compactness. The limit \(x\) has
the same strong bound at every time by lower
semicontinuity. In particular the chart remains
in the stipulated strong and weak neighborhoods.
Weak-star limits of the rates in \(L^\infty\mathcal X\)
agree with \(x_t\). The actual instantaneous \(F(x_n)\)
converges to \(F(x)\) strongly in \(C\mathcal X_0\)
by the intermediate continuity above and is uniformly
bounded in \(L^\infty\mathcal X\), so its weak-star
limit in the latter space is the same \(F(x)\).

The weak metric derivative gives operator-norm
convergence \(a_{x_n}\to a_x\) uniformly in time
on \(\mathcal X\). Test the finite variational
equation against any fixed vector in the dense
union of compatible trial spaces, multiplied by a
smooth compactly supported time test. The nested
spaces eventually contain that vector. Passing to
the limit gives \(a_x(w,x_t-F(x))=0\) for that
union for almost every time. A countable dense
set and positivity yield \(x_t=F(x)\) in
\(\mathcal X\) almost everywhere. This proves
consistency for the actual nonlinear metric
projection. It uses neither pointwise deletion
of unresolved Fourier edges nor an Euler
defect estimate for a different approximation.

The weak-chart chain rule carries \(x_t=F(x)\)
through the original reconstruction. Thus the
limit has \(\dot q,\dot\pi\) given by the actual
canonical kinematic and Euler fluxes in their
Sobolev sense. The auxiliary and momentum rows
hold at each time by the exact nonlinear graph,
as do the lapse and multiplier reconstruction
and both fixed charge values. The full local
clock Ward equation follows from the original
field, auxiliary and momentum equations with
their retained fluxes. Equivalently the smooth
static compatible chart formulas extend to the
stated orders in distributions and agree with
the reconstructed vector field. This gives
existence in
\(C([0,T_*];\mathcal X_1)\cap
L^\infty([0,T_*];\mathcal Y)\cap W^{1,\infty}([0,T_*];\mathcal X)\)
from the actual prepared datum. No uniqueness
or higher regularity of its flow map is assumed
for this compactness conclusion.

## Verification and what remains

The [frozen specification](RES001_RTAU_PLANAR_LOCAL_EXISTENCE_V1_SPEC_2026-11-30.md),
[relative rate calculation](../../../Analysis/MasterTests/outputs/rtau_planar_local_existence_v1_20261130/receipt.json)
and [separate interpolation and limit audit](../../../Analysis/MasterTests/outputs/rtau_planar_local_existence_audit_v1_20261130/receipt.json)
passed 5/5 and 4/4 with 915 and 917 pins.
Both replayed exactly. The tests check the
initial metric correction and its omission,
the relative rate identity, the improvement
of the bootstrap radius and recovery of the
unprojected weak equation. The existence claim
uses the analytic proof above.

The former missing nonzero planar background
interval has been established at the stated
Sobolev scope. The next task is to construct
and control the evolving ordinary and quartic
test directions on this background, including
the physical two-form, conditioning and leakage.
The numerical duration, target interval
\([0,0.05]\), full physical domain and EFT
interaction and matching problems remain open.
