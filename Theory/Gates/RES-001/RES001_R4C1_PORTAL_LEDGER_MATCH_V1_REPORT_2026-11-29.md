# B1 original-current matching fixes the portal preparation

29 November 2026. On the conditional old B1 shell-4 equations at
\(a=C=1\), the original dust number and flux responses and the
reservoir diagonal response force the same preparation as the
registered event, up to condensate phase and reflection. This
extends the [fixed-clock and fixed-density result](RES001_R4C1_PORTAL_PREPARATION_MATCH_V1_REPORT_2026-11-29.md)
by allowing both the clock rate and the positive dust density to
vary. The wider match still leaves no preparation that changes the
bare portal strength. No cross-response entry is used in the proof.

## Necessary matches from the original source and readout

The [contract](RES001_R4C1_PORTAL_LEDGER_MATCH_V1_SPEC_2026-11-29.md)
keeps the action and retarded unit sources. Rotate to \(u=\sigma>0\),
\(v=0\) at injection. Leave the real \(r,\dot r,\dot v,p=\dot\psi\)
and the positive \(\rho_m\) free.
Keep the expanding Friedmann branch. The original radial number
jump fixes \(\dot u=0\). The second reservoir diagonal derivative
is \(-3H\), hence \(H=\sqrt{3469/4620}\) under the match.

Write \(\widehat F=F_\tau/i\) for the real Fourier flux quadrature,
using the same phase in both preparations. Use the complete original
constraint solution \(F_\tau=-\delta S_x/a\). With generator \(G\)
the first and second observation-time flux derivatives are the
rows \(\dot F+F G\) and \(\ddot F+2\dot F G+F(\dot G+G^2)\)
acting on the appropriate unit injection. Dots on the rows use the
unchanged action's background equations. There is no derivative of
the source in observation time at fixed injection. The exact first
derivatives in the two directions \(\sigma,r\) are \(0,5\dot r/44\).
The second column therefore fixes \(\dot r=1/4\). The original
reservoir number jump \(-\dot r/\rho_m=-5/4\) gives
\(\rho_m=1/5\).

The exact second flux derivatives are

\[
\begin{aligned}
\widehat F''_\sigma &=
 -\frac{u(360r^2+21u^4+280u^2+1680)}{7392},\\
\widehat F''_r &=
 -\frac{-346500p\dot r+247500r^3+371250ru^2
                +3465000r+3331\sqrt{4006695}\,\dot r}{7623000}.
\end{aligned}
\]

Here primes are observation-time derivatives at injection and the
subscript labels the source. A separate quadratic-action generator
and its reconstructed longitudinal shift give exactly the same
flux derivatives.

## Magnitude exclusion and sign

Put \(x=u^2,\ y=r^2\), and \(z_*=(\dot v)^2+3p^2-3/25\).
Under the constraints already derived, the reservoir diagonal third
derivative and Friedmann equations of the fixed-control calculation
hold with \(z_*\) replacing its tangential square. Thus
\(z_*=(11x+22y+37)/70\), and

\[
 P(x,y)=7x^3+140x^2+360xy+1944x+120y^2+3888y-6459=0.
\]

Positivity and \(P(3,0)=822\) imply \(0<u<\sqrt3<2\).
Matching the radial second flux derivative to the registered event
requires \(360y=2341/u-21u^4-280u^2-1680\).
Substitution into \(P=0\) gives exactly \((u-1)Q(u)/(1080u^2)=0\),
where

\[
\begin{aligned}
Q(u)={}&441u^9+441u^8-2919u^7-2919u^6-250103u^5\\
 &-348425u^4-2388425u^3-1171105u^2-24919945u-5480281 .
\end{aligned}
\]

On \(0<u<2\) the first two terms are at most \(10584u^5\).
All other coefficients are nonpositive with a strict negative
constant. Hence the unique physical solution is \(u=1\).
It gives \(y=z_*=1\). The independent exact root count confirms
there is no zero of \(Q\) in the physical range. Its positive
root above 2 already fails the Friedmann restriction.

The reservoir second flux match now selects \(p=1/5\) when
\(r=+1\). If \(r=-1\), it requires \(p=-3293/35\).
That would imply
\((\dot v)^2=28/25-3p^2=-1301207/49\), outside the real
phase space. The positive branch gives \((\dot v)^2=1\).
Remaining phase/reflection freedom leaves the same bare strength
\(\gamma=3/7\).

## Scope and implication

At fixed initial scale and conformal factor, a change in the portal
strength requires a change in at least one of the tested controls.
The result uses only necessary same-event conditions. Any exact
two-time matching over the causal triangle must satisfy them.
Preparation magnitude and sign exclusion can therefore be decided
without evolving new unmatched histories. The calculation establishes
identifiability within this specified preparation class. It leaves
comparators with different geometry or dynamics and the physical
response window outside the result.
The thermal exchange state and independent MAT-001 identification
remain open.

The original Euler calculation passes 9/9 and the separate
quadratic reconstruction and root audit passes 5/5.
Rule-9 review DEFERRED. physics_pass=false. gate_effect=NONE.

- [Calculation receipt](../../../Analysis/MasterTests/outputs/r4c1_portal_ledger_match_v1_20261129/receipt.json)
- [Separate audit receipt](../../../Analysis/MasterTests/outputs/r4c1_portal_ledger_match_audit_v1_20261129/receipt.json)
