# A04.4 isolated interior and exterior quadrupole

12 December 2026. The same static templates are evaluated on a common
unit Plummer monopole, with a quadrupole density coefficient
r^2(1-r^2/4)^3 for r<2 and zero outside. Its bounded ratio to the
positive monopole density permits a sufficiently small physical
perturbation of either sign. The declared acceleration scale is
a0=1 in the dimensionless fixture. Compare the radial and angular
test-particle acceleration coefficients per unit quadrupole amplitude.

At small radius the Plummer Newtonian field is proportional to r and
the static nonlinear coefficients have T proportional to r^(1/2) and
A/T tending to 2. The regular quadrupole has power
(sqrt(57)-3)/4 in the scalar and parent sectors, solving
p(p+3/2)=3. At large radius T is proportional to 1/r and the decaying
power is -sqrt(3). The Newton-like field has powers 2 and -3.
The scalar coefficients of the matched templates share the same
leading ratio and powers. The finite numerical endpoints use these
Robin asymptotes. A single coupled interior/exterior boundary-value
solve for each potential uses continuous potential and radial flux
at r=2. Boundary sensitivity compares cutoffs [0.001,100] and
[0.0001,1000]. Separate solver refinement tightens tolerance on the
wider interval.

| Pair | Max radial difference | Max angular difference | Summed cutoff and solver discrepancy |
| --- | ---: | ---: | ---: |
| P0-B vs lambda=1/2 | 0.0013546 | 0.0024688 | 3.24e-10 |
| lambda=1/2 vs 2 | 0.0021971 | 0.0040888 | 2.36e-10 |
| lambda=2 vs 8 | 0.0024327 | 0.0046335 | 3.35e-10 |

Maxima are on the common readout interval [0.2,8]. Every discrepancy
passes the registered margin against the summed numerical controls.
These are numerical comparisons rather than certified error bounds.
The regular/decaying conditions belong to a local isolated model.
The result does not solve the global torus mean equation, establish
an observed galaxy or lensing signal, or identify a0 or V. It gives
a test-particle acceleration template for a declared matter geometry.
A real-data fit would need a consistent matter, external-field and
observation model. An independently normalized nonlinear input
remains the next matter-matching requirement.

[Contract](CONTRACT.md) · [Receipt](receipt.json) ·
[Finite-shell comparison](../MAT001_A04_QUADRUPOLE_V1_2026-12-12/REPORT.md).

Receipt replayed byte for byte. MAT-001 BLOCKED, K_Q NOT_DERIVED,
V NOT_COMPUTED, review DEFERRED, Rule9_cleared=false, physics_pass=false,
gate_effect=NONE.
