# H6: same-action analytic cubic pair sources with force legs

6 December 2026. Extend the [coupled-only pair-source calculation](UVIR-003_STAGE_B_MODE_PROJECTED_CUBIC_PAIR_SOURCE.md) to include external \(\Pi\) legs. Reuse the original factorized physical-basis cubic kernel, linear lapse and shift resolvers, four admitted local snapshots at \(q/H=47.5,50,75,100\), and equal-magnitude three-leg geometry. Use the \(+,+\) and \(+,-\) frequency signs with the off-shell leg's frequency equal to minus their sum. The calculation uses the analytic zero-gradient background kernel. The held nonanalytic \(Y^{3/2}\) term cannot be used as a trilinear Taylor vertex there.

The [analytic Track-A cubic action](UVIR-003_STAGE_B_TRACK_A_FORCE_ADM_CUBIC.md) contains two force fields in each mixed term. The linear scalar constraints have no force leg on this background, so their reconstruction preserves the force degree. The expected internal pair-source support is therefore:

| External pair | Supported internal sector |
|---|---|
| Two coupled modes | Coupled block, as in the original calculation |
| One coupled mode and one \(\Pi\) | \(\Pi\) only |
| Two \(\Pi\) legs | Coupled block only |

For each force external leg, \(\omega_\Pi=q^2\sqrt{\gamma/(K_Q M_*^2)}\) and the pole derivative gives amplitude \((2K_Q\omega_\Pi)^{-1/2}\). Evaluate the coupled modes with their original pole residues and express the internal force covector against \(\Pi_c=\sqrt{K_Q}\Pi\). At each snapshot both new pair types have nonzero covectors with the expected support. Across both frequency signs, the two-force source norms range from about \(539\) to \(1{,}876\), and the mixed source norms from about \(1{,}314\) to \(176{,}467\), in the declared local diagnostic basis. These are norms of source covectors before channel propagation.

Swapping the external legs leaves the covectors equal at the same equilateral geometry. Changing \((K_Q,\gamma)=(1,1)\) to \((4,4)\) at fixed \(M_*^2=1\) leaves the pole and the normalized covectors unchanged. This tests a field-normalization freedom within the analytic kernel. The test supplies neither a value of \(K_Q\) nor the physical matter-source residue or nonlinear force coefficient required by MAT-001.

The result provides explicit same-action mixed vertices on the sampled local background. The next exchange calculation needs complete four-leg kinematics, channel denominators, contact and constraint contributions, and physical domain checks. The full H6 joins, cosmological amplitudes and matching remain open.

All four snapshots passed the scope checks, and the receipt replayed byte for byte. [Receipt](../../../Analysis/UVIR/UVIR-003/outputs/h6_force_pair_source_v1_20261206/receipt.json). Review DEFERRED, physics_pass=false, gate_effect=NONE.
