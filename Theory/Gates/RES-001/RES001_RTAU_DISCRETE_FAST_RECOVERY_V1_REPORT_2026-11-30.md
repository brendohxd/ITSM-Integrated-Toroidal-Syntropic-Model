# A09.2 discrete recovery of the fast H3 state

30 November 2026. The nonlinear compatible energy projection admits a
cutoff-independent recovery of both fast \(H^3\) norms from its
projected rate and the ordinary higher state norm. A compatible
rotated second-derivative test uses the positive local principal form
of the actual graph pairing. The recovery holds on a sufficiently
small weaker neighborhood of the exact prepared root. It requires a
separate uniform estimate for the higher ordinary state before it
can give a nonlinear lifespan. R-tau remains unadopted. Review deferred,
physics_pass=false, gate_effect=NONE.

## Choice of finite reference trial spaces

Use the nonlinear chart \(x\mapsto\Gamma(x)\mapsto\Psi(x)\) from the
[original four-row graph](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md)
and the same [nonlinear rate projection](RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_REPORT_2026-11-30.md).
Choose fixed trigonometric source trial spaces \(\mathcal U_n\),
including finite partners and all allowed constants, in the reference
source components. The pointwise reference free metric coordinates
use a smooth frame, so the Fourier cutoff is imposed on their
components. In particular the two independent fast coordinates
are componentwise Fourier polynomials. To ensure density of truly
band-limited kernel data, approximate the four smooth rank columns
by finite trial columns \(D_b\) once at a fixed sufficiently large
cutoff. By boundedness of \(\ell_*=D\mathcal R(0)\),
\(\ell_*D_b\) is invertible, where \(\mathcal R\) is the actual
four-row residual. For all larger cutoffs set
\[
 \mathcal V_n=\mathcal U_n\cap\ker\ell_*,\qquad
 P_b=I-D_b(\ell_*D_b)^{-1}\ell_* .
\]
The correction has fixed frequency support. \(P_b\) maps
\(\mathcal U_n\) into \(\mathcal V_n\), and boundedness on the mixed
norm gives density in the kernel. It is used to construct trial
vectors only. The nonlinear chart still uses its original fixed
smooth complement \(D_0\), and its four nonlinear compatibility
rows always vanish.

The [projected joint inverse](RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_REPORT_2026-11-25.md)
and residual maps at the prepared root accept \(L^2\) data in
both fast slots for the spatial solve: they give clock \(H^2\),
ordinary configuration \(H^1\), momentum \(L^2\) and finite
residuals. In particular applying \(\ell_*\) to a fast-only
vector costs only its \(L^2\) norm. The finite repair therefore
has a mixed norm bounded by \(C\) times this same lower norm,
independently of the cutoff.

## The frozen graph pairing's local principal form

At the smooth prepared state, the fast graph energy in potentials
uses the positive multipliers \(m,o\) and stiffness \(V\) of the
[frozen reciprocal graph](RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_REPORT_2026-11-28.md).
For each scalar block put
\[
 P_V=-D(VD),\quad B_m=oP_Vm,\quad
 \mathcal S=I+B_m^*B_m,\quad
 S_0=I-D(moV D).
\]
The leading coefficient of both \(\mathcal S\) and \(S_0^2\) is
\((moV)^2\), and their third derivative coefficients also agree.
One can either expand the two divergences or use that for a real
formally self-adjoint scalar fourth-order expression the third
coefficient is twice the derivative of the fourth. Self-adjointness
with the same principal coefficient also follows directly from
the two displayed forms. The difference has order at most two
with smooth anchor coefficients. Therefore in quadratic form sense,
with common form domain \(H^2\),
\[
 S_0^2-C S_0\ \le\ \mathcal S\ \le\ S_0^2+C S_0
\]
for a finite positive \(C\), by periodic integration by parts and
coercivity of \(S_0\). The square root is order-preserving for
positive forms by its resolvent integral. For the upper bound
compare to \((S_0+C/2)^2\). For the lower bound add \(C^2/4\)
to \(\mathcal S\) and compare to \((S_0-C/2)^2\). Functional
calculus gives \((\mathcal S+C^2/4)^{1/2}\le
\mathcal S^{1/2}+C/2\) and \(|S_0-C/2|\ge S_0-C/2\).
Consequently \(\mathcal S^{1/2}-S_0\) is bounded as a form
on \(L^2\), by \(-C I\) and \(C I/2\).

