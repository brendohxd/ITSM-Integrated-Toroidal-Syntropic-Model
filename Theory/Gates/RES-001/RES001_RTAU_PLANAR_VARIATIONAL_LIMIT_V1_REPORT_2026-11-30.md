# A09.2 constrained planar variational solutions and signed initial response

30 November 2026. The actual planar solution admits weak solutions of
the full constrained canonical tangent equations for all four registered
test data on one positive interval. They obey a short-time energy bound
against the moving comparison frame. A dynamical B perturbation has a
positive projected response in the F direction for sufficiently short
positive time. The reverse readout has the same initial slope. The
interval and error constants are analytic and unevaluated. This proves
existence for the indicated tests. Uniqueness, general data, evaluation
of the error and physical validity remain open.

## Nearby data on the same separated bands

Use the [exact planar solution](RES001_RTAU_PLANAR_LOCAL_EXISTENCE_V1_REPORT_2026-11-30.md),
the [nonlinear finite-constraint chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md)
and the [moving comparison frame](RES001_RTAU_EVOLVING_COMPARISON_FRAME_V1_REPORT_2026-11-30.md).
Let \(x_{n,0}\) be the finite paths along the subsequence giving the
selected background \(x\). Write \(\mathcal X=L^2_o\oplus H^1_f\),
\(\mathcal X_1=H^1_o\oplus H^2_f\) and \(\mathcal Y=H^2_o\oplus H^3_f\),
with all finite partners. Let \(e\) be one of the four smooth reference
test columns. In the same [separated reference bands](RES001_RTAU_BUFFERED_FAST_PROJECTION_V1_REPORT_2026-11-30.md),
initialize \(x_{n,\alpha}(0)=\alpha e_n\) with \(e_n\to e\) strongly
in \(\mathcal Y\). The truncation is on the independent parameters
with the fixed repair and low sector. In particular both charge
values and all original rows hold exactly for each reconstructed
initial datum. Use the same autonomous harmonic convention, action
and energy projection for all offsets. Write \(F\) for the continuum
reference rate, \(a_x\) for the mixed energy and
\(v_{n,\alpha}=\partial_t x_{n,\alpha}\) for the finite rate.

Keep the prepared projection \(v_{*,n}\) of \(F(0)\) in \(a_0\),
independently of \(\alpha\). At \(x_0=\alpha e_n\) the exact initial
relative rate equation, for each trial test \(w\), is
\[
 a_{x_0}(w,v_{n,\alpha}(0)-v_{*,n})
 =a_{x_0}(w,F(x_0)-F(0))
   -(a_{x_0}-a_0)(w,v_{*,n}-F(0)).
\]
Both terms are \(O(|\alpha|)\|w\|_{\mathcal X}\) by the strong-to-weak
rate and weak metric bounds. The prepared projected jet has uniform
\(\mathcal Y\) norm as in the planar proof. Its relative mixed energy
inequality applies on the same strong ball with initial square-root
energy \(O(|\alpha|)\), and gives
\(\|v_{n,\alpha}-v_{*,n}\|_{\mathcal X}\le C(|\alpha|+t)\).
The higher ordinary energy inequality likewise has initial norm
\(O(|\alpha|)\), and \(\|o_{n,\alpha}\|_{H^2}\le C(|\alpha|+t)\).

The base rate stays bounded. Interpolate the fast increment from its
own initial value between \(O(t)\) in \(H^1\) and the strong-ball bound
in \(H^3\), giving \(\|f_{n,\alpha}\|_{H^2}\le C(|\alpha|+\sqrt t)\).
The original relative discrete recovery still subtracts the prepared
equation with the \((a_x-a_0)(v_{*,n}-F(0))\) term. Its tests require
that the *current* increments lie in the two reference bands and
use no zero-initial-value assumption. They give
\[
 \|x_{n,\alpha}(t)\|_{\mathcal Y}\le C(|\alpha|+t+\sqrt t).
\]
Fix \(|\alpha|\le\alpha_*\) and \(T>0\) small enough that this bound
strictly improves the supplied strong radius and lies in the prepared
comparison neighborhood. The constants can be chosen for all four
test data. This gives common residence and the same compactness as in
the planar proof. The finite projection defect
\(d_{n,\alpha}=v_{n,\alpha}-F(x_{n,\alpha})\) also has an anchored bound
\[
 \|d_{n,\alpha}(t)\|_{\mathcal X}
 \le \delta_n+C(|\alpha|+t+\sqrt t),\qquad
 \delta_n=\|v_{*,n}-F(0)\|_{\mathcal X}\longrightarrow0.
\]
This bound is for departure from the prepared rate. It does not
assert strong convergence of the defect at a fixed positive time.

## Offset sensitivity and error relative to a prescribed frame

