# A16.3/A14 · Certified conditional two-time portal response

28 November 2026. The old homogeneous B1 candidate and the registered
constant-strength comparator have continuous, numerically certified
two-way linear response kernels at \(\ell=4\) on
\(0\le t'\le t\le 1/20\). They match both initial impulse-work and
sourced-current injections. **The comparator fails sustained matching
to the original dust-current ledger.** Its end-of-interval cross
response difference is resolved in both directions. This result is
conditional on the old B1 diagnostic equations and their scope.

## Original force and current maps

In the unchanged spatial and dust gauge, \(x=(q,\dot q)\) retains
all twenty components. The two input columns have zero configuration
jump and velocity jump \(R(t')^\mathsf T\) on the appropriate
material slots. Here \(R(t)\) projects the two Cartesian condensate
slots onto \((u,v)/\sigma\), \(\sigma=\sqrt{u^2+v^2}\), and reads the
reservoir slot directly. The proper-volume kinetic block is the
identity on these three material velocities. The factor of \(a^3\)
in their canonical kinetic matrix cancels against the volume factor
in a unit proper-volume force. Both branches therefore have
normalized impulse work \(1/2\) per unit force impulse when starting
from zero perturbation.

The original Euler equations, including the sourced normal multiplier,
verify all three Cartesian force lifts before taking the moving
radial combination. The exact background Friedmann constraint is
preserved. Its polynomial remainder in the reconstructed continuity
row vanishes. For the normalized number \(N_\tau\) and complex Fourier
flux \(F_\tau\), the unchanged-action bulk equation is
\(\dot N_\tau+i\ell F_\tau=0\). The original lapse and multiplier
reconstruction is retained, with \(\delta F_\tau=-\delta S_x/a\)
in this gauge. The relational number jump at injection is
\[
 (J_{\tau,\sigma},J_{\tau,r})
 =(-\dot\sigma/\rho,\,-\dot r/\rho).
\]
Both initial flux jumps vanish at every injection on the interval.
In particular the number jumps at \(t'=0\) are \(0,-5/4\), as in the
[injection-jet check](RES001_R4C1_PORTAL_RETARDED_JET_V1_REPORT_2026-11-28.md).

## Continuous kernel and checks

Let \(U(t)\) be the fundamental matrix from zero time in the fixed
phase and numerical balance of the executable. The kernel for every
causal pair of times is defined by
\[
 \chi(t,t')=\mathcal R(t)U(t)U(t')^{-1}\mathcal B(t').
\]
The reconstruction applies the same transition to the number and
flux rows. The stored artifact uses sixteen piecewise degree-fourteen
fundamental polynomials per branch. The constructor encloses the
background error, polynomial coefficient residuals, all unresolved
Taylor convolution terms and tile jumps with integer intervals.
If the forward fundamental error is \(e\), the exact transition
growth bound is \(g\), and the approximate inverse has norm bounded
by \(I_*\), the continuous two-time transition error is at most
\(e I_*(1+g)\). The inverse bound follows from the backward logarithmic
norm and a Neumann inequality. The error also includes the changes
in the source and readout associated with the background error.

The uniform displacement error for this polynomial and exact
composition is below \(1.322\times10^{-27}\) in both conditional
branches. The uniform number and flux errors are below
\(1.750\times10^{-24}\) and \(1.873\times10^{-26}\), respectively.
For the 153 stored causal grid pairs, the table entries also include
the residual of the finite-precision sample solve. An independent
Euler integration at injection times \(0\) and \(1/40\), with direct
original number and flux reconstruction, differs from the certified
sample intervals by at most \(1.29\times10^{-14}\).

At \(t=1/20,\ t'=0\), the following values are rounded for display.
Rows identify the displacement readout and columns the impulse.

| Readout ← impulse | Candidate | Constant-strength comparator | Candidate minus comparator |
|---|---:|---:|---:|
| Radial ← reservoir | \(-8.31072924\times10^{-6}\) | \(-8.26913211\times10^{-6}\) | \(-4.15971261\times10^{-8}\) |
| Reservoir ← radial | \(-8.52534183\times10^{-6}\) | \(-8.48375124\times10^{-6}\) | \(-4.15905925\times10^{-8}\) |

The expanding reflected background was recomputed. Its pressure,
velocity and metric equations preserve \(r=\dot r=0\). Both original
generator cross blocks vanish throughout the invariant subspace.
The nonzero-mode pivots retain their domain, and an independent
numerical integration gives a zero cross response in both directions.

## Sustained matching fails for this comparator

The comparator keeps the original readout and velocity blocks and
replaces only \(\gamma=(3/7)\sigma r\) by \(\gamma_0=3/7\) in the
mixed potential. With the original number and flux maps, it leaves
the exact bulk continuity residual
\[
 {\cal E}_{\rm ctrl}
 =(\gamma-\gamma_0)
 \left(-\frac{\dot r}{\rho}\,\delta\sigma
       -\frac{\dot\sigma}{\rho}\,\delta r\right).
\]
This term vanishes at the initial matching event. It subsequently
fails for both terminal impulse histories. At \((1/20,0)\) the bulk
residuals for radial and reservoir impulses are approximately
\(-1.02076081\times10^{-4}\) and \(+2.27621056\times10^{-5}\).
The terminal number-response differences are
\(+2.51528970\times10^{-6}\) and \(-2.98790376\times10^{-7}\).
The terminal diagonal displacement differences are also resolved
in the exact enclosure, at about \(+4.4780\times10^{-12}\) and
\(+4.4401\times10^{-12}\). The observed cross differences are a
conditional comparison with this failed control.

There is an exact limitation for repairing this control by changing
only the symmetric radial/reservoir potential matrix. In this class,
with the same background, kinetic, force and readout maps, exact
diagonal-response matching at each injection forces both diagonal
entries of the potential difference to vanish by the third observed
derivative. Continuity for both impulse directions then multiplies
the remaining cross difference by \((-\dot r/\rho,-\dot\sigma/\rho)\).
The retained background enclosure gives
\(0.09910487<\dot r<0.25959000\) over the full interval. Thus exact
matching of both diagonals and the original current in this class
forces the cross difference to zero as well. More general controls
with different dynamical coefficients or independently justified
current terms are outside that result.

## Evidence and disposition

- [Frozen criteria](RES001_R4C1_PORTAL_TWO_TIME_V1_SPEC_2026-11-28.md).
- [Calculation](../../../Analysis/MasterTests/r4c1_portal_two_time_v1.py),
  [receipt](../../../Analysis/MasterTests/outputs/r4c1_portal_two_time_v1_20261128/receipt.json),
  and [fundamental matrices](../../../Analysis/MasterTests/outputs/r4c1_portal_two_time_v1_20261128/fundamental.json.gz).
  70/70 checks, 230 pins and byte-identical replay of both artifacts.
- [Separate Euler and exact-error audit](../../../Analysis/MasterTests/audit_r4c1_portal_two_time_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/r4c1_portal_two_time_audit_v1_20261128/receipt.json).
  6/6 checks, 233 pins and byte-identical replay.

The conditional two-way response and the failed exact match of the
registered control are established. The proposed cross-preparation
scaling test still requires independently matched admissible
preparations. The wider physical response window, driven
thermodynamic state and independent matter-force normalization
remain open. Rule-9 review deferred. physics_pass=false.
gate_effect=NONE.
