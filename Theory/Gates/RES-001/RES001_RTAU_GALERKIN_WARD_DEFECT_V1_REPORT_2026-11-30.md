# A09.2 Fourier approximation and original Ward defects

30 November 2026. A canonical Fourier approximation has an exact
off-Euler defect formula. If its trajectories are uniformly bounded in
the strong initial-energy norms on a common interval, the Euler defect
is \(O(n^{-1})\) in \(L^2\). The original momentum and local clock defects
then decay in their weak norms, and the two charges recover their
original values in the limit. The same Fourier-tail argument cannot
supply the highest fast-energy bound.

This is approximation consistency conditional on a uniform tube.
The required cutoff-independent energy estimate and lifespan remain open.
R-tau remains unadopted. Review deferred, physics_pass=false, gate_effect=NONE.

## A finite-dimensional approximation from the exact prepared root

Use the fixed adapted canonical chart and the
[smooth prepared root](RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_REPORT_2026-11-30.md).
Let \(\Pi_n\) be the componentwise orthogonal Fourier projection to
\(|k|\le n\), retaining every zero mode and all three metric moduli.
Write \(q,\pi\) for the nonauxiliary ordinary fields and clock and
their canonical momenta. At any approximate state, reconstruct the
lapse and auxiliary field by the exact \(N=e^{-\beta\psi}\),
\(Z=L[h]\psi\). Evaluate the action's kinematic right-hand side
\(K(q,\pi)\) by the Legendre inverse and original metric-weighted
shift with its prescribed harmonic datum. It leaves the three
modulus rates spatially constant. Evaluate the action's unprojected
canonical right-hand side \(F(q,\pi)\) with this velocity and the
full spatial Euler fluxes. Set
\[
 q_t=\Pi_n K(q,\pi),\qquad \pi_t=\Pi_n F(q,\pi).
\]
Projection is exact Fourier integration of these functions. No
additional finite-grid quadrature or aliasing assumption is used.
Project the exact smooth initial canonical data once. For large \(n\)
these data lie in the local inverse/force patch. Each finite system has
a smooth local vector field there. The formulation makes no claim that
its initial lifespan is independent of \(n\). The full lapse Euler
density for the original reconstruction is evaluated at the actual
approximate velocity \(q_t\).

## Exact Euler and constraint defects

Put \(k_n=(\Pi_n-I)K\), \(e_n=(\Pi_n-I)F\). In the clock-substituted
action density \(\mathscr L\) with the auxiliary row retained, let
\(\Delta\) denote the difference between evaluation at \(K+k_n\) and
at \(K\), keeping the fields and spatial jets fixed. The **actual
action** momentum is \(\pi+\Delta\mathscr L_{q_t}\). The nonauxiliary
Euler defect therefore satisfies
\[
 E_q=-e_n-\partial_t\Delta\mathscr L_{q_t}
          +\Delta\mathscr L_q-D\Delta\mathscr L_{Dq}.
\]
In particular the canonical spectral tail \(e_n\) alone does not give
the original Euler defect. The flux and time derivative terms are
required even though the projection commutes with \(D\).
The auxiliary Euler defect is zero since its exact spatial equation
is retained. The full lapse and multiplier equations are imposed
as reconstructions using the actual jets.

Writing \(B\) for the full coefficient of \(DS\) in the Lie
variation and \(C=E_S\) for the original momentum residual,
\[
 C=C_{\rm can}
       +D(B^\mathsf{T}\Delta\mathscr L_{q_t})
       -e_z\,\Delta\mathscr L_{q_t}\cdot Dq .
\]
Here \(C_{\rm can}\) uses the approximate coordinate \(\pi\) and
the clock component remains in the longitudinal term. The
[exact original Ward laws](RES001_R4C1_RTAU_CLOCK_IDENTITY_V2_REPORT_2026-11-01.md)
then give
\[
 \begin{aligned}
 C_t&=\mathcal L_S C+D_q^*E_q,\\
 R_{\rm clock}
   &=D(N^2 h^{iz} C_i)
       +E_q\cdot(q_t-\mathcal L_Sq)
       +D(\gamma N h^{iz}E_{V^i}).
 \end{aligned}
\]
The finite trajectory retains the frame divergence even though its
integral vanishes. The phase-charge drift is the integral of
\(-J_{\rm phase}\cdot E_q\) in the original convention. The clock
global drift is the integral of the displayed material work after
both divergences integrate to zero. The formulas use the actual
action momenta and current, rather than the canonical coordinates
alone. They require no range projection of the residual.

## Conditional low-norm consistency and compactness

Suppose trajectories exist on a common interval \([0,T]\), with
uniformly bounded \(q_o\in H^3,\pi_o\in H^2\),
\(Z,\pi_\psi\in H^3\), the compensated density if used as a separate
coordinate, and the finite reconstruction data. Require uniform local
Legendre, positive metric and positive force margins, and bounded
harmonic rates. All constants below depend on these supplied bounds.

The actual Legendre and gauge maps give \(K\in H^2\), with
\(K_\psi\in H^3\). For the latter order use \(D(V D\psi)=-v Z\)
and the force Legendre inverse at \(\pi_\psi\in H^3\).
In the full canonical right-hand side, the ordinary flux has \(H^2\)
regularity before divergence. The highest fast flux \(d D Z\) is also
\(H^2\) before divergence, and the remaining local sources are at
least \(H^1\). Hence \(F\in H^1\). Projection preserves these
bounds, giving \(q_t\in H^2,\ \psi_t\in H^3,\ \pi_t\in H^1\).
Differentiate the Legendre map, the weighted gauge solve and the
auxiliary readout. They give \(K_t\in H^1,\ S_t\in H^2,\ Z_t\in H^1\)
from these supplied states and the original means.

