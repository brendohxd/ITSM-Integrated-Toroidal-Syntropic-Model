# A09.2 prepared time rate of the original weighted momentum tail

4 December 2026. Bound the contribution to \(\partial_t F_*\) from
the time derivative of the eliminated ordinary momentum tail.
Use the fixed adapted chart and original prepared compatible tangent,
with the original weighted finite rates, prescribed shift and charges.

## Weak canonical and kinematic inputs

Write \(\mathcal D\) for the augmented physical norm of the
[prepared source advection](RES001_RTAU_PREPARED_SOURCE_ADVECTION_WORK_V2_REPORT_2026-12-04.md).
The [prepared finite work](RES001_RTAU_PREPARED_FINITE_WORK_V1_REPORT_2026-12-04.md)
estimates the raw coordinate velocity differential with the full two
shift columns. Its inputs give \(\|\delta q_{o,t}\|_2<10^{12}\mathcal D\)
after fixed adapted conversion, and the exact weighted momentum mean
rate is bounded by \(10^{12}\mathcal D\). For the complete ordinary
canonical rate use the two original local and flux arrays before
ordinary projection. Weak differentiation costs one:
\(\|D\,\delta{\cal E}_{Dq}\|_{H^{-1}}\le\|\delta{\cal E}_{Dq}\|_2\).
The [local Euler caps](RES001_RTAU_PREPARED_LOCAL_EULER_GAIN_V1_REPORT_2026-12-04.md)
are for the original lapse-substituted mixed action, with the
regulator gradient and reconstructed shift columns. The ordinary
variation of the dust action vanishes on the clock multiplier
branch. The full ordinary rate in the adapted weak slots fits
\(10^{13}\mathcal D\), with the same native conversions as in the
finite work.

For the clock momentum use the
[original second force equation](RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md).
In its ungrouped canonical divergence keep \(S^z\pi-MF_s+dDZ
-2\beta d Zs\), and in the source keep
\(\beta M(E-\Sigma)-\beta L_{\rm reg}\).
The [prepared clock rate](RES001_RTAU_PREPARED_CLOCK_SOURCE_RATE_V1_REPORT_2026-12-04.md)
gives \(\|\delta p\|_{H^1}\le10^4\mathcal D\) and
\(\|\delta S\|_{H^1}<10^7\mathcal D\).
In the weak canonical row the force differential needs only
pointwise first and second partials. The certified force box with
radius \(10^{-13}\) and envelope 100 gives the allowance
\(100(8/10^{-13})^2<10^{31}\) for these partials, including
the ones with a slope index. The actual prepared coefficients
\(M,M^{-1},d,\pi,s,Z,DZ\) and \(E-\Sigma\) and the metric and
clock variations of the local measure/stiffness factors fit
the \(10^4\) pointwise background and \(L^2\) variation allowances
from the prepared jets and affine estimate. The products in
\(\delta E,\delta F_s,\delta L_{\rm reg}\) use at most one force
partial in each factor chain, using the canonical
\(\delta E=p(\xi/v-F_p\,\delta\log v)-F_q\delta q-F_sD\chi\).
The flux and local arrays therefore give an adapted \(H^{-1}\)
clock canonical rate below \(10^{45}\mathcal D\), including the
original reconstructed \(\delta\Sigma\). Also
\(\|\chi_t\|_{H^1}<10^{10}\mathcal D\).

## Differentiate the exact normalized primitive

