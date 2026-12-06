# A09.2 prepared curvature-tail time work from the canonical lapse flux

4 December 2026. Bound the curvature gradient tail's time-rate
contribution to the original subtracted material source. Use the
registered prepared compatible tangent and the fixed chart with
its original mean, charge, lapse and shift reconstruction.

## Use the original conserved density rate

Let \(\mathcal D\) be the augmented prepared physical norm of the
[prepared source advection](RES001_RTAU_PREPARED_SOURCE_ADVECTION_WORK_V2_REPORT_2026-12-04.md).
Use the weak ordinary and clock canonical rates and the kinematic
rates of the [prepared momentum tail calculation](RES001_RTAU_PREPARED_MOMENTUM_TAIL_RATE_V1_REPORT_2026-12-04.md).
In particular \(\|\delta q_t\|_2<10^{12}\mathcal D\),
\(\|\delta\pi_{o,t}\|_{H^{-1}}<10^{13}\mathcal D\),
\(\|\xi_t\|_{H^{-1}}<10^{45}\mathcal D\), and
\(\|\chi_t\|_{H^1}<10^{10}\mathcal D\), in the fixed adapted
coordinate. Allow 128 in the fixed conversions to the native slots.

Use \(I=M\rho,\ M=Nv\). The exact
[dust clock current](RES001_R4C1_RTAU_CLOCK_FLUX_V1_REPORT_2026-11-01.md)
and the original auxiliary constraint give
\[
\begin{aligned}
 \delta I_t&=D(S^x\delta I+I\delta S^x+\delta(MF^x)),\\
 \delta\rho_t&=M^{-1}(\delta I_t-M_t\delta\rho-\rho_t\delta M-\rho\delta M_t),\\
 \delta\Sigma_{o,t}&=\delta\rho_t+\delta E_t+
               b_{\rm reg}(Z_t\zeta+Z\zeta_t),\\
 v\zeta_t&=-D(V_tD\chi+VD\chi_t+\delta V_tD\psi+\delta V D\psi_t)
            -\delta v_t Z-\delta v Z_t-v_t\zeta .
\end{aligned}
\]
The density equality uses the original lapse relation
\(\Sigma_o=\rho+E+b_{\rm reg}Z^2/2\). The clock flux keeps
\(D\delta p,D\zeta\), and the variation of the full extrinsic
curvature tensor in \(Z(Kh^{xx}-2K^{xx})D\psi\).
Each varied extrinsic-curvature entry is \(L^2\): it uses the
measured material variation and the lapse/metric terms.
The prepared jets bound the nonforce background values and
first spatial derivatives in these products by \(10^4\).
Use \(\|\delta S\|_{H^1}<10^7\mathcal D\),
\(\|\delta p\|_{H^1}<10^4\mathcal D\), and the measured
material and determinant differentials. A cap \(10^{32}\mathcal D\)
on the dust flux and local products and \(10^{32}\mathcal D\) on
the differentiated auxiliary products allows their complete
finite sums, native conversion and dual multiplications. The
background \(\rho_t\) in the quotient is bounded by the same
current with the prepared spatial jets. No continuity equation
with the regulator flux omitted is used.

For \(\delta E_t\), differentiate
\(\delta E=p(\xi/v-F_p\delta v/v)-F_q\delta q-F_sD\chi\).
The force box gives \(10^{31}\) on the pointwise first/second
partials. Multiplying by \(10^8\) for the prepared background
force inputs' rates gives \(10^{41}\) for all the local force
coefficient time factors, allowing conversion and slot sums.
For the terms acting on the weak rates use \(H^1\)
multiplier caps \(10^8\) for \(p,v^{-1},F_p\) and the
metric volume factors from the prepared geometry and graph.
The \(F_q,F_s\) terms multiply \(L^2\) rates. Hence the full
native density rate is bounded by \(10^{58}\mathcal D\)
in \(H^{-1}\), with both charge and auxiliary residuals still
imposed on the physical tangent.

## Differentiate the normalized flux and keep its mean

