# R4C1 portal response · Constrained probe lift and dust-current source

27 November 2026. The two pure relational forces are consistent with all
22 original linear Euler rows at the registered old B1 event on the
\(\ell=4\) comoving shell. The pure reservoir force includes a dust-clock
source fixed by covariance. The pure source pair therefore fails a
source-free matter-current match at this event. This is a property of the
declared forcing, not a failure of the unforced dust continuity law.
The evolving susceptibility and physical frequency window remain OPEN.
Review DEFERRED. Rule9_cleared=false. physics_pass=false. gate_effect=NONE.

## Readouts and original source

The [response contract](RES001_R4C1_PORTAL_RESPONSE_V1_CONTRACT_2026-11-27.md)
uses \(X=(\sigma,r)\) with \(\sigma=\sqrt{u^2+v^2}\), separate force
quadratures and a common background proper-volume convention. A pure
relational force on \(X\) comes from the density
\(\sqrt{-g}\,f_X[X-\bar X(\tau)]\), with the profile fixed as an
infinitesimal external scalar, and \(\bar X\) evaluated on the
unperturbed solution at the same dust-clock reading.
Since \(\dot\tau=C\), its original source slots are \(f_X\,dX\) and
\(-f_X\dot X/C\) in the dust clock equation. At the background the
bracket is zero. Hence the perturbing density contributes no separate
linear metric source, and the term with the external profile derivative
is second order. This argument is at first order in the forces and
perturbations.

The row for the time gauge generator contains
\((-\dot u,-\dot v,-\dot r,-\dot\psi,-C)\) in the corresponding
field slots. Contracting the complete source covectors against the
original time and spatial generators and their derivative parts gives
zero. Dropping the dust-clock term gives a time-gauge contraction of
\(-f_X\dot X\). In the dust-clock gauge the force acts only on the chosen
readout in the reduced equation. The original clock equation still
carries the source when lifted back.

## Lift through action and original Euler equations

Use the exact original quadratic/Euler export, the original nonzero-mode
shift and auxiliary solve and the full field reconstruction of the
[finite-mode owner](RES001_R4C1_G3N5_DUST_FINITE_K_REPORT_2026-10-11.md).
Write the reconstructed state as \(Q_b x\), \(x=(q,\dot q)\).
Let \(P\) be the complete source covector per unit proper background
volume, \(\mathcal F\) the gauge embedding, and \(K\) the reduced
kinetic block divided by the background volume. Then
\[
 \delta\ddot q=K^{-1}\mathcal F^\dagger P,\qquad
 B_f=(0,\delta\ddot q),\qquad
 \delta\partial_t(Q_bx)=Q_b B_f
\]
for the source increment at fixed state. The last expression reports
the change of field rates when a force is applied. The normal
multiplier is also solved algebraically in the original equations.
The direct source increment to that algebraic value is zero for both
forces at the event. Its rate via the changing reduced state is
retained in the saved columns. The actual lapse, shift, regulator,
dust multiplier and original gauge rows are included.

Insert the state, rate and acceleration lifts into the unspecialized
linear Euler rows with the original source covector. The unforced
terms, including the moving-map terms, reproduce all 22 original
equations. The force terms plus the original source also cancel in
all 22 equations. The independent quadratic kinetic export reproduces
the reduced accelerations. At \(u=1,v=0\), a unit radial force
gives \(\delta\ddot u=1\) and a unit reservoir force
gives \(\delta\ddot r=1\), with all other reduced acceleration increments
zero. This specifies the input columns. The cross response develops
through subsequent coupled evolution.

## Ward and dust ledgers

The unperturbed current has
\(j_\tau^\mu=-\epsilon C^2\nabla^\mu\tau\) and constant comoving
normalization \(n_0=a^3\rho_m/C\). With the additional relational
source the normalized original continuity equation at linear order is
\[
 \partial_t N_\tau+i\ell F_\tau
   = -\frac{\dot\sigma\,f_\sigma+\dot r\,f_r}{\rho_m}.
\]
All terms on the right have the time-rate dimensions used on the left.
This result follows from the original \(\tau\) variation with the
source's volume factor and repeats in the independently reconstructed
current \(N_\tau\), including the dust multiplier and metric trace.
\(F_\tau\) is the actual coordinate flux including the shift.

At the prepared event \(\dot\sigma=0,\dot r=1/4,\rho_m=1/5\).
The following are increments at a fixed reduced state for unit
proper-volume input. They are initial source coefficients rather than
finite-time forced trajectories.

| Probe | Clock equation source | Dust multiplier rate increment | \(N_{\tau,t}\) increment | \(F_{\tau,t}\) increment |
|---|---:|---:|---:|---:|
| Radial | \(0\) | \(0\) | \(0\) | \(0\) |
| Reservoir | \(-1/4\) | \(-1/4\) | \(-5/4\) | \(0\) |

The reservoir drive adds a scalar energy-rate increment of \(1/4\)
and the clock contribution removes the same amount from the dust
energy-rate ledger at this event. The current source is therefore
independent of the initial flux mismatch found in the earlier
[matched-preparations comparison](RES001_A16_MATCHED_RESERVOIR_V1_REPORT_2026-11-16.md).
Matching the unforced flux, even exactly, does not remove the
forced density-rate source. Away from the initial turning point
the radial force can also source the dust ledger through \(\dot\sigma\).

A diagnostic extra force \(f_\psi=-5f_r/4\) at the prepared event
makes the explicit dust source zero for a reservoir drive. It delivers
an additional reduced force-field acceleration of \(-5f_r/12\) and
has zero immediate coordinate flux-rate increment. This fails the
pure-drive condition. It is recorded as a control for the current
balance and was not substituted for the registered reservoir probe.

For the reflected \(r=\dot r=0\) preparation the Friedmann constraint
is recomputed on the expanding branch. At that point the exact
original value, velocity and acceleration Euler matrices have zero
reservoir–even cross blocks, as required by the reflection argument.
This is an exact zero-source/response null control at linear order in
the stipulated symmetry sector. No time-domain certificate was
computed on the changed preparation.

## Verification and disposition

- [Frozen specification](RES001_R4C1_PORTAL_PROBE_LIFT_V1_SPEC_2026-11-27.md).
- [Primary executable](../../../Analysis/MasterTests/r4c1_portal_probe_lift_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/r4c1_portal_probe_lift_v1_20261127/receipt.json).
  43/43 checks, 217 pins, byte-identical replay.
- [Separate clock-source and kinetic audit](../../../Analysis/MasterTests/audit_r4c1_portal_probe_lift_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/r4c1_portal_probe_lift_audit_v1_20261127/receipt.json).
  11/11 checks, 220 pins, byte-identical replay. The audit derives the
  clock source by variation and uses a separate reduced kinetic export.
- All inherited pinned inputs and available sidecars retain their bytes
  and modification times. These are two computational checks under the
  same deferred-review policy.

Use the same sourced current ledger for candidate and comparator if
continuing with the pure relational drives. The comparison must
demonstrate matching of this ledger and of the reconstructed flux
where required. A strictly source-free comparison would first need
a separately specified probe or a compatible preparation. Neither
the reservoir portal nor this source construction gives a thermal
bath or the matching invariant \(V\). MAT-001 remains BLOCKED.
