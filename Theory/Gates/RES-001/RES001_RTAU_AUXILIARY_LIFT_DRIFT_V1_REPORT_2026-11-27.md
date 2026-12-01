# A09.2 · Auxiliary reconstruction drift on the actual prepared tests

27 November 2026. The background-coefficient part of the differentiated
auxiliary lift is nonzero on the named ordinary configuration test,
even though that test has zero auxiliary coordinate. The actual quartic
configuration test also has a nonzero coefficient part. These are
first-jet components in the original fixed coordinate and charge chart.
The complete moving lift and projected generator remain OPEN.

## Differentiate the original map

Write \(v=\sqrt{\det h}\), \(A=v h^{zz}\), \(B=v/c\), \(D=\partial_z\)
and \(s=D\psi\). For the general planar metric with transverse Schur
block \(G\), mixed component \(m\) and longitudinal component \(c\),
a pure transverse trace variation \(\delta G=G f\) with \(m,c\) fixed
gives \(\delta v=v f\) and \(\delta A=Bf\).
For a clock variation \(\chi\), put \(d=D\chi\).
Thus the auxiliary secondary gives
\[
 \zeta=-\frac{D(Bs f)-fD(As)+D(A d)}{v}.
\]
The coefficient \(\delta A\) follows by differentiating
\(h^{zz}=1/c+m^\mathsf{T}G^{-1}m/c^2\) and the volume.
The [compensated auxiliary](RES001_RTAU_WEAK_JOINT_RANGE_V2_REPORT_2026-11-25.md)
and [original current](RES001_RTAU_CONSTRAINED_FAST_TEST_LIFT_V2_REPORT_2026-11-27.md)
conventions are inherited, including the off-range current term for
any extended diagnostic.

At the registered initial metric \(h=a^2I\) and its actual first
jet \(h_t=2\Lambda h\), \(A=B=a\) and \(A_t=B_t=a\Lambda\) at the
event. This uses no future conformality. With \(\lambda=\log a\),
\[
 \begin{aligned}
 \zeta &= -a^{-2}(s f_z+d_z+\lambda_z d),\\
 \left.\partial_t\zeta\right|_{f,d}
    &=-2\Lambda\zeta-a^{-2}(s_t f_z+\Lambda_z d).
 \end{aligned}
\]
Here \(\psi_t=1/5+\cos(3z)/47000\) and
\(\Lambda=H+\cos(2z)/31000\). The actual derivative additionally
contains \(-a^{-2}(s\,\partial_z f_t+\partial_z d_t+\lambda_z d_t)\).
The coefficient calculation uses the registered field jet and the
[corrected geometry sign](RES001_RTAU_OBSERVABLE_DRIFT_SIGN_REPAIR_V1_REPORT_2026-11-14.md).

## Actual nonzero drift and clock readjustment

For the ordinary configuration test \(A\), \(\zeta_A=0\), so its
coefficient-only term is \(-a^{-2}(s_t(f_A)_z+\Lambda_z d_A)\).
Use the correlated \(\sin(3z),\sin(4z)\) trial polynomials and the
\(H^1\) trace error less than \(0.00126\) from the
[actual density solve](RES001_RTAU_DENSITY_RESIDUAL_MATRIX_V1_REPORT_2026-11-27.md).
The two real trial coefficients have squared sum 2. Exact two-by-two
Gram bounds for the trial product \(\sin(3z)(f_A^{\rm trial})_z\)
hold uniformly over those coefficients. Its normalized \(L^2\) norm
lies in \((0.148,0.168)\). For its zero-mean periodic primitive
the interval is \((0.0247,0.120)\).
Propagate the trace error, \(a=e^{\cos(z)/13000}\) factor,
and the inherited \(\|d_A\|_{L^2}\) bound. This gives
\[
 9.3\times10^{-6}<\left\|\left.\partial_t\zeta_A\right|_{f,d}\right\|_{L^2}
       <1.1\times10^{-5}.
\]
Freezing both the reconstructed fields and the coefficient part
reproduces a false zero in that differentiated original row.