For finite cutoff the equations are smooth in the offset. Set
\(y_{n,\alpha}=\partial_\alpha x_{n,\alpha}\) and abbreviate the current
state and defect by \(x_n,d_n\) in this section. Differentiating the
actual projected equation at a fixed trial test gives
\[
 a_{x_n}(w,\dot y_{n,\alpha}-DF(x_n)y_{n,\alpha})
 =-Da_{x_n}[y_{n,\alpha}](w,d_n).
\]
Testing with \(y_{n,\alpha}\), the energy derivative splits into the
actual action tangent expression with metric velocity \(F(x_n)\),
the extra term \(Da_{x_n}[d_n](y_{n,\alpha},y_{n,\alpha})\) and the
displayed sensitivity work. The [weak metric and energy estimates](RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md)
bound the latter terms using the uniform defect bound. Thus
\(\|y_{n,\alpha}(t)\|_{\mathcal X}\le K e^{Kt}\|e_n\|_{\mathcal X}\).
No differentiated high background rate is needed for this estimate.

For a reference comparator \(r(t)\) with finitely many smooth spatial
columns and time-Lipschitz coefficients, let \(r_n\) truncate those
columns in the same bands and put \(z=y_{n,\alpha}-r_n\). Include the
actual \(\dot r_n\). After splitting the metric velocity as above, the
energy inequality for \(a_{x_n}(z,z)\) has square-root forcing bounded
by a constant times
\[
 \|DF(x_n)r_n-\dot r_n\|_{\mathcal X}
      +\|d_n\|_{\mathcal X}\|r_n\|_{\mathcal X} .
\]
Here the \(Da_{x_n}[z](z,d_n)\) term is absorbed into the squared
energy, and \(Da_{x_n}[r_n](z,d_n)\) remains in the forcing. Both
comparators below have \(r(0)=e\) and their derivatives have the
one-sided initial value \(\dot r(0)\), with essential anchored
modulus \(m_r(t)=\operatorname{ess,sup}_{0<s\le t}
\|\dot r(s)-\dot r(0)\|_{\mathcal X}\to0\).
Integrate the inequality by the regularized square-root estimate.
Write \(m_D\) for the strong-to-weak derivative modulus in the frame
owner. The strong residence bound and the anchored defect give, after
taking the limits justified below, the reference-norm bound
\[
 \begin{split}
 \|y(t)-r(t)\|_{\mathcal X}\le K e^{Kt}\int_0^t
 \big[&\|DF(0)e-\dot r(0)\|_{\mathcal X}+m_r(s)\\
      &+K(s+\sqrt s)+K m_D(K(s+\sqrt s))\big] \, ds .
 \end{split}
\]
Constants include the uniform mixed energy equivalences, the
comparison column bounds and the prepared Galerkin projection
bound. The initial generator defect is measured in the full mixed
norm, including its off-plane components. The reconstruction
\(D\Psi(x)\) is bounded
from \(\mathcal X\) into the weak canonical product, so it carries
this estimate to canonical errors with an additional bounded factor.

## The two limits and the actual tangent equations

Take a countable sequence \(0<\epsilon_j\downarrow0\). Along a further
subsequence of the selected zero-offset background, compactness at
each fixed \(\epsilon_j\) gives an exact compatible nonlinear solution
\(x_{\epsilon_j}\) for each of the four test data. Consistency follows
by the same dense compatible tests on the strongly convergent
intermediate paths as in the planar owner. The unperturbed limit is
still the selected \(x\). Averaging \(y_{n,\alpha}\) in
\(0\le\alpha\le\epsilon_j\) bounds the reference difference
\(y_{\epsilon_j}=(x_{\epsilon_j}-x)/\epsilon_j\) in \(L^\infty\mathcal X\).
The comparison inequality is also averaged over that offset interval.
All its integrands admit the displayed time bounds with
\(|\alpha|\) replaced by \(\epsilon_j\), plus terms tending to zero
with truncation. After the fixed-offset limit, all quotient bounds
can be passed weakly as \(\epsilon_j\to0\) by lower semicontinuity.
For the derivative modulus in the time integral one may double its
positive-time argument and use dominated convergence from the
uniform strong-ball derivative cap. This only enlarges \(K\).
One can apply this on arbitrary measurable time subsets to obtain
the estimates almost everywhere.

For the weak equation write \(\Psi\) for the canonical chart and
\(\mathcal V\) for its reconstructed canonical velocity. On strong
states it is \(D\Psi F\). On the weak chart it is a smooth map into
the space of \(L^2\) configuration rates and \(H^{-2}\) canonical
momentum rates, with the retained configuration means and moduli.
The degree and derivative count can be checked directly before
linearization. The [ordinary Legendre form](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md)
and [actual clock-substituted density](RES001_R4C1_RTAU_MIXED_OPERATOR_V4_REPORT_2026-11-01.md)
give ordinary first-jet products of degree at most two in the
\(L^2\) ordinary gradient, momentum, material velocity and shift
derivative slots. They have coefficients smooth in the \(H^1\)
field algebra. The material Legendre response and normalized shift
solve are smooth into \(L^2\) and \(H^1\), respectively. The
clock velocity and slope are \(H^1\) on the registered force branch,
so the smooth force functions there use the \(H^1\) algebra. The
regulator is linear in \(DZ\in L^2\) in this density, with multiplier
from that same field and clock algebra. The local canonical terms
and their fluxes are therefore smooth into \(L^1\); one flux derivative
lands in \(H^{-2}\) by duality on the circle. The clock momentum row
can also be read directly from the [second force row](RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md)
using its full \(dDZ\) flux and the anchored density dictionary. Lapse
and dust reconstruction use the full lapse derivative with the same
flux structure. For the [clock current](RES001_R4C1_RTAU_CLOCK_IDENTITY_V2_REPORT_2026-11-01.md),
the density uses the compensated \(\Sigma\) dictionary on the actual
auxiliary row. The remaining current flux is a first-jet expression
with the reconstructed shift and its original regulator term. These
also define smooth maps into distributions before taking the outer
space or time derivative. Thus weak passage can be performed on the
currents themselves, with no multiplications of distributional Euler
residuals required.

