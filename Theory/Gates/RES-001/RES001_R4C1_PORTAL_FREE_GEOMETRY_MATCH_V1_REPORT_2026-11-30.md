# B1 normalized portal matching with the initial geometry free

30 November 2026. Within the unchanged conditional homogeneous old B1
shell-4 experiment, allowing both initial scale and conformal value to
vary does not yield a matched preparation with different bare portal
strength. The original sourced number and flux controls, expanding
Friedmann equation and reservoir diagonal response fix the scale and
material data. The initial conformal value is exactly invisible to the
specified normalized experiment. The conclusion is global in the
declared positive-scale, positive-density preparation sector with a
nonzero radial condensate readout. The cross-displacement entries are
held out.

## Independent controls with moving injection and observation maps

Use the [certified conditional two-time response](RES001_R4C1_PORTAL_TWO_TIME_V1_REPORT_2026-11-28.md)
and the [original ledger construction](RES001_R4C1_PORTAL_LEDGER_MATCH_V1_REPORT_2026-11-29.md).
Keep the same Fourier shell, coordinate time and unit proper-volume
force. At injection rotate to \(u>0,v=0\), leaving \(a,C,H,u,\dot u,\dot v,r,\dot r,p,\rho_m\)
free within the declared branch. The normal multiplier reconstruction
gives \(J_{\tau,\sigma}=-\dot u/\rho_m\) and
\(J_{\tau,r}=-\dot r/\rho_m\) in this orientation. Thus the radial
number jump fixes \(\dot u=0\). As in the two-time owner, the flux jumps
vanish and the proper-volume source kick cancels the common \(a^3\) from
the kinetic impulse normalization. The corresponding initial normalized
work is one half for either probe.

Let \(\widehat F=F_\tau/i\) in the real Fourier quadrature. Its
reconstructed row is \(-\delta S_x/(ia)\). With the complete generator
\(G\) and its unchanged background derivative, the first two observation
derivative rows are \(\dot F+FG\) and
\(\ddot F+2\dot F G+F(\dot G+G^2)\). These are derivatives in observation
time at a fixed source event. The reservoir diagonal second derivative
is \(-3H\), and the two first flux derivatives are \(0,5\dot r/44\),
independent of \(a,C\). Matching them and the number jumps gives
\[
 H=\sqrt{3469/4620},\qquad \dot r=1/4,\qquad \rho_m=1/5.
\]
These conditions leave \(a,C\) and the material variables unassigned.

