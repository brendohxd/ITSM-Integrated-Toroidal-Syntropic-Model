# H4 mixed-derivative discrepancy on the common archived state

At both endpoints of [6.19, 6.20], reconstruct the archived normalized
generator from the surrounding saved rows and compare against the FRW
directional derivative at exactly the same archived state and comoving
momentum. The non-derivative matrices agree by construction. The two
directional stencils use steps 1e-4 and 5e-5. The principal square-root
derivative uses the Sylvester equation, including the derivative of H in
the velocity normalization.

For normalization N and the kinetic and mixed matrices K and P, the
differences in the normalized generator are exactly linear in the derivative
differences. They are the conjugates by N of the lower-right block
-K^{-1} Delta Kdot and the lower-left block -K^{-1} Delta Pdot, plus
Delta Ndot times N^{-1}. The executable verifies this sum and the
Sylvester equation. The largest discrepancy at each endpoint is in
the Xi position-to-velocity entry.

| Time | Archived entry | Local entry | Mixed derivative contribution (norm) | Kinetic contribution (norm) | Normalization contribution (norm) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 6.19 | -1968.3510 | -0.45552 | 1967.8996 | 1.67e-5 | 1.14e-5 |
| 6.20 | -1710.1179 | -0.45276 | 1709.6700 | 3.51e-5 | 1.75e-5 |

At 6.19 the Xi diagonal of Pdot changes from -29128.55539 to -29135.04972,
about 0.0223 percent. That small relative change is large compared with the
residual after cancellation in Pdot + 3HP - C. The mixed derivative accounts
for the generator discrepancy, with no change in the background state or
action. Changing the directional step changes the mixed-matrix derivative
by at most 2.90e-8 in operator norm across the two samples. This supports
the first-cell canonical comparison. It does not prove a continuous
derivative or readout enclosure.

Continue with the original quadratic Hamiltonian and the same finite-q
constraint and readout definitions. Test whether the large Xi discrepancy
feeds into later matter readouts before applying any interval-wide result
to the physical branch. The existing 3.039 certificate remains scoped to
its archived affine generator and readout. Physical input amplitude,
UVIR-003 clearance and MAT-001 matching remain open.

[Receipt](receipt.json) · [Input hashes](inputs.json) ·
[First-cell comparison](../H4_FIRST_CELL_2026-12-12/REPORT.md) ·
[FRW equation owner](../UVIR-003_STAGE_B_FRW_BACKGROUND.md).

Review DEFERRED, Rule9_cleared=false, physics_pass=false, gate_effect=NONE.