Use the exact [canonical lapse identity](RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md).
In native \(z\), put
\[
 C=\pi^{\mathsf T}B-K_0,\quad
 Q=L_0-\tfrac12(\pi-P_0)^{\mathsf T}H^{-1}(\pi-P_0),
 \qquad v\Sigma_o=Q-DC .
\]
Thus
\[
 D\delta C=\delta Q-v\,\delta\Sigma_o-\Sigma_o\delta v,\qquad
 \delta Q=\delta L_0-u^{\mathsf T}\delta\pi+
             u^{\mathsf T}\delta P_0+\tfrac12 u^{\mathsf T}(\delta H)u .
\]
The canonical mean is
\(\langle \delta C\rangle=\langle C_q\delta q+C_dD\delta q+C_\pi\delta\pi_o\rangle\).
Differentiate both the current and this original mean. In particular
the last two mean pairings use \(D\delta q_t,\delta\pi_{o,t}\)
as \(H^{-1}\) inputs against the original \(H^1\) coefficient tests.
Recover \(\delta C_t=P(D\delta C_t)+\langle\delta C_t\rangle\)
with the same fixed primitive as before. The removed zero mode
is zero by the original compatibility relation.

The measured [prepared lapse flux](RES001_RTAU_PREPARED_PRIMITIVE_GAINS_V1_REPORT_2026-12-04.md)
is \(F=NC\). The normalized and raw principal coefficients in
the gradient and momentum slots differ by the common factor \(N\).
Consequently the same raw gradient tail is
\[
 r_q=(\tau/(C_d\tau))(\delta C-C_q\delta q).
\]
Both the \(\delta N C\) part of \(\delta F\) and the
\((\delta N)C\) part of \(F_q\delta q\) cancel in this formula.
Retain the time derivative of the trace ratio, the time derivative
of \(C_q\), and the dynamic finite flux mean.

For the quantitative time bounds, use the ordinary analytic
ball of radius \(10^{-5}\) and the scalar trace polarization
envelopes. Allow \(10^8\) for the combined \(H^2\) envelope
of \(L_0,P_0,H\) and the explicit curvature/frame flux map \(C\).
For \(C\), this follows directly from the cofactor, frame boost
and linear canonical momentum formula on the same geometry,
with the prepared momentum and gradient sums below \(10^4\);
the actual profile sums before native conversion are below ten.
Use \(2M/r,16M/r^2\) for first and second local coefficient
derivatives and \(10^6\) on the native background first-jet
time inputs. For \(H^{-1}\) acting on a vector use \(10^{15}\)
in \(H^1\): the prepared pointwise inverse is bounded by 64
before fixed conversions, and its first derivative is
\(-H^{-1}(DH)H^{-1}\) with the prepared multiplier bounds.
The formula \(u_t=H^{-1}(\pi_t-(P_0)_t-H_tu)\), with
\(\|u\|_{H^1}\le10^4\), then gives \(10^{41}\) for the native
material velocity rate in \(H^1\).

These bounds put the time-differentiated local coefficient
rows in \(\delta Q\) below \(10^{70}\) in \(H^1\), including
the products with \(u_t\). The background \(\Sigma_{o,t}\)
fits the same cap from \((Q_t-DC_t)/v-\Sigma_o v_t/v\).
The undifferentiated local rows in \(\delta Q\) fit
\(10^{21}\) in \(H^1\) by the same first-derivative bounds.
The derivatives of the explicit \(C\)-rows and trace ratio
fit \(10^{40}\) in \(H^1\), using the prepared positive trace
margin, \(\tau\) and fixed coordinate factors.
No product pairs a coefficient rate with a perturbation rate
in this first time derivative. Thus the differentiated current
and mean together give
\(\|\delta C_t\|_2<10^{76}\mathcal D\). Differentiating the
last trace formula supplies \(\|r_{q,t}\|_2<10^{81}\mathcal D\),
including the fixed transformations needed by the source.

## Isolated work of \(r_{q,t}\)

In \(J_{1,t}\) the \(r_{q,t}\) inputs arise in
\(VsN_h r_{U,h,t}\), \(-e C_h r_{q,h,t}\), and
\(VB_\chi r_{q,t}\), with the material Legendre input
\(-A^{-1}B_m r_{q,t}\), and \(C_h=VsN_h\) here.
The measured prepared velocity, geometry and \(B_\chi\)
multipliers allow \(10^8\) on their sum. Apply the original
\(v^{-1}D\) and fixed scalar conversion, then use
\(\mathcal D<10^{163}Z_T\). The resulting \(H^{-1}\)
source contribution is below \(10^{257}Z_T\).
The inherited weighted Green transfer and common energy test
give isolated curvature-tail work below \(10^{371}\mathcal E\).

The other local and flux coefficient rates still need a paired
estimate. The result is at the prepared slice. Common-domain
extension, strong forced error, first transition and the
\(t=0.05\) benchmark remain open. Review is deferred,
\(\texttt{physics\_pass=false}\), \(\texttt{gate\_effect=NONE}\).
