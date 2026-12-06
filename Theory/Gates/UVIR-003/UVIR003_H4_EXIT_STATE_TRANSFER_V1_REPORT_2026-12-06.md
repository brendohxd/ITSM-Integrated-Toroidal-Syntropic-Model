# H4: full-state transfer at the last infrared quartet sample

6 December 2026. Follow the [post-quartet response diagnostic](UVIR003_H4_POST_QUARTET_RESPONSE_V1_REPORT_2026-12-06.md) with a new propagation of the original six-component, kinetic-normalized linear state. Use the original five trajectories, recorded maximizing source time in each saved case, last flagged sample \(e\), and original matter readout \(C_j\) at each time. The evolution retains the time-dependent generator, including the normalization derivatives. The last flagged sample is a numerical marker.

Let \(Y_e=T_{e,s}J_s\) be the map from the two allowed impulse directions at \(s\) to the full state at \(e\). Since \(C_eC_e^\mathsf{T}=I\), \(\Pi_e=C_e^\mathsf{T}C_e\) is the orthogonal projector onto the current readout directions. For each later sample \(j\), propagate both pieces of the exit state with the original equations:

\[
C_jT_{j,e}Y_e=
C_jT_{j,e}\Pi_eY_e + C_jT_{j,e}(I-\Pi_e)Y_e.
\]

The second piece has zero matter readout at \(e\). Its components can include velocities and directions outside the retained matter positions. This split is in the registered normalization and does not identify a unique instantaneous physical pole inside the quartet.

| Case | Full exit gain \(\|Y_e\|_2\) | Largest sampled post-exit readout gain per unit full exit state | Relative error at peak from retaining the exit readout alone |
|---|---:|---:|---:|
| Baseline | \(2.938\times10^{20}\) | 3.032 | 1.00316 |
| Initial density 0.95 | \(5.231\times10^{18}\) | 3.296 | 1.00364 |
| Initial density 1.05 | \(1.801\times10^{21}\) | 2.272 | 1.00388 |
| Alignment 0.8 | \(3.132\times10^{20}\) | 3.033 | 1.00316 |
| Alignment 1.2 | \(2.756\times10^{20}\) | 3.032 | 1.00316 |

In all five cases the sampled post-exit observation map has norm below 3.30 on a unit normalized full exit state. At the original peak the portion obtained from the exit readout alone has norm below 0.4% of the actual response norm. The large later readout in these samples is consistent with a large inherited state and its later projection into the two matter observables. Restricting a domain by observation time or by the two instantaneous matter positions would miss that state.

The executable reconstructs the frozen-generator flags, compares direct propagation with the split product, recovers all original peaks, and compares 16 and 32 midpoint substeps. The receipt replayed byte for byte. The sampled maximum is an operator norm over the recorded times in each dimensionless case. Continuous-time and neighborhood control, a physically normalized incoming amplitude bound, and a physical stable domain remain open. No cutoff or matching claim follows.

[Receipt](../../../Analysis/UVIR/UVIR-003/outputs/h4_exit_state_v1_20261206/receipt.json). Review DEFERRED, physics_pass=false, gate_effect=NONE.
