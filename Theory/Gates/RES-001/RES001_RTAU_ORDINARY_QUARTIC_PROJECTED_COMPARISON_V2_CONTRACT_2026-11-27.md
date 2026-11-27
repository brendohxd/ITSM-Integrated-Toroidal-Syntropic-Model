# A09.2 ordinary-to-quartic comparison on the prepared test planes

27 November 2026. This adds the registered two-plane tests and a time-domain
protocol to the [original comparison contract](RES001_RTAU_ORDINARY_QUARTIC_PAIRING_V1_CONTRACT_2026-11-24.md).
The general-planar calculation and evolved physical domain are OPEN.
R-tau UNADOPTED. Review DEFERRED. Rule9_cleared=false. physics_pass=false.
gate_effect=NONE.

## Initial data and observable

Freeze the unchanged registered R-tau action, prepared root, periodic chart,
coordinate normalization, clock and charges. Use the two named unit input
directions \(A,B\) of the [ordinary owner](RES001_RTAU_DENSITY_SYMPLECTIC_PAIR_V2_REPORT_2026-11-27.md)
as separate linear drives. Their mode content and amplitude conventions come
from that report. Use \(F_\perp,G_\perp\) from the
[quartic owner](RES001_RTAU_CONSTRAINED_FAST_TEST_LIFT_V2_REPORT_2026-11-27.md)
as the two tests. Use identical root functionals and any certified numerical
enclosures in both methods. This matrix tests couplings from the named
ordinary plane into the named quartic plane. Include complementary probes
and a leakage estimate before drawing conclusions about the full cross
operator.

For a branch where the continued lift exists, let \(O(t)=(A,B)\) and
\(F(t)=(F_\perp,G_\perp)\) denote reconstructions in the same instantaneous
fixed-charge coordinates and let \(K\) be the ambient linearized rate on
that branch. In fixed canonical density variables define
\[
 S_F=F^*\mathbb J F,\qquad C_{FO}=F^*\mathbb J(KO-\dot O),\qquad
 M_{FO}=S_F^{-1}C_{FO}.
\]
Here the adjoint uses the normalized coordinate integral with all density
factors in the canonical slots, and \(\mathbb J\) represents
\(\Omega=dq\wedge dp\). Recover physical volumes, units and weights when
changing variables or reporting physical rates. \(C_{FO}\) is the pairing
matrix. \(M_{FO}\) gives the projected rate coordinates with the stipulated
moving frame. Neither formula assumes the generator closes on four
directions. At the initial slice use the compatible background jet and
differentiate the lift when its derivative is justified.

Fix free-slot normalization and ordinary/fast projection before solving
any differentiated constraints. For an original linear constraint map
\(R(t)\), a continued lift \(L(t)\) satisfies
\(R\dot L=-\dot R L\). The equation fixes a constrained part of \(\dot L\).
The transported free slots, gauge and complementary choices fix the
remaining part. Check the differentiability of the longitudinal cofactor
and the projected inverse, including their rank and range; the zero-pivot
fallback in the static construction supplies a vector at a given root.
A derivative through that case requires its own regular chart or a
controlled change of basis.

## Calculation and comparison

1. Directly vary the unspecialized action and obtain \(KO\) from the full
   canonical rate and original differentiated constraints. Keep lapse and
   shift, clock and metric variation of the auxiliary equation, the
   Legendre response, and the current/charge and harmonic components.
2. Independently derive the same pairing from Ward identities and the
   constrained Schur reduction with the moving inverse, range projection,
   lift and adjoint weights. Keep the derivative of any transformation to
   physical-volume variables. Use the same chart, measure and probes in
   both calculations. Validate nonzero means and nonconformal fixtures
   within their demonstrated range.
3. Compare each signed entry with an absolute error enclosure. Once the
   physical rate units and error sources are fixed, preregister absolute
   and relative numerical tolerances and a refinement schedule before
   evaluating the entries. Report relative discrepancies only for
   resolved nonzero scales. Test deliberate freezing of lift and weight
   derivatives and dropping of mean terms on fixtures where those terms
   are known to contribute. A zero projection can be an informative
   result. Report whether each zero is exact, resolved within tolerance,
   or inconclusive.

The first deliverable is the prepared-slice result to the extent the
actual jet and reconstructed \(\dot O\) permit it. If the jet, range or
derivative fails, preserve the first precise dependency and its effect
on the comparison. A time series of the physical rates requires a
same-action admissible continuation, and remains conditional on it.

## Continued domain and exits

Before computing time trends, freeze a physical norm, the declared
characteristic cone, constraint residual scales and certified error
budget, kinetic and coercivity tests on the physical subspace, and the
chart and inverse bounds. Within a continued solution, report original
constraint and charge residuals, gauge/range regularity, kinetic signature,
gradient and characteristic checks, and the conditioning of the
instantaneous tests in the fixed normalization. Track a norm-conditioned
lower bound for the quartic pairing alongside the raw value. The initial
interval \(0.0614<\Omega(F_\perp,G_\perp)<0.1123\) sets the starting scale.
Report any loss of certification separately from a proven exit from the
physical domain. A justified chart change must preserve the same physical
test directions and include its time derivatives in the comparison.

For perturbations transported by an admitted Hamiltonian variational flow,
the complete two-form on them is conserved. Loss of that identity calls
for a check of the reconstructed flow, constraints and errors. A newly
reconstructed instantaneous test plane can have changing conditioning.
Track the dynamical response and its error over the certified interval.
Physical stability requires the coupled evolution or energy estimate.
A trend in a projected entry depends on the moving chart and cannot
establish instability, decay of a physical mode or cosmological impact.

## Thermodynamics and matching

If a later RES-001 candidate claims that the same operator controls both
the open-system response and this conservative response, derive the
zero-dissipation reduction at the operator level. Compare in common units,
normalization and state domain using a separately justified matching map.
The [thermal control](RES001_TWO_MODE_THERMAL_ORDERING_V1_REPORT_2026-11-27.md)
has a prescribed gyroscopic \(g\). It supplies no value for \(V\).
The projected rate matrix itself does not identify \(V\). Treat a failed
match as evidence against the proposed identification within its scope.
MAT-001 remains BLOCKED with \(K_Q\) NOT_DERIVED and \(V\) NOT_COMPUTED.