Use the mean-value identity for the two exact nonlinear solutions.
Their reference distance is \(O(\epsilon_j)\) in \(\mathcal X\), so
uniformly on the compact weak background path,
\[
 \begin{split}
 \frac{\Psi(x_{\epsilon_j})-\Psi(x)}{\epsilon_j}
   &=D\Psi(x)y_{\epsilon_j}+o(1),\\
 \frac{\mathcal V(x_{\epsilon_j})-\mathcal V(x)}{\epsilon_j}
   &=D\mathcal V(x)y_{\epsilon_j}+o(1),
 \end{split}
\]
in the weak canonical product and distribution norm, respectively.
Let \(y\) be a weak-star subsequential limit. The reconstructed
\(u=D\Psi(x)y\) satisfies \(\partial_t u=D\mathcal V(x)y\) in the
distribution norm with its canonical initial trace \(D\Psi(0)e\),
by testing the quotient of the two exact time equations. This is the
full canonical tangent equation, including its complementary modes.
The linearized original constraints, charge and gauge equations hold
by the chart and the same differentiation of lapse and current
reconstruction. Finite physical configuration and momentum partners
are included in the canonical equations and means. Weak continuity
of \(u\) in the canonical product follows from its uniform bound and
continuity in the distribution space of its time equation. This gives
the comparison bounds at every time in the weakly continuous canonical
representative. Extract for the four data on the same background
and extend the selected solutions linearly on their span. This does
not identify a unique evolution operator on the full energy space.

## Actual signed projected response

The first comparator is the reference column of the declared moving
frame \(r=R_i(t)\), including its normalization derivative. Its
\(m_r\) tends to zero by the anchored metric and background rate
bounds of the frame owner. The estimate gives a finite \(O(t)\)
comparison error that includes the entire initial generator defect.
For the second comparator take \(r=e+tDF(0)e\). Elliptic recovery and
the smooth prepared coefficients give smoothness of \(DF(0)e\).
The leading integrand and \(m_r\) are zero for this comparator. Hence
\(y=e+t DF(0)e+o_{\mathcal X}(t)\) in the almost-everywhere estimate
and the canonical version holds at every time by weak continuity.

For the ordinary B initial direction, with associated selected
dynamical solution \(u_B\), it follows that
\[
 \Omega(U_F(t),u_B(t)-U_B(t))=t C_{FB}(0)+o(t).
\]
Indeed \(u_B-U_B=D\Psi(x)(y_B-R_B)\); its first derivative has the
same full reconstruction and raw label correction as the prepared
generator defect. The initial lower bound \(C_{FB}(0)>0.00016939049\)
therefore gives a positive response of at least \(0.00008469\,t\) on
a possibly shorter nonzero interval. The reverse F initial
perturbation read against the B comparison test has the same initial
slope. These are the declared moving comparison readouts of actual
variational solutions. They neither require four-plane invariance
nor prove an all-time transpose relation between the evolved
readouts. The time and phase charge directions are retained.

## Verification and remaining decisions

The [frozen specification](RES001_RTAU_PLANAR_VARIATIONAL_LIMIT_V1_SPEC_2026-11-30.md)
has [five exact controls](../../../Analysis/MasterTests/outputs/rtau_planar_variational_limit_v2_20261130/receipt.json)
with 928 inputs and [five separate controls](../../../Analysis/MasterTests/outputs/rtau_planar_variational_limit_audit_v2_20261130/receipt.json)
with 930 inputs. Both replayed byte for byte. The independent example
has off-plane forcing that feeds back into the measured plane. A second
example has uniform convergence of values and a different derivative
limit, ruling out interchanging the two limits here by value compactness
alone. The [first attempt](../../../Analysis/MasterTests/outputs/rtau_planar_variational_limit_v1_20261130/receipt.json)
compared differently factored symbolic expressions for the reference
motion. V2 checks the exact vanishing difference and keeps the earlier
receipt. The existence and signed-response conclusions use the analytic
argument, supported by these algebra controls.

The next deciding issue is quantitative duration. This requires evaluating
local norm, energy and inverse constant bounds on the actual prepared
branch and controlling the remainder against the resolved sign. The
target \([0,0.05]\), full physical norms and EFT interaction window
remain open. R-tau remains unadopted. Review DEFERRED,
`physics_pass=false`, `gate_effect=NONE`.
