# A09.2 general planar Ward trace and higher ordinary energy

30 November 2026. The actual ordinary principal Ward identity extends
to the general planar curvature trace without assuming conformal
metric evolution. The positive ordinary principal form persists
conditionally in a nonconformal neighborhood. The actual fast
auxiliary-gradient source and the nonlinear compensated-density law
have sufficient regularity for an ordinary \(H^2\) estimate on the
balanced supplied branch. The full reconstructed ordinary flux
remainder at this order remains open.

## Exact directional Ward identity on a mixed metric

For \(h>0\), let \(H=h^{-1}\), \(\kappa=H^{zz}\),
\(n_i=\delta_i^z/\sqrt\kappa\), and \(n^i=H^{iz}/\sqrt\kappa\).
Use the shift direction \(\ell^i=H^{iz}/\kappa\), and define
\(P_\perp^{ij}=H^{ij}-n^i n^j\).
At fixed fields and fixed metric spatial derivatives take
\[
 \delta(DV^i)=\gamma e\,\ell^i,\qquad
 \delta(DS^i)=Ne\,\ell^i .
\]
In a temporary orthonormal frame aligned with \(n\) this gives
\(\delta K_{ab}=-e n_a n_b\) and
\(\delta X^a=e(V\cdot n)n^a\) for the normal frame rate.
The variation of \(X+KV\), the spatial-normal normalized frame
derivative and the spatial-spatial frame derivative each vanish.
These are the same pointwise tensor cancellations as in the
prepared Ward calculation, with the coordinate direction now
obtained from the full inverse metric. The independent
differential-geometry connection terms at fixed fields and metric
gradients do not change under this derivative variation.

The ADM kinetic term contributes exactly
\(M_P^2 e\,\operatorname{tr}_\perp K\). Its quadratic \(e\) term
is zero because the change of \(K\) has rank one. The ordinary
scalar, alignment, force and regulator terms have no dependence
on the varied ordinary frame gradient or shift gradient in
this direction. Multiplying by the physical \(Nv\) measure
and using \(K_{ij}=U_{ij}/(2N)\) in the material metric rate
gives
\[
 \gamma\ell^i L_{D V^i}+N\ell^i L_{D S^i}
    =\tfrac12 v M_P^2 P_\perp^{ij} U_{ij}.
\]
Even for a mixed metric \(P_\perp^{iz}=0\), so the contraction
is transverse. It keeps the transverse components of
\(\ell\) in the shift and frame rows. The conformal
specialization reproduces the earlier identity.

## Curvature trace and the prepared positive principal form

Perform the existing stationary shift-gradient Schur reduction
at principal order. The Ward direction yields zero second
derivative coefficient along the frame-gradient vector \(\ell\)
in the reduced spatial Hessian \(G\). In the mixed block \(B\)
its column pairs with the material velocity as
\[
 (B\ell)\cdot U=\frac{v M_P^2}{2\gamma}P_\perp:U .
\]
This is a property of the principal Schur coefficients. The
full nonlinear shift constraint and its sources still determine
the lower-order reconstruction.

From the actual normalized other-action equation, let
\[
 C_h=-\tfrac12 M_P^2\kappa P_\perp,\qquad
 b_i=\gamma H^{iz}/v=(\gamma\kappa/v)\ell^i .
\]
On the principal ordinary graph the curvature row is
\(C_h:D\delta h=b\cdot\delta\pi_V\), in real spatial
derivative convention. At frozen coefficients the canonical
momentum flux gives
\[
 b\cdot\delta\pi_{V,t}
   =-\frac{\gamma\kappa}{v}
       D\left(\frac{v M_P^2}{2\gamma}P_\perp:\delta U\right)
   = C_h:D\delta U_h .
\]
The spatial Hessian column drops out by the exact Ward
direction. Hence the moving curvature trace used in the
reconstruction gives the correct invariant principal graph
at each metric. Its space and time derivatives contribute
to the variable-coefficient remainder.

At a fixed point write the real canonical gradient/momentum
pair as \(X,P\), \(U=M_o^{-1}(P-BX)\), where \(M_o\) is the
ordinary kinetic Schur block. Its first-order flux matrix
is the block swap times the Hessian of
\(\tfrac12[(P-BX)^\mathsf T M_o^{-1}(P-BX)-X^\mathsf T G X]\).
Thus the canonical quadratic form symmetrizes the frozen
flux. Restriction to the invariant curvature graph keeps
this identity. The exact stationary direction is
\((X,P)=(\ell,B\ell)\), with \(\ell\) embedded in the
frame-gradient slots. It has \(U=0\), \(G X=0\), and obeys
the curvature graph since \(B\ell\) is a metric momentum
column. It is retained. The density is the other zero-speed
coordinate in the compensated principal system.