The exact ordinary constraint at the event is \(D(a d_A)=-a s(f_A)_z\).
At fixed trace and zero auxiliary coordinate, its first derivative is
\[
 D(a\,\partial_t d_A|_f)=-a(s_t (f_A)_z+\Lambda_z d_A).
\]
The source on the right is odd and has zero coordinate mean.
Solve with the periodic primitive and retain \(\langle\partial_t
d_A|_f\rangle=0\) using the weighted \(T_a\) normalizer. Comparing
that normalized operator with the exact Fourier primitive and
propagating the geometric and trial errors bounds
\(\|\partial_t d_A|_f\|_{L^2}\) in \((1.49,7.76)\times10^{-6}\).
The actual \(f_t\) adds a separate contribution to the clock rate.

For the raw quartic configuration test \(F\),
use \(0.865<\Lambda<0.868\) on the certified root ball,
\(2.9984<\|\zeta_F\|_{L^2}<4.0016\),
\(\|f_F\|_{H^1}<8.4\) and \(\|d_F\|_{L^2}=1\).
The resulting coefficient part has normalized \(L^2\) norm in
\((5.18,6.95)\). The raw zero-configuration momentum partners \(B,G\)
have zero coefficient part in this map. Their full rates still require
the constrained generator. For the orthogonalized pair the time
derivatives of the symplectic projections must also be retained.
The reported coefficients use the fixed initial chart and are not
the entries of the projected coupling matrix.

## Longitudinal rate correction using the existing density pivot

Let \(x\) denote projected odd-scalar chart inputs, \(u\) the corrected
density \(\sin(3z)\) input with other free inputs zero, and \(\ell\)
the original longitudinal residual functional after the projected
lift. The inherited
[certified pivot](RES001_RTAU_DENSITY_RESIDUAL_MATRIX_V1_REPORT_2026-11-27.md)
gives \(\ell_0(u)>2.537\times10^{-6}\), with
\(1/\ell_0(u)<394100\) in the declared coordinate units.
If the reflected range and differentiability assumptions persist
in the first-jet calculation, the compatible section for each
already compatible \(x_0\) can be taken as
\(x(t)=x_0-u\,\ell_t(x_0)/\ell_t(u)\). This fixes the initial vector
and differentiates to
\[
 \dot x(0)=-u\,\dot\ell_0(x_0)/\ell_0(u).
\]
It cancels the original longitudinal mean rate without choosing a
numerically nonzero pure-quartic pivot. This choice allows an ordinary
input correction away from the base point. Its derivative belongs in
the moving-frame comparison. The result assumes the other original
rows retain their applicable constraints or reflection zeros. The
actual \(\dot\ell_0(x_0)\) and the complete joint reconstruction rate
are still required.

## Evidence and next calculation

- [Frozen specification](RES001_RTAU_AUXILIARY_LIFT_DRIFT_V1_SPEC_2026-11-27.md).
- [Executable](../../../Analysis/MasterTests/rtau_auxiliary_lift_drift_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_auxiliary_lift_drift_v1_20261127/receipt.json).
  15/15 checks, 602 pins, exact replay.
- [Separate geometry and Laurent-mode audit](../../../Analysis/MasterTests/audit_rtau_auxiliary_lift_drift_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_auxiliary_lift_drift_audit_v1_20261127/receipt.json).
  9/9 checks, 604 pins, exact replay.

Next derive the actual source and coefficient rates of the corrected
trace/current equation and its weighted longitudinal row, including
the canonical rate and time derivative of the finite-rank terms. Then
assemble the moving lifts and use the auxiliary bound as an
omission-sensitive control under the
[projected comparison contract](RES001_RTAU_ORDINARY_QUARTIC_PROJECTED_COMPARISON_V2_CONTRACT_2026-11-27.md).
R-tau UNADOPTED. Rule-9 DEFERRED. physics_pass=false. gate_effect=NONE.
