# A09.2 weak time rate of the moving trace-gradient remainder

30 November 2026. The normalized other-action equation admits an
\(L^2\) time rate for its compensated trace gradient on compatible
supplied data. The general-planar calculation needs a moving
curvature-based trace projection. The known conformal projection is
its prepared-event specialization.

## Metric and momentum principal terms

Use the actual canonical arrays \(A_0,A_1,A_2,P_0,P_1\) from the
[normalized other-action owner](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md).
The notation \(P_0\) in this report is its momentum coefficient row.
The principal second-derivative field row \(C=A_2\) comes from the
curvature part of the lapse improvement. With \(H=h^{-1}\),
\(\kappa=H^{zz}\), it contracts a symmetric metric increment \(k_h\) as
\[
 C\cdot k=-\frac{M_P^2}{2}
      (\kappa H^{ij}-H^{zi}H^{zj})(k_h)_{ij}.
\]
The contraction sums both off-diagonal entries. Write the metric as
\(h=\left(\begin{smallmatrix}G+mm^\mathsf T/c&m\\m^\mathsf T&c\end{smallmatrix}\right)\),
and use the existing trace section \(\tau\) given by \(\delta G=G f\).
Set \(\ell_m=G^{-1}m/c\). On transverse increments the curvature row
is proportional to \(\kappa G^{-1}-\ell_m\ell_m^\mathsf T\). A
\(G\)-trace-free increment can have nonzero curvature contraction
if \(m\ne0\). This is checked with the full inverse metric in the
nonconformal fixture.

The actual trace coefficient
\(a_2=C\cdot\tau=-\frac{M_P^2}{2}
[2/c+m^\mathsf T G^{-1}m/c^2]\) stays nonzero on the positive branch.
For the same original perturbation define
\[
 f=(C\cdot\delta q)/a_2,\qquad k=\delta q-\tau f .
\]
Then \(C\cdot k=0\) and
\(C\cdot D^2k=-2(DC)\cdot Dk-(D^2C)\cdot k\).
The projection is differentiated through \(C\cdot k_t=-C_t\cdot k\).
Original trace, free fields, means and moduli are recovered from the
same \(\delta q\); in particular the new \(f\) mean is not imposed
as a replacement for the original trace mean or fixed-charge data.

The full derivative-momentum row \(P_1\) comes from the frame part
of the same improvement. After moving it to the right let
\(p=(\delta\pi_{V^x},\delta\pi_{V^y},\delta\pi_{V^z})\) and
\(b_i=\gamma h^{iz}/\sqrt{\det h}\). Both transverse entries are
allowed when the metric has mixed components.

## Actual lower source and projected gradient

Let \(s_\Sigma=w+T_\xi\xi+\alpha D\chi\) be the prescribed corrected-density
source with the inherited weighted primitive normalization. Expand the
trace section using \(a_1=A_1\cdot\tau+2C\cdot D\tau\) and
\(a_0=A_0\cdot\tau+A_1\cdot D\tau+C\cdot D^2\tau\). On already
compatible perturbations the original equation reads
\[
 a_2D^2 f+a_1 Df+a_0 f=D(b\cdot p)+r_0 ,
\]
\[
 r_0=s_\Sigma-A_0\cdot k-(A_1-2DC)\cdot Dk
       +(D^2C)\cdot k-P_0\cdot\delta\pi-(Db)\cdot p .
\]
Here \(\delta\pi\) is the full momentum in the canonical \(P_0\) slots,
including the eliminated momenta with their means. This form keeps
that entire nonlocal contribution in the source. The equation is
used to bound the rate of an already reconstructed trace.

Put \(l=b/a_2\) and \(g=Df-l\cdot p\). The exact equation is
\[
 Dg=a_2^{-1}\big[r_0-a_1g-a_0 f+(Da_2-a_1)l\cdot p\big]\equiv F_g ,
\quad
 \langle g\rangle=-\langle l\cdot p\rangle .
\]
For the original differentiated constraint \(F_{g,t}\) must have
zero ordinary mean. On its compatible image the time derivative is
\[
 g_t=P F_{g,t}-\langle l_t\cdot p+l\cdot p_t\rangle ,
\]
with the fixed-coordinate periodic primitive \(P\). All pairings
with \(p_t\) retain the full coefficient. Projection of an off-range
source does not establish the original constraint.