At those values put \(K=r(10r^2+15u^2+140)\). The second observation-time
flux derivatives after the previous matches are
\[
 \begin{aligned}
 \widehat F''_{\sigma} &=-u(360r^2+21u^4+280u^2+1680)/7392,\\
 \widehat F''_r &=-(-346500p+99000K+3331\sqrt{4006695})/30492000.
 \end{aligned}
\]
The source-event derivative adds an independent constraint. At each
injection the kick gives \(J_{\tau,r}(t')=-\dot r(t')/\rho_m(t')\).
The background equations give
\[
 \frac{dJ_{\tau,r}}{dt'}
   =\frac{-\ddot r+\dot r\dot\rho_m/\rho_m}{\rho_m}
   =\frac{28p\dot r+K}{70\rho_m}.
\]
In particular the Hubble factors cancel and the density time derivative
retains its \(2p/5\) term. After fixing \(\dot r,\rho_m\) this is
\((7p+K)/14\), with reference value \(416/35\). It is a necessary
condition for matching the original injected number on the causal
triangle. It uses neither cross displacement entry.

The reservoir second flux derivative fixes \(K-7p/2\) and the injection
derivative fixes \(K+7p\). Their determinant in \((p,K)\) is \(-21/2\).
The unique result is \(p=1/5,\ K=165\). In particular \(r>0\), so the
opposite reservoir sign and zero reservoir amplitude fail already
in the combined original-current controls.

## Global signed magnitude and scale exclusion

The radial second flux derivative fixes
\[
 y=r^2=\frac{2341/u-21u^4-280u^2-1680}{360},
 \qquad 0<u<2341/1680.
\]
On \(y>0\), its derivative along this level relation obeys
\[
 -y'=\frac{360y/u+105u^3+840u+1680/u}{360}>2u.
\]
Thus \(y>0\) is a connected interval and
\[
 2\sqrt y\,\frac{d}{du}[\sqrt y(10y+15u^2+140)]
  =(30y+15u^2+140)y'+60uy<0 .
\]
The target \(K=165\) is attained at \(u=r=1\), and the strict derivative
excludes all other magnitudes in scope. A separately constructed
quadratic-action reconstruction gives the same flux controls. Its
Sturm count for the squared equation on \(0<u<2341/1680\) is one,
with the signed branch furnished by the original ledger.

At the resulting material and rate values the Friedmann residual is
\((1-\dot v^2)/2\), giving \(\dot v^2=1\). The two orientations of
\(\dot v\) are related by condensate reflection in the chosen phase
convention. At these values the reservoir diagonal third derivative
minus its matched value is \(16(1-a^{-2})\). This is the retained
shell-4 gradient term. Since \(a>0\), the match fixes \(a=1\).
The action audit recovers the reference diagonal third derivatives
\(-9343/770\) and \(-458209/46200\), including the changing radial
projector in the former. No additional radial diagonal condition is
needed for the global exclusion.

After the preliminary matches on \(\dot u,H,\dot r,\rho_m\), the
Jacobian of the five deciding controls in \((a,u,r,\dot v,p)\) has
determinant \(530625/94864\) at the positive tangential sign. After
phase alignment and the zero radial jump, the rank is eight in the
nine variables \((a,H,u,r,\dot v,\dot r,p,\rho_m,C)\), including the
three preliminary controls that fix \(H,\dot r,\rho_m\).
Omitting the injection derivative from this *minimal deciding subset*
would leave a local one-parameter family on which
\(d(ur)/du=-151/48\) at the reference. This diagnostic concerns that
subset and does not rule out other possible sets of deciding controls.

## The conformal direction and interpretation

The original reduced generator, normalized number and flux rows,
Friedmann equation, and all background rates except the \(C\) rate
have exact zero dependence on the initial conformal value. In the
number row, \(C^4\delta E_m/\rho_m\) cancels the \(C^{-4}\) of the
reconstructed dust slot. The original dust slot itself retains its
dependence on \(C\). The source still includes the Ward-required clock
component \(-\dot q_{\rm material}/C\) for each unit drive. It is
absorbed by the declared lapse and normal reconstruction as in the
two-time owner, leaving the same reduced kicks and normalized work.
Under \(\dot C=2pC/5\), changing \(C(0)>0\) only rescales that conformal
history for the same matched slots of this diagnostic.
The unnormalized observables or a comparison in a different time
convention need their own readout calculation.

Every matched preparation therefore retains the bare value
\(g_rur=3/7\) at injection. The degeneracy along \(C(0)\) yields the
same normalized displacement and ledger histories on their common
conditional interval. It cannot be used to vary the held-out bare
strength. This closes the requested same-action preparation feasibility
test in this homogeneous branch. The earlier constant-strength
comparator's sustained current failure still applies. Other dynamics,
inhomogeneous configurations, physical EFT admission, driven thermal
exchange and independent MAT-001 normalization remain open.

## Verification

The [frozen test](RES001_R4C1_PORTAL_FREE_GEOMETRY_MATCH_V1_SPEC_2026-11-30.md),
[original Euler receipt](../../../Analysis/MasterTests/outputs/r4c1_portal_free_geometry_match_v1_20261130/receipt.json)
and [independent quadratic and Sturm audit](../../../Analysis/MasterTests/outputs/r4c1_portal_free_geometry_match_audit_v2_20261130/receipt.json)
give 8/8 and 6/6 checks with 248 and 250 pinned inputs and byte-identical
replays. The first audit reached the serializer and failed there on a
SymPy integer. Its executable and local log are retained. V2 exports
the exact root count as a native integer. Review DEFERRED,
`physics_pass=false`, `gate_effect=NONE`.
