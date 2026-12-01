# A09.2 ordinary high energy in the full-fast Schur metric

30 November 2026. The full-fast Schur metric retains the local ordinary
Ward and compensated-density symmetrizer in the fixed nonlinear chart.
Its remainder gains one ordinary derivative on the supplied strong
branch. The compatible separated-band approximation consequently admits
a cutoff-independent ordinary \(H^2\) energy estimate. This composes
with its mixed time-rate bound and discrete fast recovery. A common
nonlinear lifespan and passage to the actual equations remain open.
R-tau is unadopted. Review deferred, physics_pass=false, gate_effect=NONE.

## Local source-to-Ward map and its lower terms

Use the [nonlinear constraint chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md)
on a bounded strong neighborhood with its weak inverse margins.
For the ordinary parameters use the derivative of the eight free
reference configuration components, nine free momenta and fixed
density coordinate \(w_*\). The independent moduli, means and the
fixed low complement remain finite partners. In the fixed reference
configuration splitting write the principal derivative lift as
\(L_*X+\tau_*Df\), where \(X\) is the derivative of the eight
free components. \(\mathcal R(h)\) denotes the actual moving
projection of ordinary gradients onto the physical Ward slots.
Let \(C_h:Dq_h=b\cdot\pi_V+g\) be the exact nonlinear trace
current identity. Then the ordinary moving gradient is given
at principal order by
\[
 \mathcal R(h)\bigg[
     \left(I-\frac{\tau_* C_h}{C_h\tau_*}\right)L_*X
      +\frac{\tau_*}{C_h\tau_*}\,b\cdot\pi_V\bigg].
\]
The denominator is separated from zero near the prepared
chart. The map of \(X\) is invertible because the parenthesis
projects onto the moving trace kernel along the reference trace
section, a complement to both kernels on this neighborhood.
The mean and coefficient derivatives of \(L_*,\tau_*\) are
lower configuration terms. The free momentum slots enter
directly. The leading density slot is \(w_*\).
This gives an invertible local ordinary map \(A_o\) to the
Ward and density slots, including the pointwise stationary
compensation used by the Ward metric.

For the *tangent* map at any such strong state the differentiated
trace identity supplies
\[
 C_h:D\delta q_h-b\cdot\delta\pi_V
   =\delta g-(\delta C_h):Dq_h+(\delta b)\cdot\pi_V .
\]
The right side lies in \(H^1\) at the low tangent orders by the
[ordinary tangent estimate](RES001_RTAU_ORDINARY_MIXED_TANGENT_V1_REPORT_2026-11-30.md).
The other derivative terms from the moving basis and finite
constraint graph are also \(H^1\) in the ordinary output.
The actual density tangent is
\(\delta w=\delta w_*+(T_{\xi,*}-T_\xi)\xi+
(\alpha_*-\alpha)D\chi\), with the corresponding finite chart
terms. Its last two terms are \(H^1\) using \(P\xi\) and the
reconstructed \(H^2\) clock. Hence the local part of the ordinary
tangent output is precisely \(A_o\). The first and second periodic
changes contribute ordinary corrections gaining at least one
derivative. For pure fast inputs with their compatible finite
repair, the ordinary output is \(H^1\), already bounded by
the fast \(L^2\) slot norm. The projected spatial inverse and
linear residuals accept that fast input order on the supplied
branch. The force momentum remains in the original momentum source.

## The principal metric after minimization over high fast data

Write the complete tangent change, including its local ordinary
coordinate map, as \(\mathscr T\), with ordinary and fast outputs
and the inherited finite partners. The energy there is the sum
of the local Ward-density form \(H_W\), reciprocal graph form
and finite partner terms. The discussion above gives
\[
 (\mathscr T E_o)_o=A_o+R_o,\quad R_o:L^2\to H^1,\qquad
 (\mathscr T E_f)_o:L^2_f\to H^1_o .
\]
On smooth strong supplied data
\((\mathscr T E_f)_f=\operatorname{diag}(j,a_\phi)+R_f\),
where \(R_f:L^2_f\to H^1_f\). To see the last order,
the Green part on fast \(L^2\) uses the strong background
multipliers and the projected \(H^2\) clock and weak ordinary
kinematics. Its weak source lies in \(H^{-1}\) by the flux
identities, and the weighted inverse gains two derivatives.
The remaining corrections use the periodic primitives with
ordinary \(L^2\) input. The finite repair has a smooth output,
with coefficients controlled by the lower fast \(L^2\) order.
All these are bounds for the actual transformed system of
the [mixed tangent owner](RES001_RTAU_FULL_MIXED_TANGENT_V1_REPORT_2026-11-30.md).