A potential \(p\) has frozen scalar graph quadratic form
\(\langle p/m,\mathcal S^{1/2}(p/m)\rangle\).
Integrating the cross terms in \(\langle p/m,S_0(p/m)\rangle\)
by parts gives the local principal form
\(\langle (oV/m)|Dp|^2\rangle\), with bounded \(L^2\) remainder.
All constant potentials still get their original graph energy.
This is a principal-form comparison on the prepared coefficients.
It does not replace the graph energy used in the time derivative.

For fast-only perturbations the projected anchor reconstruction
has its ordinary component bounded in \(L^2\) by the lower fast
\(L^2\) input. The combined Green change has the same lower-to-
\(H^1\) bound here: at the smooth anchor its geometric flux needs
the clock in \(H^2\), the ordinary configuration in \(H^1\) and
the material/gauge linearized kinematic rates in \(L^2/H^1\).
The formulas for the weighted local sources then act into
\(H^{-1}\), including the undifferentiated fast \(\zeta,\xi\)
terms in \(L^2\). No spatial derivative of the fast input
appears in the geometric flux after its principal subtraction.
The two periodic changes also map corrections from the lower
overall \(L^2\) space into fast \(H^1\). Thus, on fast-only
input \(u_f\), the fast transform differs from
\(\operatorname{diag}(j_*,a_*)u_f\) by an \(H^1\) term bounded
by \(C\|u_f\|_2\), with \(j=b_{\rm reg}N\) and \(a=a_\phi\).
An off-kernel fast vector in this comparison uses the bounded
projected reconstruction at the anchor. The actual tested vectors
are in the kernel. After multiplying by \(j_*,a_*\) and polarizing,
the anchor bilinear form on fast-only vectors is
\[
 a_*^{f}(u,v)=\sum_{i=1}^2\langle \mu_i\,D u_i\,D v_i\rangle
       +\mathcal B_*(u,v),\qquad
 |\mathcal B_*(u,v)|\le C(\|u\|_{H^1}\|v\|_2+\|u\|_2\|v\|_{H^1}),
\]
where the \(\mu_i\) are smooth and strictly positive. This comparison
includes the ordinary energy and all changes of chart.

## Leading fast rates and the compatible elliptic test

Let \(x_f\) be the two fast source increments in the fixed reference
kernel. The actual fast fields differ from their prepared values
plus \(x_f\) by the smooth finite columns \(D_0g(x)\).
Their contribution to two spatial derivatives in \(H^1\) is bounded
on the weak chart. The original [auxiliary and canonical force rows](RES001_RTAU_TIME_TANGENT_FAST_RECOVERY_V1_REPORT_2026-11-30.md)
give, with their signs retained,
\[
 \mathcal F_f(x)
   = \operatorname{diag}(\kappa a_\phi,d)\,
           J_0 D^2x_f+R_f,\qquad
 J_0=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 d=b_{\rm reg}NV,\quad a_\phi=N/(vF_{pp}).
\]
The term from \(Z_t\) comes from \(L(Np)\).
For \(Np\) as a smooth function of \(q_o,\pi_\psi,D\psi,\psi\), its
second derivative has \(a_\phi D^2\pi_\psi\) and terms with other
second derivatives or products of first derivatives.
The latter terms are bounded in \(H^1\) using \(q_o\in H^3\),
\(D\psi\in H^3\) from \(D(V D\psi)=-vZ\), and the lower
\(\pi_\psi\in H^2\) bound for the products. The material
commutator \(L_1\psi\) uses the true ordinary \(H^2\) material
rates, and its H1 bound retains those rates. For the second
fast equation \(D(d DZ)\) contributes \(d D^2Z\), with
\((Dd)DZ\), the ordinary and force currents and normalized
density source bounded in \(H^1\) by the corresponding lower
norms. Periodic means and the gauge harmonic data remain.

