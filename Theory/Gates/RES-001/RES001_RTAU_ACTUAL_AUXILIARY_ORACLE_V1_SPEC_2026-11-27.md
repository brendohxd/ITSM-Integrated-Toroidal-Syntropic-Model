# A09.2 actual initial auxiliary oracle V1

27 November 2026. Unchanged R-tau comparator, original prepared spatial
coordinate, normalized periodic means. Only the initial linear source chart
is used. This calculation tests one source; its disposition does not apply
to other initial data or to R-tau as an action.

## Frozen input

In the original coordinate z, prescribe zeta = 1/4 + cos(3z), w_o = 0,
xi = 0, zero free ordinary/metric configuration and free momentum variations,
zero independent clock mean, zero retained weighted momentum means and
zero target original I/U1 charge variations. The independent auxiliary
primary momentum variation is zero. In the inherited projected extension
this gives r_aux = -zeta and r_w = -b Z zeta with b = 5/11. At exact
compatibility w_o equals w. Do not change the input to make its six rows
vanish. The auxiliary datum is nonconstant and is not the global U1 tangent.
Physical-mode status requires the full lift and quotient.

## Calculations and acceptance

1. Evaluate actual initial a, v, Delta_h psi, b_aux, N and Z in the original
   z chart. Derive these from the prepared conformal metric and clock
   profiles. These coefficients depend only on fixed initial configuration,
   so the uncertainty in the rate/shift root does not enter them. Retain
   the entire root uncertainty through the inherited trace gain and clock
   feedback bound. Compare against the frozen canonical geometry evaluator
   at independent non-grid points and verify the conformal identities exactly.
2. Implement interval integration over 256 and 512 equal original-coordinate
   cells. Enclose every cell, include its entire range in the integrals and
   propagate the projected primitive and weighted integration constant.
   Evaluate the clock gradient at zero trace. This is the inhomogeneous term
   of the projected solve. Test the constant and mean against a flat exact
   Fourier control. Intersections and integral monotonic tightening are not
   substitutes for a coverage/error argument.
3. Use the inherited whole-root contraction and assembled inverse bound
   to enclose the trace correction to the auxiliary mean. Decide compatibility
   for this datum if that residual enclosure excludes zero; otherwise report
   inconclusive. As an omission check, export the constant auxiliary residual,
   and enclose the contribution of its off-range correction to mean(delta I)
   using a periodic integration-by-parts formula. A zero projected auxiliary
   equation cannot be counted as a satisfied original equation.
4. Record scope, binary interval endpoints, checks, input pins and exact
   byte replay. A negative result on the auxiliary row is sufficient to reject
   this datum. It does not provide the remaining five residuals or a validated
   full coefficient/field reconstruction, symplectic normalization, cross
   pairing, coupled energy or evolution.

Operators and units use the prepared dimensionless coordinate and registered
scalings. Here [zeta]=[Delta_h psi]=[psi]+2 in the underlying mass convention
and b has mass dimension -2[psi]. No new dimensional parameter is set.
Review DEFERRED. R-tau UNADOPTED. physics_pass=false. gate_effect=NONE.
