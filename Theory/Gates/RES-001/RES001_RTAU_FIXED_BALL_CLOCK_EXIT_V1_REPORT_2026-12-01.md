# A09.2 residence limit of the fixed compatible chart

1 December 2026. The original weighted clock mean leaves the current
fixed quantitative chart too quickly for that chart to enclose the
prepared R-tau evolution through \(t=0.05\). The result concerns
the certified neighborhood in the registered autonomous gauge.
The action and any larger admissible domain require separate assessment.

## The weighted scalar coordinate

The [full Schur ordinary estimate](RES001_RTAU_FULL_SCHUR_ORDINARY_ENERGY_V1_REPORT_2026-11-30.md)
and [planar compactness argument](RES001_RTAU_PLANAR_LOCAL_EXISTENCE_V1_REPORT_2026-11-30.md)
already give cutoff-independent qualitative recovery and a positive
existence interval in their separated bands. Their duration was not
evaluated. The [quantitative compatible chart](RES001_RTAU_FINITE_COMPATIBLE_RADIUS_V1_REPORT_2026-11-30.md)
supplies the strong kernel radius \(r_x=10^{-441}\) and projected
source displacement \(\|\Gamma(x)\|\le 2r_x\). In the
[original chart dictionary](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md)
write \(\psi=\psi_*+m_\psi+\chi_0\), with \(\chi_0\) mean-free
in the transported weight. Thus \(m_\psi=\langle\rho_J(\psi-\psi_*)\rangle_x\),
where \(\rho_J\) is the positive fixed inverse-Jacobian weight
normalized to mean one. The chart source norm counts \(m_\psi\)
as a finite coordinate, so \(|m_\psi|\le 2r_x\).
Subtracting an adapted-coordinate constant is permitted only as
the explicit conversion of the original normalization.

The actual clock kinematics on the compatible branch give
\[
 (m_\psi)_t=\langle \rho_J(Np+S^xD_x\psi)\rangle_x .
\]
This is a scalar clock mean and differs from the conserved physical
clock charge. Its rate includes the registered harmonic and material
shift, with no variation of the fixed weight.

## Outward lower rate and upper residence

The [prepared profile](RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_REPORT_2026-11-30.md)
gives \(p_*\ge (1/5-1/47000-10^{-6})/1.01\). The
[uniform actual fast state](RES001_RTAU_UNIFORM_FAST_BACKGROUND_RATE_V1_REPORT_2026-12-01.md)
gives the reconstructed strong field displacement below \(10^{-340}\)
and the proper-rate \(H^3\) change below \(10^{-129}\), as also used
by the [reciprocal graph estimate](RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_REPORT_2026-12-01.md).
Use \(\|\cdot\|_\infty\le2\|\cdot\|_{H^1}\). The prepared raw
clock slope is bounded by \(1/29000+2/31000\). Include the fixed
adapted derivative multiplier \(J^{-1}<1.001\) and the reconstructed
change to get \(\|D_x\psi\|_\infty<10^{-4}\).
The deliberately wide shift bound \(\|S^x\|_{H^3}<521\) gives its
supremum below 1042. With \(N>0.99\), the rational outward
comparison gives
\[
 Np+S^xD_x\psi >
 0.99(p_{\rm anchor,lo}-2\cdot10^{-129})-1042\cdot10^{-4}
 >1/12 .
\]
The executable uses the sharper slope bound before rounding it to
\(10^{-4}\). Since the weight is positive with integral one,
\((m_\psi)_t>1/12\) throughout the fixed chart.

On any compatible solution from the exact prepared point that
remains in the ball on \([0,T]\), the kinematic mean equation is
integrable in the constructed Sobolev scope, and \(m_\psi(0)=0\).
Consequently \(T/12\le m_\psi(T)\le2\cdot10^{-441}\), giving
\[
 T\le2.4\cdot10^{-440}
\]
in the registered time units. This is an upper bound on residence in
this certificate. The actual existence interval remains unevaluated.
Sharper energy constants alone cannot extend this particular fixed
ball to \(0.05\). A useful duration test needs a wider verified chart
or a covered moving background with its chart transitions, constraints,
and tangent errors evaluated.

The [rational test](../../../Analysis/MasterTests/outputs/rtau_fixed_ball_clock_exit_v1_20261201/receipt.json)
and [independent weighted kinematic audit](../../../Analysis/MasterTests/outputs/rtau_fixed_ball_clock_exit_audit_v1_20261201/receipt.json)
test the original rate and the fixed-ball comparison. Both passed 4/4
and replayed byte for byte. The physical
evolution interval, the dynamical coupling error, and EFT admission
remain open. R-tau remains unadopted. Review deferred,
physics_pass=false, gate_effect=NONE.