Let \(\Pi_h\) remove only the fixed finite low portion of the
*transformed output* for the next choice of lift. It keeps the
constant potentials as finite output data elsewhere. The leading
compressed multiplication
\(\Pi_h\operatorname{diag}(j,a_\phi)|_h\) has a positive \(L^2\)
gap. It has a uniform \(H^1\) inverse by commuting the derivative
with the positive compressed equation, or by difference quotients.
The compressed remainder has \(H^1\) norm bounded by a constant
times the input \(L^2\) norm. Thus choosing the fixed lower
threshold of the high sector sufficiently large, independently
of the moving cutoff, makes
\(\Pi_h(\mathscr T E_f)_f\) invertible on the high \(H^1\) sector.
The omitted low sector here is still in the actual complement
and its equations are retained. This is a fixed choice for
a bounded strong neighborhood and no physical cutoff is implied.

For each ordinary parameter \(o\) choose a high fast lift \(z_o\)
that cancels the high transformed fast output:
\[
 z_o=-[\Pi_h(\mathscr T E_f)_f]^{-1}
                         \Pi_h(\mathscr T E_o)_f o,\qquad
 \Lambda o=E_o o+E_f z_o .
\]
It is bounded \(L^2_o\to H^1_f\). In these lift coordinates
\(\mathscr T\Lambda o\) has ordinary component
\(A_o o+R_\Lambda o\) with \(R_\Lambda:L^2\to H^1\),
a fixed finite-dimensional low fast component and the
finite outputs. Translation commutators of the lifts follow
from the first conjugation derivative of all these compressed
operators and inverses, using the
[separated-band estimates](RES001_RTAU_BUFFERED_FAST_PROJECTION_V1_REPORT_2026-11-30.md).
Consequently \(R_\Lambda^*:L^2\to H^1\) as well: \(D R_\Lambda^*
=-(D R_\Lambda)^*+[D,R_\Lambda^*]\) on the high ordinary
space. A low output functional also has an \(H^1\) adjoint
by its first translation derivative, where the fixed low
translation generator is zero.

The exact full-fast Schur form is the energy of \(\Lambda o\)
minus the remaining fast minimization form. If \(C_\Lambda\)
is its high-fast cross block in the mixed Hilbert spaces,
then in ordinary \(L^2\) Riesz form
\[
 S_\infty=\Lambda^*a_x\Lambda
                   -C_\Lambda^* a_{ff}^{-1} C_\Lambda .
\]
The first term has local part \(M=A_o^* H_W A_o\).
All other terms in it gain one ordinary derivative, by the
adjoint bounds just given and the smooth local coefficients.
For the subtraction, \(C_\Lambda^*:H^1_f\to H^1_o\):
the ordinary output of \(E_f\) gains one derivative, it
pairs with the local and lower parts of \(\Lambda o\), and
its fast output pairs only with the finite low output
of \(\Lambda o\). The adjoints of those finite output rows
gain the derivative as established above. Since
\(a_{ff}^{-1}C_\Lambda:L^2_o\to H^1_f\), the subtraction
also has this output gain. It follows that
\[
 S_\infty=M+\mathcal K,\qquad
 \mathcal K=\mathcal K^*,\quad
 \|\mathcal K u\|_{H^1_o}\le C\|u\|_{L^2_o}.
\]
The proof uses the actual full high fast minimization.
The local Ward density weight and stationary direction remain present.

## Nonlinear ordinary source has the same principal map

Evaluate the actual continuum instantaneous right-hand side
at any smooth compatible state in the supplied strong
neighborhood. Its ordinary material and coordinate rates
are \(H^2\), so \(\dot q_o\in H^2,\dot\pi_o\in H^1\).
The fast canonical and auxiliary rates are \(H^1\).
The [ordinary flux estimate](RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_REPORT_2026-11-30.md)
gives the actual moving-gradient and momentum Ward system
with its \(H^2\) source, including the local regulator \(DZ\)
and shift terms. The normalized other-action density has
the exact material equation
\((\partial_t-S^zD)\Sigma=-N\operatorname{tr}K\,\Sigma+R_\Sigma\)
with \(R_\Sigma\in H^2\) and the exact constrained Ward law.
In the fixed chart the time and advective derivatives of
\(T_{\xi,*}(\pi_\psi-\pi_{\psi,*})\) and
\(\alpha_* D(\psi-\psi_*)\) are \(H^2\).
The first gains a derivative on the \(H^1\) force momentum
rate and the second uses the actual \(H^3\) clock kinematics.
The anchored coefficients and their space derivatives
remain in these source terms. Thus the principal density
rate is \(S^z D w_*\). No identification with physical dust
density is made.