The Fourier tail estimate
\(\|(I-\Pi_n)f\|_{H^r}\le (1+n^2)^{-1/2}\|f\|_{H^{r+1}}\)
therefore yields
\[
 \|k_n\|_{H^1}+\|(k_n)_t\|_2+\|e_n\|_2
       \le C(1+n^2)^{-1/2}.
\]
For sufficiently large \(n\) the two velocity evaluations and their
line segment are in the smooth force patch, by the \(H^1\) embedding
and the assumed margins. In each action difference write the
integral of its velocity derivative along that segment times \(k_n\).
The coefficients in \(\Delta\mathscr L_{Dq}\) are bounded \(H^1\)
multipliers. The time derivative of the kinetic Jacobian in
\(\Delta\mathscr L_{q_t}\) is bounded at least in \(L^2\). The
ordinary kinetic coefficients use the \(H^2\) metric, material rates
and their first spatial terms; the force coefficients use the actual
Legendre branch and clock slope. The highest regulator gradient
has no dynamical velocity derivative in these reduced rows. Thus
\(\Delta\mathscr L_q\in L^2\), \(\Delta\mathscr L_{Dq}\in H^1\),
and
\(\|(\Delta\mathscr L_{q_t})_t\|_2\le C(\|(k_n)_t\|_2+\|k_n\|_{H^1})\).
This proves the displayed \(L^2\) order for \(E_q\).

The smooth prepared datum gives arbitrarily high algebraic spectral
convergence at the initial event. The additional kinematic defect at
this event is bounded by the same estimates. The original shift
transport estimate, now with \(\|D_q^*E_q\|_{H^{-1}}\le C\|E_q\|_2\),
gives
\[
 \sup_{[0,T]}\|C\|_{H^{-1}}
   \le C_T/n,\qquad
 \sup_{[0,T]}\|R_{\rm clock}\|_{H^{-2}}\le C_T/n.
\]
In the second bound the derivative on \(N^2 h^{iz}C_i\)
is the reason for the weaker space. Both original charge
drifts, including their initial truncation errors, are bounded
by \(C_T/n\). Neither the original longitudinal mean defect nor
the physical clock flux is discarded.

The top bounds and the time bounds give subsequential convergence
in \(C([0,T];H^{3-\varepsilon})\) for \(q_o,Z,\pi_\psi\), and
\(C([0,T];H^{2-\varepsilon})\) for \(\pi_o\), for any fixed
positive \(\varepsilon\) under the stated uniform tubes. For
example, one can use finite-mode Arzelà–Ascoli and uniformly
vanishing lower-order tails rather than compactness of a highest-order
Sobolev ball in itself. Choose \(\varepsilon\) small, so the
algebra, Legendre and spatial flux maps are continuous in these
lower norms into distributions. The original Ward residuals and
Euler defects then vanish in the limit, the constraints and actual
charge integrals agree with those of the prepared root, and the
reconstruction holds. In particular \(q_t=K+k_n\) converges in
\(H^1\), so the full lapse Euler density and the physical current
can be passed through their weak spatial flux forms. Boundedness
on a common interval is an assumption of this consistency result.
Uniqueness and persistence
of every inverse radius at the highest topology are separate.

## Why small Ward defects do not close the fast energy

The needed transformed fast tangent forcing has an \(H^1\) target.
Consider independently only the variable-coefficient canonical
divergence \(D(dDZ)\), \(d=1+\epsilon\cos z\), at the Fourier edge.
The normalized data \(Z_n=n^{-3}\cos(nz)\) have uniformly bounded
\(H^3\) norms. The omitted \(\cos((n+1)z)\) coefficient is exactly
\(-\epsilon(n+1)/(2n^2)\). The omitted \(L^2\) norm goes to zero,
while its \(H^1\) norm stays separated from zero. At the time-tangent
input order take \(Z_t=n^{-1}\cos(nz)\), with bounded \(H^1\) norm.
The omitted \(H^1\) norm of the differentiated divergence grows
as \(n^2\). These are algebraic regularity controls, without a
claim that the trial functions are physical constrained solutions.
They reject a uniform proof that treats every sharp-cutoff tail
as small external fast forcing. An estimate preserving the
reciprocal cancellation in the truncation remains possible.

## Verification and next step

The [frozen contract](RES001_RTAU_GALERKIN_WARD_DEFECT_V1_SPEC_2026-11-30.md),
[calculation](../../../Analysis/MasterTests/outputs/rtau_galerkin_ward_defect_v1_20261130/receipt.json)
and [separate periodic audit](../../../Analysis/MasterTests/outputs/rtau_galerkin_ward_defect_audit_v1_20261130/receipt.json)
record the exact first variation, original Ward signs, both retained
divergences and Fourier omission checks. They passed 6/6 and 5/5
with 861 and 863 pins, and replayed byte for byte. The estimates
use the analytic argument above.

The next deciding task is a cutoff-independent energy estimate
using the projected principal operator and its commutators, or a
regularization compatible with the reciprocal graph energy. In
either case the truncation must carry the kinematic Legendre defect
and original constraint terms into the estimate. The low-norm
consistency and limit argument can then be reused once there are
uniform trajectories.
