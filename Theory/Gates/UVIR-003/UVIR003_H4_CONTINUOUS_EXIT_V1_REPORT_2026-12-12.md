# H4 baseline infrared transfer between recorded samples

12 December 2026. Work on the [registered interval](UVIR003_H4_CONTINUOUS_EXIT_V1_CONTRACT_2026-12-06.md) from \(6.19\) to \(8\), using the complete normalized six-component state at the last flagged sample. Construct a continuous comparison problem by affine interpolation of the original sampled generator \(A_j\) and readout \(C_j\). The archived generator includes finite-difference estimates of the kinetic, mixed and normalization derivatives. The certificate concerns the exact interpolant of those numerical inputs.

On a subinterval of duration \(h\), let \(s\in[0,1]\) and write \(dF/ds=(B+sD)F\) with \(B=h A_0\) and \(D=h(A_1-A_0)\). The Taylor coefficients satisfy \(F_0=I\), \(F_1=B\) and

\[
(n+1)F_{n+1}=BF_n+DF_{n-1}.
\]

On a complex disk of radius \(r\), integration along radii bounds the maximum matrix row-sum norm by \(\exp(r\|B\|_\infty+r^2\|D\|_\infty/2)\). Cauchy's coefficient bound and a geometric series give the uniform tail after degree \(N\). The computation encloses the local flow and propagates it with outward interval arithmetic. It treats the midpoint prefix matrices as exact reference bases and encloses their inverses. This changes the representation of the transfer and retains errors in the original normalized coordinates.

There are two independent interior estimates given the enclosed endpoints. The first bounds the coefficients of \(C(s)F(s)T_j\) plus the flow remainder. The second uses the chord between endpoint readouts and bounds its error by \(\sup_s\|(C(s)F(s)T_j)''\|_2/8\). The two estimates include the derivative of the affine readout. A comparison against the earlier 32-substep midpoint peak checks the reconstructed samples.

The [interval receipt](../../../Analysis/UVIR/UVIR-003/outputs/h4_continuous_exit_v1_20261212/receipt.json) gives
\[
 3.0323658300 < \sup_{6.19\le t\le 8}\|C(t)T(t,6.19)\|_2 < 3.0385162305 .
\]
The lower bound comes from a refined sample. The upper bound covers 724 subcells with Taylor degree 86. The independent chord estimate gives a conservative upper bound of \(2.861\times10^6\). The largest propagated interval width for an entry is below \(1.80\times10^{-43}\), conditional on the recorded binary generator and readout samples and the specified interpolants. The maximum enclosed discrepancy from the reconstructed midpoint readout on refined nodes is below \(1.272\times10^{-5}\). This gives an output bound of \(3.039\|u_e\|_2\) for any six-component entering state \(u_e\) in the diagnostic norm.

The first run rejected an interval lower endpoint in the Gram square root. Computing diagonal entries as sums of squares removed that loss. The subsequent full-cell bounds for transfer-entry enclosure width were \(2.184\times10^{24}\) in the fixed frame and \(1.448\times10^{35}\) with a changing reference basis. The normalized generator had sampled row-sum norm up to about 1971, so the calculation subdivides each original cell without changing the interpolant. The failed source versions and console receipts remain in ignored local output.

The physical equation needs bounds on the continuous background state and derivatives, the induced generator error, and the time-dependent normalization and readout errors. It also requires an independently justified physical bound on the six-component entering state in the same normalization. The earlier dimensionless impulse calculation supplies a response per specified diagnostic source. The [FRW background owner](UVIR-003_STAGE_B_FRW_BACKGROUND.md) supplies sampled values, integrator tolerances and monitored residuals. These inputs leave the needed continuous model discrepancy and physical incoming amplitude unbounded.

Review DEFERRED, physics_pass=false, gate_effect=NONE.
