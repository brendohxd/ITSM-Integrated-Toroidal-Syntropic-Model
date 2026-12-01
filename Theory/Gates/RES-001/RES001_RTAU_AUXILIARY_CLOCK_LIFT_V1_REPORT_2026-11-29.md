# A09.2 differentiated auxiliary clock lift

29 November 2026. Conditional component of the actual R-tau mixed-energy
calculation. The prepared compatible-image inverse is checked on all 16
cells. Time-dependent estimates assume the stronger supplied background
of the reciprocal mixed core and a compatible reconstructed clock rate.

## Clock equation and weighted lift

Write \(D=\partial_z\), \(L=v^{-1}P_\Delta\), \(P_\Delta=-D(V_\Delta D)\),
\(V_\Delta=v\kappa\) and \(\ell=DV_\Delta/v\). Use the normalized clock
perturbation \(\chi\), with \(\zeta=L\chi+\delta L[h]\psi\). The existing
clock row has \(Y=a_\phi\xi\), advection \(b=S^z-v_\phi\) and lapse
coefficient \(c=-\beta N p_{\rm proper}\). In these coordinates

\[
\chi_t=Y+bD\chi+c\chi+F,\qquad
F=\sum_j B_j\delta q_j+\delta S^zD\psi .
\]

The change only handles the clock-local source \(E\chi=[L,bD]\chi+L(c\chi)\).
Let \(M_v f=\langle vf\rangle/\langle v\rangle\), \(Q_v=I-M_v\), and
\(M_0\) be the ordinary periodic mean. Define
\(G=P_\Delta^{-1}vQ_v\) with \(M_0 G=0\). Then \(LG=Q_v\) and \(GL=I-M_0\).
The momentum-potential change is

\[
\mathscr C\chi=GE\chi=(I-M_0)(bD\chi+c\chi)-G(bDL\chi),
\qquad Y_\#=Y+\mathscr C\chi .
\]

In the \(\zeta\) row \(LY+E\chi=LY_\#+M_v E\chi\), where
\[
M_v E\chi=\frac{\langle D(vb)L\chi\rangle}{\langle v\rangle}.
\]
The formula follows by periodic integration by parts and retains the
weighted mean as a separate source. The independent clock mean remains
part of the reconstructed data. The other sources in this row are
\(L_t\chi\), \(LF\) and
\((\partial_t-bD)(\delta L[h]\psi)\).

## Spatial and time estimates

The exact weak commutator is
\[
[L,bD]\chi=(bD\kappa-\kappa Db)D^2\chi
 +D(-\kappa Db\,D\chi)+[(D\kappa-\ell)Db+bD\ell]D\chi .
\]
For \(b,c\in H^2\), \(\kappa\in H^3\), \(\ell\in H^2\), the first
coefficient is an \(H^1\) multiplier on \(H^{-1}\) by duality in one
dimension. The divergence has an \(L^2\) flux on \(H^1\) input.
Thus \(E:H^1\to H^{-1}\). On \(H^2\) input, \(D\chi\in L^\infty\)
and \(E:H^2\to L^2\). Weighted elliptic inversion therefore gives
\(\mathscr C:H^1\to H^1\) and \(\mathscr C:H^2\to H^2\).

For \(b_t,c_t\in H^1\), \(v_t,(V_\Delta)_t\in H^2\), differentiating
the alternative expression for the lift gives
\[
\mathscr C_t\chi=(I-M_0)(b_tD\chi+c_t\chi)
-G_t(bDL\chi)-G(b_tDL\chi+bDL_t\chi).
\]
Here \(L_t:H^2\to L^2\), and \(G_t:H^{-1}\to H^1\) follows by solving
\(P_\Delta G_t=(vQ_v)_t-(P_\Delta)_t G\) with \(M_0G_t=0\).
In particular
\[
\partial_t(M_v)f=\frac{\langle v_t f\rangle-\langle v_t\rangle M_v f}
{\langle v\rangle}.
\]
The dual multiplier bound controls \(b_tDL\chi\) in \(H^{-1}\).
If the compatible reconstruction supplies \(\chi_t\in H^1\) and
\(\chi\in H^2\), the added momentum-row source
\(\mathscr C_t\chi+\mathscr C\chi_t-bD(\mathscr C\chi)-\eta_a\mathscr C\chi\)
belongs to \(H^1\) for the existing \(H^1\) mass-drift multiplier
\(\eta_a=(\partial_t-bD)\log a_\phi\). For the clock row this uses
\(Y,F\in H^1\), including the reconstructed shift with its mean.
Control of \(F\) in this norm alone does not bound \(LF\) in \(H^1\).

## Prepared compatible-image inverse

On the prepared conformal slice \(v=\exp(3\lambda)\),
\(V_\Delta=\exp(\lambda)\), \(\lambda=\cos z/13000\), the periodic
coercivity estimate for \(G\) uses the zero-mean Poincaré inequality
and the dual norm of \(v(u-M_vu)\). For \(M_0u=0\),
\(\|u\|_{H^1}\le\sqrt2\|Du\|_2\) and
\(|M_vu|\le\|v-\langle v\rangle\|_2\|Du\|_2/\langle v\rangle\).
The verified bounds are \(\|G\|_{H^{-1}\to H^1}<3\) and
\(\|L\|_{H^2\to L^2}<2\).
The strict upper bounds for \(|b|,|Db|,|c|,|Dc|\) are respectively
0.001962, 0.003393, 0.080010 and 0.00002711. Together they give
\(\|\mathscr C\|_{H^2\to H^1}<0.118\).
At fixed other compatible coordinates and independent means, the
prepared inverse gives \(\|\Delta\chi\|_{H^2}\le
0.010016\,\|\Delta Y\|_2/\inf a_\phi\). Consequently the relative
increment of the change is below 0.004 in \(H^1\), giving a two-sided
estimate on that prepared image. This bound is specific to the
registered prepared inputs.

The [calculation receipt](../../../Analysis/MasterTests/outputs/rtau_auxiliary_clock_lift_v1_20261129/receipt.json)
and [independent periodic audit](../../../Analysis/MasterTests/outputs/rtau_auxiliary_clock_lift_audit_v1_20261129/receipt.json)
each passed 7/7 and replayed byte for byte. The exact weighted fixture
gives a residual of \(-3/8\) and detects omission of the mean.

The next coupled step is to combine \(L_t\chi\), the actual nonconformal
metric term and the ordinary and shift terms under the differentiated
constraints. Stronger-background persistence and the physical evolution
window remain open. Review DEFERRED. \(\texttt{physics\_pass=false}\),
\(\texttt{gate\_effect=NONE}\).
