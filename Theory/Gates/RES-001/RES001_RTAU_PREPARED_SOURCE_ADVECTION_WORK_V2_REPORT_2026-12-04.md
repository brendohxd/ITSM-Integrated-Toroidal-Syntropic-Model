# A09.2 prepared advection of the subtracted material potential source

4 December 2026. Evaluate the \(-bDF_*\) leg of \(TF_*\) on the
original prepared compatible tangent. Keep the canonical charge and
range constraints, the original weighted gauge and the finite data.
The separate \(\partial_t F_*\) leg still needs a prepared estimate.

## Recover \(L^2\) order after the original subtraction

Use the native \(z\) formulas of the
[ordinary geometry owner](RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md),
including the principal injections and their two momentum and gradient
tails \(r_p,r_q\). Write \(k=\delta h\), \(C_h=VsN_h\) in this report
only, so that the metric flux is \(J_h=C_h k\).
Then
\[
\begin{aligned}
J_1={}&VnD(Np)+Vs\,(\delta N_h[k])U_h
        +C_h r_{U,h}+(\upsilon-\theta+d_e)J_h\\
     &-e\big(C_h r_{q,h}+(DC_h)k\big)
        +V\big(B_\chi r_q+(DB_\chi)\delta q\big),\\
R_1={}&-mTZ+(eDm-\delta\theta)Z
       +(Dd_e-D\theta)J_h/v-v^{-1}(DJ_o)o.
\end{aligned}
\]
The first line uses \(\delta\upsilon=N_h\delta U_h+
(\delta N_h[k])U_h\). The \(L_h o, L_o o, U_{o,h}o\) pieces
assemble precisely to \(J_o o\). In particular the remaining
\(-v^{-1}(DJ_o)o\) is a multiplication on the original weak
ordinary input, and the principal \(-v^{-1}J_o Do\) stays in its
original row. This step keeps the nonconformal variation and keeps
the companion \(\delta S^z DZ\) in the first-force equation.

Let \(\mathcal D\) be the sum of \(d,d_p,\|\xi\|_{H^1}\) and
\(\|o_z\|_2\), where \(d,d_p\) are the physical prepared norms of
the [static ordinary assembly](RES001_RTAU_PREPARED_STATIC_ORDINARY_WORK_V1_REPORT_2026-12-04.md)
and [affine potential owner](RES001_RTAU_PREPARED_AFFINE_POTENTIAL_GAIN_V1_REPORT_2026-12-04.md).
The two original primitive tails have \(H^1\) gains below \(10^5\)
relative to this sum. These are the prepared momentum and curvature
tails with their original means, not the full differentiated principal
slots. The clock slope and clock momentum entering lower slots have
\(H^1\) order from \(d_p\) and \(\xi\).
Use the [measured velocity columns](RES001_RTAU_PREPARED_WEIGHTED_SHIFT_GAIN_V1_REPORT_2026-12-04.md)
and remove the actual Lie term as in the prepared inverse proof.
The native momentum, gradient and configuration multipliers in the
material rate are bounded by 32 each on \(H^1\), including the
advection and Lie-gradient coefficients of the prepared shift.
Applying them to the lower tails after the principal extraction
gives \(\|r_U\|_{H^1}<10^8\mathcal D\).

## Compose a spatial estimate and pair the advection

