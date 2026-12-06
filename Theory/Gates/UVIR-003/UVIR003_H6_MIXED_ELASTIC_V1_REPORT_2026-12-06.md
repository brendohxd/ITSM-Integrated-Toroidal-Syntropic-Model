# H6: nonzero local mixed elastic four-leg kernel

6 December 2026. The [frozen configuration](UVIR003_H6_MIXED_ELASTIC_V1_CONTRACT_2026-12-06.md) admits a nonzero analytic kernel on the original dimensionless FRW snapshot. Use the same action and constraint resolvers as the [coupled-only four-leg control](UVIR-003_STAGE_B_LOCAL_FOUR_LEG_KERNEL.md), inserting the force pole and the middle positive-frequency coupled mode as external legs. Inputs are pinned in the [manifest](UVIR003_H6_MIXED_ELASTIC_V1_INPUTS_2026-12-06.json).

The all-incoming momenta close in the tetrahedral geometry with external \(q/H=50\). The residue-normalized positive frequencies are \(\omega_\Pi/H=1549.60374\) and \(\omega_a/H=56.34392\). Their negative-frequency conjugates close the external frequency sum. The normalized coupled on-shell residual is \(2.31\times10^{-17}\) or less. All three internal momenta have \(q_K/H=57.73503\). The fixed-comoving internal trajectory passes the registered real-pole and adiabatic checks, with maximum coupled adiabaticity 0.06444, force adiabaticity 0.002494, and minimum coupled pole magnitude \(56.49H\). The finite-momentum zero-frequency channel has a valid static inverse.

| Channel | Signed internal frequency divided by \(H\) | Normalized separation from nearest pole | Real exchange | Real constraint Schur term |
|---|---:|---:|---:|---:|
| \(s\) | \(-1605.94767\) | 0.28655 | \(+1932.20493\) | 0 |
| \(t\) | \(0\) | 57.62502 | \(-3625.23012\) | \(+3246.40762\) |
| \(u\) | \(-1493.25982\) | 0.38364 | \(+1527.44401\) | 0 |

The exchange sum is \(-165.58119\). The direct analytic quartic contact is \(+457.89031\), and all three constraint pairings give a combined \(+3246.40762\). Thus the reduced contact is \(+3704.29793\) and the total is **\(+3538.71674\)** in the declared local normalization. The imaginary residual is below \(8\times10^{-13}\) in absolute value. The magnitude is 0.328 of the sum of the absolute contributions, so the local result is separated from numerical cancellation.

The original coupled-only control reproduced each aggregate term exactly. The registered force-field rescaling reproduces the mixed aggregates exactly. Swapping external species together with their momenta changes those aggregates by at most \(1.38\times10^{-15}\) relatively. The three inverse-closure residuals are below \(1.26\times10^{-16}\). The [receipt](../../../Analysis/UVIR/UVIR-003/outputs/h6_mixed_elastic_v1_20261206/receipt.json) records the domain and signed assembly and replayed byte for byte.

This evaluates a single frozen-time, analytic same-action configuration. The nonanalytic zero-gradient vertex, cosmological amplitude, physical cutoff, and MAT-001 matching are open. No implication follows for the A09.2 continuation estimate. Review DEFERRED, physics_pass=false, gate_effect=NONE.
