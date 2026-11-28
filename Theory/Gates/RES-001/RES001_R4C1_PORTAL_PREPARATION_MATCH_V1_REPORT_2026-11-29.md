# A16.3/A14 B1 cross-preparation matching test

29 November 2026. No preparation with a different portal strength
satisfies the exact matching test on the old B1 shell-4 background
when initial geometry, clock rate and dust density are held fixed.
The original sourced number jumps and both diagonal impulse-response
derivatives force the original condensate and reservoir magnitudes.
The opposite reservoir sign survives these same-event derivatives
but fails when the injection time varies. The cross-response entries
were held out of the matching calculation.

This is the
[frozen preparation test](RES001_R4C1_PORTAL_PREPARATION_MATCH_V1_SPEC_2026-11-29.md),
following the
[conditional two-time response](RES001_R4C1_PORTAL_TWO_TIME_V1_REPORT_2026-11-28.md).
The action, shell, probe units and original current maps are unchanged.

## Independent controls and response derivatives

Keep \(a=C=1\), \(\dot\psi=\rho_m=1/5\) at injection. Use the
global condensate phase rotation to write \(u=\sigma>0,\ v=0\).
The tangential speed \(w=\dot v\) and reservoir amplitude \(r\)
can have either sign. The original sourced jumps
\((-\dot\sigma/\rho_m,-\dot r/\rho_m)\) fix \(\dot\sigma=0,\dot r=1/4\).
Both unit impulse work values and the zero flux jumps then retain
their verified normalization. No condensate angular charge is fixed.

Let \(x=\sigma^2,\ y=r^2,\ z=w^2\). The second observation-time
diagonal derivatives of the diagonal displacement kernels both
equal \(-3H\). Matching on the expanding branch fixes
\(H=\sqrt{3469/4620}\). To compute the third derivatives use the
archived full reduced Euler generator with position block \(A\)
and velocity block \(E\) in the acceleration row. For an impulse
on a Cartesian coordinate the third derivative vector is
\((A+\dot E+E^2)\) applied to the unit kick. In the radial
readout the extra terms are \(3R'\) applied to the second
derivative and \(3R''\) to the kick. At \(v=\dot\sigma=0\),
the \(v\)-acceleration entry of the \(u\) impulse is zero and
the radial correction is \(-3w^2/\sigma^2\). The actual diagonal
third derivatives are

\[
\begin{aligned}
 J_\sigma &=
 \frac{-385x^3-3080x^2-1320xy+8400xz-59879x-18480z}{6160x},\\
 J_r &=
 \frac{-9900x-19800y+63000z-491509}{46200}.
\end{aligned}
\]

They reproduce \(-9343/770\) and \(-458209/46200\) at the
registered event. A fixed radial projector would omit the
\(-18480z\) term in the first numerator. A separately assembled
quadratic generator gives the same two expressions.

## Friedmann and diagonal matching leave a single set of magnitudes

The exact Friedmann condition after the independent matches is

\[
 7x^3+140x^2+360xy+1680x+120y^2+3360y+1680z-7347=0.
\]

The reservoir diagonal match gives \(z=(11x+22y+37)/70\).
Substitute this in the Friedmann relation and denote its left
side by \(P(x,y)\). It is strictly increasing in each variable
on \(x,y\ge0\). Since \(P(3,0)=822>0\), the physical range
reduces to \(0<x<3\). On this interval the radial diagonal match
requires

\[
 y-1=(x-1)\frac{35x^2+195x-1416}{24(5x-22)}.
\]

Both numerator and denominator of the ratio are strictly
negative on the whole interval. Thus \(y-1\) and \(x-1\) have
the same sign. Since \(P(1,1)=0\), monotonicity excludes every
other real preparation in the declared range. The exact result
is \(x=y=z=1\).

The separate elimination audit isolates two further positive
candidate \(x\) roots of the cleared quintic, in
\((4.188,4.189)\) and \((4.343,4.344)\). Both require \(y<0\).
The apparent pole at \(x=22/5\) fails the original radial
relation before any division. The interval and sign checks
use rational arithmetic.

## Distinguish signs through the injection-time family

At one injection the matched magnitudes still allow \(r=-1\)
with \(\dot r=+1/4\). This is distinct from the reflected
trajectory with both \(r\) and \(\dot r\) reversed. Define
\(J_r(t')=\partial_t^3\chi_{rr}(t,t')|_{t=t'+}\).
An exact match of the diagonal kernel over the causal triangle
requires equality of the one-sided injection-time derivatives
of \(J_r(t')\) at zero. Differentiate the generic reservoir
expression \(A_{rr}+\dot E_{rr}+(E^2)_{rr}\) along the unchanged
background equations before imposing the event values. The
negative-reservoir preparation minus the registered preparation
gives the exact difference

\[
 \Delta(D_{t'}J_r)(0)=\frac{1178}{175}.
\]

This excludes that sign for sustained diagonal matching.
Reversing \(w\) gives equal diagonal rates and leaves the bare
portal strength unchanged. The condensate reflection
\(v\mapsto-v\) in this phase convention is a symmetry of the
unchanged action and radial/reservoir readouts. All surviving
matched preparations supply \(\gamma=(3/7)\sigma r=3/7\)
at the event. They do not give a held-out change in portal
strength for this test.

## Disposition

The first obstruction at a different magnitude is the simultaneous
Friedmann and initial diagonal third-derivative match. The
opposite reservoir sign fails at the subsequent injection-time
diagonal condition. This completes the cross-preparation
feasibility check in the fixed geometry/clock/dust class. The
conditional kernel and its constant-control continuity discrepancy
remain as computed. Changes to those independent controls or to
the dynamics require a separate physical matching calculation.
Physical response window, driven thermal exchange and the
independent cosmological matter-force coupling remain open.

The original Euler calculation passes 11/11 and the separate
quadratic-generator and elimination audit passes 6/6.
Rule-9 review DEFERRED. physics_pass=false. gate_effect=NONE.

- [Calculation receipt](../../../Analysis/MasterTests/outputs/r4c1_portal_preparation_match_v1_20261129/receipt.json)
- [Separate audit receipt](../../../Analysis/MasterTests/outputs/r4c1_portal_preparation_match_audit_v1_20261129/receipt.json)