The prepared branch derivative budget used for the
[Green geometry work](RES001_RTAU_PREPARED_GREEN_GEOMETRY_WORK_V1_REPORT_2026-12-04.md)
also bounds the second spatial derivatives of the force coefficients
in \(B_\chi=-N(F_{p,q}+F_p(\log v)_q)/F_{pp}\).
They involve at most fourth force derivatives. Use the same
\(100(8/10^{-13})^4\) directional cap and \(10^4\) sum of \(H^2\)
inputs. The graph denominator stays above 2.99. Quotient and
logarithmic geometry factors enter through the product rule, with
at most one second derivative per product. The inherited first-jet
caps in the affine estimate leave \(10^{76}\) for the \(H^2\)
envelope on \(e,c,B_\chi\). The prepared background or
[canonical rate owner](RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md)
supplies \(H^2\) for the background material rate and volume/stiffness
factors. The geometry is smooth and positive. Use \(10^{82}\)
for the \(H^1\) envelope on the differentiated coefficients
\(d_e,DC_h,DB_\chi,D(Np)\), and also for the \(H^2\) envelope
on \(e,c,\theta,\upsilon,\dot V_m,\kappa,\ell\) here, where
\(\kappa=V/v\) and \(\ell=DV/v\) in the spatial commutator.
For \(\ell\) the additional spatial derivative is supplied by the
prepared metric jets. All products that carry one such high factor
keep the other factors at their lower order. In particular the
prepared \(e,c\) first-jet multipliers fit \(10^3\), the \(v^{-1},V,s\)
first jets fit \(10^2\), and
\(\|J_h\|_{H^1},\|m\|_{H^1},\|n\|_{H^1}\le10^4\mathcal D\).
The nonconformal product \(Vs(\delta N_h[k])U_h\) has an
\(H^1\) bound \(10^{10}\mathcal D\), using the literal inverse
metric variation on both sides of \(U_h\) and the prepared
material \(H^2\) cap.

In \(R_1\) retain the prepared \(L^2\) bound on \(TZ\) and the
local variation \(\delta\theta\) and use the \(10^{16}\) prepared
first-jet cap on \(J_o\). The displayed terms with a single large
factor give \(\|J_1\|_{H^1},\|R_1\|_2<10^{93}\mathcal D\).
Expand the clock commutator as in the
[clock lift](RES001_RTAU_AUXILIARY_CLOCK_LIFT_V1_REPORT_2026-11-29.md)
before evaluating it. The third derivative cancels, and
\(D\chi\in H^1\subset L^\infty\).
The three clock terms fit \(10^{93}\mathcal D\) together.
For \(L(c\chi)\), the large \(D^2c\) factor multiplies
\(\chi\in L^\infty\); for \(L_1\chi\) the differentiated
stiffness multiplies \(D\chi\in L^\infty\).
Combining with \(v^{-1}DJ_1\) and the fixed scalar conversion into
the adapted chart gives
\[
\|F_*\|_{L^2_x}<10^{97}\mathcal D .
\]

The [original inverse and weak lift](RES001_RTAU_PREPARED_LOW_ORDER_WORK_V1_REPORT_2026-12-04.md)
bound \(\mathcal D\) by \(10^{21}\mathcal N_\delta\), allowing
the extra native clock configuration, fast fields, principal
readout and norm conversions, and \(\mathcal N_\delta<10^{142}Z_T\).
The actual prepared \(b=S^x+e\) has first-jet multiplier below
\(10^4\) by the original shift jets, force first jets and adapted
conversion. Thus the original advection part has the weak bound
\[
\|bDF_*\|_{H^{-1}_x}<10^{264}Z_T .
\]
In dual form \(bDF_*=D(bF_*)-(Db)F_*\), including the second
term even when it contributes to the physical weighted mean.
Use the original weighted Green map with gain 480 including the
fixed output normalization. The actual mixed pairing gives an
isolated advection work below \(10^{378}\mathcal E\). The signed
advection was not combined with the remaining time derivative.

The differentiated coefficient and reconstructed-slot rates in
\(\partial_t F_*\) are the remaining source calculation. The
prepared advection estimate supplies neither the full material
work nor uniform moving-domain control. Strong forced error,
first transition and \(t=0.05\) remain open. Review remains
deferred. \(\texttt{physics\_pass=false}\), \(\texttt{gate\_effect=NONE}\).

The first version failed the intermediate spatial-tail arithmetic check.
The gradient-flux allowance exceeds its rounded cap by a factor above
three. This revision carries the larger allowance through the source and
work bounds. The first version and its failed receipt are preserved.