In the exact nonlinear gradient lift the lower trace term
uses \(g\) and the anchored geometry derivatives. The
instantaneous derivative of \(Dg\) is \(H^1\): use
\[
 Dg=\Sigma-L_\Sigma+(DC_h):Dh-(Db)\cdot\pi_V
\]
and the supplied \(H^2/H^1\) ordinary rates and
\(\Sigma_t\in H^1\). Differentiating the actual mean supplies
the remaining finite constant. Hence \(\dot g\in H^2\);
the other gradient lower terms keep the same time order.
The rate of \(A_o\) along the continuum instantaneous
kinematics is \(H^2\). This shows that converting the
nonlinear ordinary equations to the fixed source chart
uses the *same* \(A_o\) as the tangent metric calculation.
Writing the source rate as \(F_o\) gives
\[
 F_o=\mathcal A_o D o+R,\qquad
 \mathcal A_o=A_o^{-1} A_W A_o,\qquad
 R\in H^2_o ,
\]
with the ordinary and density principal advection included
in \(A_W\). In particular \(M\mathcal A_o=A_o^*H_W A_W A_o\)
is symmetric. Finite reference kernel corrections use
bounded original low rate data and have smooth ranges.
Restricting the Fourier derivative to the high parameters
only contributes fixed low terms, including their actual
source pairings. The displayed derivative loss is one
ordinary derivative in \(F_o\), while its source is \(H^2\).

## Cutoff-independent higher ordinary energy

Use a fast cutoff \(M_f\ge2n\) and the actual finite rate
\(v_o\). Let \(u_n\) be the full-Schur ordinary projection
of \(F_o\). The separated trial estimate gives
\(\|v_o-u_n\|_{H^2_o}\le C(\|F_f\|_{H^1_f}+\|F_o\|_2)\).
Its ordinary projection commutator also gives
\[
 |s_\infty(D^2o,D^2(u_n-F_o))|
          \le C\|o\|_{H^2}\|F_o\|_{H^1}.
\]
Both use the actual finite constraints and cutoffs.
In \(s_\infty(D^2 o,D^2F_o)\), the local part of the
top flux is bounded by periodic integration by parts
with the symmetric coefficient \(M\mathcal A_o\).
For the additional Schur part write
\(\langle\mathcal K D^2o,\mathcal A_o D^3o\rangle\).
By the \(H^1\) gain and the strong coefficient bounds,
integration by parts gives a bound by \(C\|o\|_{H^2}^2\).
The ordinary derivative commutators and the \(H^2\)
source \(R\) have the same orders as in the continuum
ordinary estimate. The metric derivative along the
*actual approximate* rate uses the weak metric
differentiability and Schur inverse derivative, rather
than the continuum velocity in that term.

Take \(E_{o,2}=\sum_{j=0}^2 s_\infty(D^j o,D^j o)\),
with the finite partners included at order zero. On
the supplied strong ball with the inverse margins, the
resulting bound is
\[
 \dot E_{o,2}\le C(1+\|v_n\|_{\mathcal X})E_{o,2}
   +C\sqrt{E_{o,2}}\,
       (\|R\|_{H^2_o}+\|F_o\|_{H^1_o}+\|F_f\|_{H^1_f}).
\]
The constants do not grow with either cutoff. The
discrete fast recovery bounds fast \(H^3\) from the mixed
projected time rate and the higher ordinary state.
The ordinary state reconstruction from \(E_{o,2}\)
uses the lower ordinary tier and the two actual
\(H^2\) primitive currents. The frozen density dictionary
bounds \(\Sigma\in H^2\) from \(w_*\in H^2\) and the
clock reconstruction. These estimates supply the joint
higher spatial and time-rate a priori control on
the supplied strong chart.

## Verification and remaining existence question

The [frozen specification](RES001_RTAU_FULL_SCHUR_ORDINARY_ENERGY_V1_SPEC_2026-11-30.md),
[calculation V2](../../../Analysis/MasterTests/outputs/rtau_full_schur_ordinary_energy_v2_20261130/receipt.json)
and [separate projection audit](../../../Analysis/MasterTests/outputs/rtau_full_schur_ordinary_energy_audit_v2_20261130/receipt.json)
passed 5/5 and 4/4 with 909 and 911 pins. Both replayed exactly.
The initial V1 algebra fixture had a wrong-size fast output
row and stopped before producing a receipt. V2 fixes that
fixture and checks exact polynomial equality in the trace
comparison. The V1 sources and hashes are preserved. The
Sobolev energy conclusion follows from the analytic argument.

Next show that the exact prepared data and the initial
projected rates admit a common uniform strong residence
interval. In particular the reconstruction must persist at
bounded strong norms under a sufficiently small weaker
displacement. Then prove consistency for the actual nonlinear
metric projection and pass the original equations to a limit.
The present a priori estimates do not establish that bootstrap,
an evolved background or a physical interval.