In the [physical tangent reconstruction](RES001_RTAU_PHYSICAL_TANGENT_RATE_LIFT_V1_REPORT_2026-12-01.md)
write \(U_m=W^{-1}h^{-1}\), \(A_m=-U_m F_m\),
\(H_\Omega=\langle\Omega U_m\rangle^{-1}\),
and \(J_\Omega g=U_m[g-H_\Omega\langle\Omega U_m g\rangle]\).
Let \(f=\delta\pi_F\), \(\eta=\langle\Omega\delta\pi_E\rangle\)
and \(y=K_m+P(e_x\varrho)\). Differentiating the original formula
\(r_m=J_\Omega y+U_m H_\Omega(\eta-\langle\Omega A_m f\rangle)\)
gives
\[
(r_m)_t=(J_\Omega)_t y+J_\Omega y_t
 +(U_m H_\Omega)_t(\eta-\langle\Omega A_m f\rangle)
 +U_m H_\Omega[\eta_t-\langle\Omega((A_m)_t f+A_m f_t)\rangle].
\]
Use \((H_\Omega)_t=-H_\Omega\langle\Omega(U_m)_t\rangle H_\Omega\).
The fixed weight \(\Omega\) remains inside all pairings. Since
the three eliminated configurations are spatial constants in this gauge,
\(Dq_E=Dq_{E,t}=0\) in the background and the eliminated
momentum rate does not reenter \(\varrho_t\). This uses the preserved
original gauge and does not drop the feedback of a general native
coordinate with nonzero eliminated gradients.

The prepared geometry and
[higher background rates](RES001_RTAU_PREPARED_EXTRA_RATE_V1_REPORT_2026-12-04.md)
give \(H^1\) bounds \(10^4\) on the configuration, momentum and
their first jets and time inputs used in the momentum source.
Using the exact formula for \(\varrho\), its time derivative costs
at most \(128\cdot10^4\) times the sum of the physical field and
weak canonical rates. The weak terms are tested using \(H^1\)
multipliers or the \(L^1\) to \(H^{-1}\) inclusion. Thus
\(\|\varrho_t\|_{H^{-1}}<10^{52}\mathcal D\).
The variation \(K_m=-(\delta B)^\mathsf T\pi_o\) uses a Lie
matrix linear in the fields, and \((K_m)_t\) fits
\(128\cdot10^4(\|\delta q_t\|_2+\|\delta q\|_{H^1})\).
The primitive \(P:H^{-1}\to L^2\) costs at most two.

For the weighted operator derivative insert the metric inverse
identity and the linear variation of \(F_m\). Using \(\|U_m\|_\infty\le2\),
\(\|H_\Omega\|\le3\) and the prepared \(H^1\) metric rates gives
the sufficient \(L^2\) operator bounds \(10^{12}\) on
\((J_\Omega)_t\) and \((U_mH_\Omega)_t\) and the \(H^1\) bound
\(10^{12}\) on \((A_m)_t\).
In the last term use \(\|\Omega A_m\|_{H^1}<10^4\) from
the linear Lie matrix, positive inverse metric and fixed weights
to pair \(f_t\) in \(H^{-1}\).
With the original weak Euler mean rate this gives
\(\|(r_m)_t\|_2<10^{54}\mathcal D\), or
\(\|(r_p)_t\|_2<10^{57}\mathcal D\) allowing the fixed native
canonical factors and the remaining zero entries in the free slots.

## Put this term into the original Green pairing

Only the \(r_{p,t}\) input to the material-rate tail is treated
here. In \(J_{1,t}\) it enters through \(VsN_h A^{-1}r_{p,t}\)
on the metric rows. The measured local inverse and original
prepared \(Vs,N_h\) factors fit \(10^6\) in \(L^2\)
multiplier gain. Apply the divergence, \(v^{-1}\) multiplication
and the fixed adapted conversion. This bounds its source
contribution in \(H^{-1}\) by \(10^{67}\mathcal D\).
Using \(\mathcal D<10^{163}Z_T\), the original weighted Green
transfer and the same mixed-energy pairing gives the isolated
momentum-tail time work below \(10^{344}\mathcal E\).

The curvature tail rate, the other coefficient/material rate terms
and the partial time rate of the local source remain open.
Moving-domain extension, strong forced error, first transition
and the \(t=0.05\) benchmark remain open. Review is deferred,
\(\texttt{physics\_pass=false}\), \(\texttt{gate\_effect=NONE}\).