## Conditional rate estimate

Use the supplied stronger background and assume its bounded
ordinary Legendre inverse. In particular take \(q\in H^3\),
\(\dot q\in H^2\), background canonical momentum in \(H^2\) with
its rate in \(L^2\), and the inherited bounded primitive and
primitive-rate maps. From the canonical arrays, \(C,\tau,b\in H^3\)
with rates in \(H^2\). The frame derivative coefficient and
curvature coefficient depend algebraically on the background fields.
The first-derivative row \(A_1\) contains \(D(F_{0,d})\), whose inner
coefficient is the geometric curvature row. Thus \(A_1,P_0\) are
\(H^1\) multipliers with rates at least \(L^2\). The rate of
\(D(F_{0,q})\) in \(A_0\) can be only \(H^{-1}\) using the supplied
momentum rate. The measure contribution to \(A_0\) has the same weak
bound by the canonical improvement identity. Accordingly
\(A_0,a_0\) are \(H^1\) multipliers and their rates can be taken in
\(H^{-1}\). The formulas are evaluated in the material Legendre
representation. Shift-rate terms do not enter those canonical arrays
independently.

For compatible configuration perturbations in \(H^1\) with rates
in \(L^2\), \(f,k\in H^1\) and \(f_t,k_t\in L^2\).
The weak momentum rate here uses the [eliminated remainder
solve](RES001_RTAU_WEAK_MOMENTUM_REMAINDER_RATE_V1_REPORT_2026-11-30.md)
with the free \(H^{-1}\) rates and original mean rates supplied.
The corrected-density source uses \(w_t,\xi_t\in H^{-1}\),
\(\chi_t\in H^1\), and \(T_{\xi,t}\) bounded into \(H^{-1}\) on
the supplied normalization. Then \(r_0\in L^2\) and
\(r_{0,t}\in H^{-1}\). Products of coefficient rates in \(L^2\)
with first perturbation derivatives in \(L^2\) use
\(L^1\subset H^{-1}\). Products involving \(A_{0,t}\) use the
\(H^1\) factor \(k\), and the term with \(Dk_t\) uses the weak
multiplier bound for \(A_1-2DC\). The same product rules yield
\(g\in H^1\) and \(F_{g,t}\in H^{-1}\) because directly
\(g_t=Df_t-l_t\cdot p-l\cdot p_t\in H^{-1}\). The primitive and
mean equation therefore improve \(g_t\) to \(L^2\), with bound
\[
 \|g_t\|_2\le\sqrt{2}\|F_{g,t}\|_{H^{-1}}+
                 |\langle l_t\cdot p+l\cdot p_t\rangle| .
\]
The trace-gradient remainder in the full configuration gradient is
\(\tau g+(D\tau)f\). Its rate is \(L^2\). The independent \(Dk\)
gradient remains in the ordinary principal variables.

## Verification and scope

The [calculation](../../../Analysis/MasterTests/outputs/rtau_weak_trace_gradient_rate_v1_20261130/receipt.json)
passed 5/5 checks. The [independent full-metric and periodic audit](../../../Analysis/MasterTests/outputs/rtau_weak_trace_gradient_rate_audit_v1_20261130/receipt.json)
passed 6/6 checks and detected a frozen projection and missing
transverse frame-momentum columns. Both receipts replayed byte for byte.

The next step is to put the trace and momentum remainder rates into the
same ordinary Legendre row, retaining the moving gauge reconstruction
and the associated leading cross derivative. The supplied weak rates,
range and charge preservation, inverse of the combined geometry lift,
and the coupled physical time window still require composition.
Review DEFERRED. physics_pass=false, gate_effect=NONE.