On a bounded lower set with
\(q_o\in H^2,\pi_o\in H^1,\Sigma\in H^1\),
\(Z,\pi_\psi\in H^2\), and the local positive branch margins,
one has the estimate
\[
 \|R_f\|_{H^1}+\|\mathcal F_o(x)\|_2+|\mathcal F_{\rm fin}(x)|
       \le C_{\rm lo}(1+\|q_o\|_{H^3}+\|\pi_o\|_{H^2}).
\]
Here the ordinary component is measured in the ordinary low
gradient, momentum and corrected-density norm. In particular its
density derivative uses the actual material Ward density equation.
Before the fixed reference coordinate projection, the whole source
velocity has both fast rates in \(L^2\) on this lower set. The
finite reference correction therefore costs only this lower
norm and is included in \(R_f\). The displayed estimate uses
one higher ordinary factor in the products with a lower
coefficient, and needs no fast \(H^3\) factor in the remainder.
The necessary finite and lower norm bounds are hypotheses
of this recovery step.

Use \(u=J_0D^2x_f\) in the raw fast slots and
\(w=P_b(0,u,0)\in\mathcal V_n\).
It differs from the pure fast test by \(O(\|u\|_2)\)
in the mixed norm. Multiplication by
\(\operatorname{diag}(\kappa a_\phi,d)_*\) in the anchor pairing
gives a positive multiple of \(\|Du\|_2^2\) up to
\(C\|u\|_2\|u\|_{H^1}\), by the principal form above. Use the weak
metric continuity proved for the full pullback. In making this
bilinear comparison with raw vectors one can extend the
finite graph as \(y+D_0g(P_*y)\), with \(P_*\) the fixed kernel
projection from the spatial chart. Its derivative is the identity
at the anchor. The weak projected source maps and energy pullback
extend smoothly to these ambient arguments, and restrict to the
physical tangent on the kernel. This use of the extension
does not evaluate the physical evolution on invalid data.
The actual positive scalar coefficients also vary continuously
in \(H^1\). On a sufficiently small weak chart both changes
are bounded by \(\epsilon\|u\|_{H^1}^2\) in the test, so they
are absorbed by the positive anchor coefficient. No assumption
that the prepared variable coefficients equal constants is needed.

Finally \(a_x(w,v_n)=a_x(w,\mathcal F(x))\)
for the projected rate \(v_n\). The inequality above and the bound
for \(R_f\) give
\[
 c\|u\|_{H^1}^2
 \le C\|u\|_{H^1}(\|v_n\|_{\mathcal X}
     +1+\|q_o\|_{H^3}+\|\pi_o\|_{H^2}+\|u\|_2).
\]
The \(L^2\) norm of \(u\) is controlled by the lower \(H^2\)
bound. Restoring the smooth reference and finite columns yields
\[
 \|Z\|_{H^3}+\|\pi_\psi\|_{H^3}
 \le C_{\rm lo}\bigl(1+\|v_n\|_{\mathcal X}
                         +\|q_o\|_{H^3}+\|\pi_o\|_{H^2}\bigr)
\]
independently of \(n\). This recovery uses the compatible test and
does not require the omitted fast Fourier edge to be small in \(H^1\).

## Verification and remaining step

The [frozen contract](RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_SPEC_2026-11-30.md),
[calculation](../../../Analysis/MasterTests/outputs/rtau_discrete_fast_recovery_v1_20261130/receipt.json)
and [separate differential/Fourier audit](../../../Analysis/MasterTests/outputs/rtau_discrete_fast_recovery_audit_v1_20261130/receipt.json)
passed 5/5 each with 885 and 887 pins, and replayed byte for byte.
The independent controls check a variable-coefficient graph square,
retained positive Fourier pairing and a nonzero omitted edge.
The norm result follows from the form comparison and the exact
compatible test.

Next derive the cutoff-independent higher ordinary estimate for
this same nonlinear metric projection. Its ordinary Ward flux,
corrected density and projection terms must be controlled before
the discrete fast recovery can close the strong neighborhood
and a uniform lifespan. Nonlinear consistency, actual evolution
and a physical interval stay open.
