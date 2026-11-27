# A16.3/A14 · R4C1 two-way conservative portal response

27 November 2026. Bounded diagnostic of the unchanged R4C1 action.
No thermal state or new matter matching is assumed. The full susceptibility
is OPEN. Review DEFERRED. physics_pass=false. gate_effect=NONE.

## Registered starting point and probes

Use the old homogeneous B1 diagnostic, not the later B1-frame family.
At the registered event \(a=C=1\), \(H^2=3469/4620\) on the expanding
branch, \((u,v,r)=(1,0,1)\), \((\dot u,\dot v,\dot r)=(0,1,1/4)\),
\(g_r=3/7\), and the spatial frame and regulator background vanish.
The [quadratic-action owner](RES001_R4C1_B1_REDUCED_KINETIC_V1_REPORT_2026-10-29.md)
certifies the instantaneous nonzero-mode constraint pivots and reduced
kinetics. The [A16.2 history owner](RES001_A16_VOLTERRA_EVOLUTION_V2_REPORT_2026-11-19.md)
provides a bounded evolution in the conditional equations. Inherit each
owner's domain and status. Neither supplies a physical frequency window.

Start with the registered nonzero torus shell \(\ell=4\). Define the real
quadratures by the registered periodic chart and dust-clock and spatial
gauge. Retain the phase tangent as part of the dynamical complement.
For \(s=u^2+v^2>0\), use radial condensate perturbation
\(\delta\sigma=(u\delta u+v\delta v)/\sqrt{s}\) and reservoir perturbation
\(\delta r\). Apply separate infinitesimal forces conjugate to the two
readouts with the same proper-time, mode and volume conventions.
Implement the perturbation probes as linear sources for relational
observables in the constrained quadratic problem. Verify their lift and
continuity/Ward identities, including any probe-source contribution.
Start the retarded response with zero initial perturbations and no
independent drive to the other dynamical variables.

Match or explicitly control the reconstructed dust clock-current density
\(N_\tau\) and actual coordinate flux \(F_\tau\), including the shift,
rather than a frame-velocity proxy. Use the
[matched-current result](RES001_A16_MATCHED_CURRENT_V1_REPORT_2026-11-16.md):
matching those currents and the initial geometry removes the earlier
initial density-rate discrepancy, while a difference in the scalar
pressure preparation still affects the flux rate and area acceleration.
Keep initial preparation and source channels explicit. Demonstrate
matching of diagonal response, probe work and relevant state variables
independently of the two cross entries. If simultaneous matching is
overdetermined, report which condition fails, with the residual.

## Exact bare prediction and symmetry control

For the [frozen action](RES001_R4C1_ACTION_FREEZE_2026-09-25.md),
\(W=g_rsr^2/4\). The mixed Cartesian potential derivatives are
\((W_{ur},W_{vr})=g_r r(u,v)\). In the radial and phase basis the direct
radial derivative is \(g_r\sqrt{s}\,r\) and the phase derivative is
zero. At the registered B1 event the radial coefficient is \(3/7\)
per unit background proper volume in the action units. These identities
and the zero-\(r\) direct limit were checked by exact differentiation.
At \(u=0\), a condensate with \(v\ne0\) still has a radial channel.
The direct potential enters the quadratic Lagrangian with a minus sign
and the inverse displacement response with a plus sign.

For the full null control use the invariant branch \(r=\dot r=0\),
with the background constraints solved again. The action is even under
the independent reservoir reflection \(r\mapsto-r\). This branch is
fixed under the reflection. The reservoir perturbation is odd, whereas
the condensate, geometry and dust observables are even. The quadratic
action and an equivariant constraint reduction therefore have no mixed
odd–even block. Check the range and probe lift on this branch before
using it as a numerical control. A trajectory that only crosses \(r=0\)
has a vanishing bare portal derivative at the crossing, while terms
such as \(\dot r\,\delta\dot r\) in its stress can still mediate a
coupled response. Repeat the time-dependent analysis if a change of
preparation changes the admissible domain.

## Actual calculation and comparisons

1. Reconstruct the original nonzero-mode constraints and the canonical
   and Euler–Lagrange source maps. Keep the moving radial basis and
   background derivatives. Record the bare portal Hessian at fixed
   geometry, mixed geometry terms and algebraic Schur correction in a
   frozen variable partition. Then retain the effects of the remaining
   dynamical modes in the two-readout retarded reduction. The individual
   terms depend on the partition; the total comparison uses the same
   physical source and readout conventions in both methods.
2. Compute both causal responses on the evolving B1 solution using
   the registered generator or equivalent quadratic equations. Report
   the two-time kernel \(\chi_{ij}(t,t')\). A single transfer function
   \(\chi(\omega)\) presumes a stationary problem. An instantaneous
   frequency split may be computed as a frozen-coefficient diagnostic,
   with its scale separation and error required before calling it a
   physical frequency approximation. The symmetric constant portal term
   is a bare prediction. Constraint and dynamical elimination can add
   dispersive terms even when the bare interaction is a potential.
3. Compare with the [ordinary potential-control family](RES001_TWO_MODE_RESPONSE_CONTROLS_V1_NOTE_2026-11-27.md).
   Freeze a constant-strength baseline matched at one admissible
   preparation and reserve other preparations for a held-out comparison.
   When varying \(\sqrt{s}\) or \(r\), recompute the same-action initial
   background and constraints. Require feasible independent matching
   before assigning response changes to the portal. Also check the
   reflected solution and a constant control that reproduces the B1
   reference at the frozen event. An ordinary potential with the same
   background dependence can reproduce the bare scaling. The scaling
   discriminates the specified portal from the constant-strength
   comparator within this test.
4. Report both response directions, signed errors, physical units,
   conditioning and convergence with refinement. Check the full
   reflected-branch null, zero probe, omission of the reconstructed
   flux on a sensitive fixture, and the difference between fixed and
   moving source/readout maps. Deliver the scoped two-way response or
   the first failed admissibility or matching check. Do not use a
   static Hessian entry as evidence for a complete physical transfer.

The next substantive calculation starts with the actual B1 probe lift
and the linearized Ward/current check. Thermal exchange and its entropy
ledger need a specified driven state and operator. The portal coefficient
is a declared classical action input. The
[MAT-001 input screen](../MAT-001/MAT001_NEXT_STAGE_INPUT_SCREEN_V1_2026-10-27.md)
still requires independent physical identification of the matter-force
residue and nonlinear normalization.