The complement of this stationary direction has the
prepared positive energy and invertible complementary
block from the whole-root Ward owner. On the nearby
nonconformal branch, use a continuous basis of the curvature
kernel and stationary complement and the same compensation
of the stationary coordinate by the complementary inverse.
Positivity of the complement and invertibility persist
under sufficiently small changes of the full coefficients.
This gives a conditional symmetrizer neighborhood for the
ordinary principal coefficients, with both stationary
coordinates kept. It does not transfer the prepared numeric
margins to a background that has not been constructed.

## Higher forcing and conditional ordinary estimate

With balanced \(Z,\pi_\psi\in H^3\), the full action's
ordinary auxiliary-gradient source is
\(-(\partial_q d)s\,DZ\) in the metric slots, from
\(-d(DZ)s\) in the regulator. It lies in \(H^2\) on the
supplied geometry. No ordinary gradient column of this term
occurs in the canonical differentiated flux. The ordinary
local force and regulator terms use the remaining smooth
field multipliers. A derivative of \(DZ\) in the ordinary
flux would falsely demand a higher fast order.

On the exact Ward branch the nonlinear compensated
other-action equation has the structure
\((\partial_t-S^zD)\Sigma=-N\operatorname{tr}K\,\Sigma+R_\Sigma\).
At the balanced higher orders \(p,s,Z\in H^3\). The flux
sources \(D(MF_s)\), \(D(Np)\) and \(DZ\) are \(H^2\).
The material metric/frame rates and extrinsic curvature
are \(H^2\) from the ordinary lower baseline, so their
products and the retained ordinary force work are \(H^2\)
as well. The reaction multiplier is \(H^2\), and the
reconstructed shift is \(H^3\). For initial \(\Sigma\in H^2\)
this yields the conditional scalar estimate
\[
 \frac{d}{dt}\|\Sigma\|_{H^2}
 \le C(\|S^z\|_{H^3}+\|N\operatorname{tr}K\|_{H^2})
                  \|\Sigma\|_{H^2}+\|R_\Sigma\|_{H^2}.
\]
This uses the actual \(\Sigma\) equation and its Ward scope.
It neither renames physical dust density as \(\Sigma\)
nor assumes \(\Sigma\) has \(H^2\) merely because the lower
spatial reconstruction yields \(H^1\).

For a represented ordinary system \(Y_t=A_oDY+R_o\)
on the positive Ward neighborhood, take
\(E_o=\sum_{j=0}^2\langle D^jY,H_o D^jY\rangle\).
The top flux uses \(H_o A_o=(H_o A_o)^\mathsf T\).
The commutator at order two is
\(2(DA_o)D^2Y+(D^2A_o)DY\), bounded in \(L^2\)
from \(A_o,Y\in H^2\) in one dimension. With the
bounded symmetrizer rate and \(R_o\in H^2\) this yields
the usual \(H^2\) energy inequality. The actual auxiliary
source above and nonlinear compensated-density source
fit these orders. A full estimate still needs the
reconstructed ordinary shift-Schur flux remainder and the
moving trace and stationary-coordinate terms at \(H^2\)
after the spatial derivative of the flux. The existing
initial weak ordinary flux bounds cannot be promoted to
that statement. This is the next composition with the
time-tangent fast estimate.

## Verification and remaining scope

The [Ward and canonical calculation](../../../Analysis/MasterTests/outputs/rtau_general_ordinary_higher_ward_v1_20261130/receipt.json)
and [independent mixed-metric and regulator audit](../../../Analysis/MasterTests/outputs/rtau_general_ordinary_higher_ward_audit_v1_20261130/receipt.json)
each passed 5/5 and replayed byte for byte.
The tests preserve the transverse inverse metric entries
and exact curvature-momentum factors and separately check
the ordinary auxiliary-gradient column.

Actual nonlinear ordinary and fast composition, stronger-background
existence, and the physical evolution interval remain open.
Review DEFERRED. physics_pass=false, gate_effect=NONE.
