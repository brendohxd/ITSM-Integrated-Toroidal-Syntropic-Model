# A09.2 quantitative transfer of the reconstructed force potential rate

1 December 2026. The full weighted potential has numerical spatial and
weak time transfer bounds on reconstructed perturbation slots. The
background coefficient rate is controlled by the actual canonical
equations on the compatible spatial ball. To apply the transfer
bound to the full coupled energy, the weak rates of the reconstructed
perturbation slots still need numerical bounds in the physical norm.

## Actual material rate without a shift acceleration estimate

Use the [canonical background Euler rates](RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md).
Write \(u_o=H^{-1}(\pi_o-P_0)\) in the normalized ordinary action,
where \(H\) is the twelve-slot temporal Hessian and \(P_0\) the
affine ordinary momentum. The material rate is \(U=N u_o-B DN\),
where \(B\) is the frame lapse-gradient lift. It follows exactly that
\[
 \begin{aligned}
 (u_o)_t&=H^{-1}\big((\pi_o)_t-(P_0)_t-H_t u_o\big),\\
 U_t&=N(u_o)_t+N_t u_o-B_t DN-B D N_t .
 \end{aligned}
\]
The last two terms differentiate the original affine lapse correction.
Use the \(H^2\) multiplier inverse of the
[scalar trace calculation](RES001_RTAU_SCALAR_TRACE_RADIUS_V1_REPORT_2026-11-30.md).
The root inverse and the existing Neumann factor give a sufficient
multiplier bound \(10^{26}\). The upper partial coefficient bound
for \(H,P_0\) in \(H^2\) is \(10^{14}\) per first-jet frame from the
same action polarization and Cauchy estimates. The ordinary
configuration rates have \(H^2\) cap 30000 per slot, so their
gradients have \(H^1\) rates. The canonical ordinary momenta have
\(H^1\) rates below \(10^{62}\) per slot. The cofactor, volume and
lapse factors and their first time rates use \(N_t=-\beta N\psi_t\)
and the actual compatible metric and clock rates. These estimates give
\(\|U_t\|_{H^1}<10^{96}\) in the component sum, with no separate
shift acceleration. The ordinary material expression contains the
actual shift reconstruction through the choice of compatible rate
and canonical variables.

Let \(v=\sqrt{\det h}\), \(V=vh^{xx}\), \(L=-v^{-1}D(VD)\),
\(L_1=[\partial_t-S^xD,L]\), and \(T=\partial_t-(S^x+e)D\).
For \(\kappa=h^{xx}\) and \(K=h^{-1}\), use
\[
 \theta=\tfrac12\mathrm{tr}(K U_h),\qquad
 \dot V_m=v\big(\theta\kappa-(K U_h K)^{xx}\big),\qquad
 L_1=-\theta L-v^{-1}D(\dot V_m D).
\]
Both material coefficients have \(H^2\) bounds and \(H^1\) time
bounds. In particular the full inverse metric is differentiated
on both sides of \(U_h\). On the exact compatible background,
\[
 TZ=L(Np)+L_1\psi-eDZ.
\]
This expression lies in \(L^2\). Its rate lies in \(H^{-1}\)
from \(L_t(Np)+L((Np)_t)+(L_1)_t\psi+L_1\psi_t-e_tDZ-eDZ_t\).
The term \(L((Np)_t)\) is used at its weak order. Thus the
source's \(TZ\) coefficient can be differentiated directly from
the kinematics and canonical rates.

## Reconstructed slots and their distinct rate spaces

Let \(\delta q\) be the reconstructed ordinary configurations,
\(\chi=\delta\psi\), and \(o\) the original ordinary principal data.
Take the characteristic gradient and momentum injections
\(D\delta q=L_o o+r_q\), \(\delta\pi_o=L_p o+r_p\) of the
[ordinary geometry lift](RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md).
Use the reconstructed input vector
\(\boldsymbol r=(\chi,\delta q,o,r_q,r_p)\) with spatial sum norm
\[
 |\boldsymbol r|_s=\|\chi\|_{H^2}+\|\delta q\|_{H^1}
                   +\|o\|_2+\|r_q\|_{H^1}+\|r_p\|_{H^1}.
\]
The same slots admit the weaker norm
\[
 |\boldsymbol r|_w=\|\chi\|_{H^1}+\|\delta q\|_2
                   +\|o\|_{H^{-1}}+\|r_q\|_2+\|r_p\|_2 .
\]
Use the original finite partners in the reconstructed slots and retain
their time rates when evaluating \(|\boldsymbol r_t|_w\).
The spatial and weak transfer maps below are evaluated as linear
expressions on these slot tuples. Along the physical tangent they are
the actual constrained slots, with their original range and charges.

In the material Legendre variation write
\(\delta U=U_o o+r_U\), where
\(r_U=A^{-1}(r_p-B_mr_q-C_m\delta q)\) with its original
ordinary temporal inverse and both affine coefficients. At a spatial
slot tuple \(r_U\in H^1\), and at a weak tuple \(r_U\in L^2\).
At fixed spatial slots the coefficient derivative of \(r_U\)
is evaluated via
\((A^{-1})_t=-A^{-1}A_tA^{-1}\) and the rates of \(B_m,C_m\).
Equivalently one may differentiate the solved linear row
\(A r_U=r_p-B_mr_q-C_m\delta q\), where the term \(A_t r_U\)
is retained. These formulas give the same rate and keep the
moving material coefficients.

## Source, coefficient rate and weak slot evaluation

Take the exact source from the
[combined spatial potential](RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md)
with its leading reverse flux subtracted for general \(o\):
\[
 F_*=[L,eD]\chi+L(c\chi)+L_1\chi
       +R_1-v^{-1}D J_1,\quad
 J_1=J_*-J_o o,\quad R_1=R_*-v^{-1}(DJ_o)o .
\]
The companion \(\delta S^x DZ\) remains in the first force
equation outside \(F_*\). In \(J_1\), use \(r_U,r_q\) in
the material log-stiffness term and the derivative terms in \(DJ_h\)
and \(DF\), leaving all coefficient-gradient and undifferentiated
configuration terms. Thus \(J_1\) is \(H^1\) on the spatial slots and
\(L^2\) on the weak slots. Its fixed-slot coefficient derivative on
spatial slots is \(L^2\). In particular \(D(Np)_t\), \((De)_t\)
and \((D B_\chi)_t\) may be \(L^2\) and multiply \(H^1\)
configurations in the differentiated flux.

For \(R_1\), the \(mTZ\) term uses \(TZ\in L^2\).
Its coefficient derivative uses \((TZ)_t\in H^{-1}\)
against \(m\in H^1\). Its weak slot evaluation pairs \(m\in L^2\)
with \(TZ\in L^2\) in \(L^1\subset H^{-1}\). In the remaining
local terms, \(D m\) at weak input is \(H^{-1}\), the
regular coefficient \(D d_e-D\theta\) can multiply \(J_h\in L^2\)
with an \(H^{-1}\) result, and \(DJ_o\in H^1\) multiplies
the weak \(o\) input. \(D d_{e,t}\) has order \(H^{-1}\) in
the fixed-slot coefficient calculation and multiplies the spatial
\(H^1\) flux. Thus \(R_1\) is \(L^2\) on spatial slots, and its
weak-input and fixed-slot coefficient maps land in \(H^{-1}\).

To evaluate \([L,eD]\chi\) at weak clock order or differentiate
the coefficient \(e\), use its expanded divergence identity from
the [auxiliary clock owner](RES001_RTAU_AUXILIARY_CLOCK_LIFT_V1_REPORT_2026-11-29.md).
The first multiplier on \(D^2\chi\) is \(e D\kappa-\kappa De\);
the divergence flux is \(-\kappa De\,D\chi\); the final local
coefficient is \((D\kappa-\ell)De+eD\ell\), with \(\ell=DV/v\).
This keeps the third-derivative cancellation on weak clock inputs.
With \(\chi\in H^2\), \(e_t\in H^1\), the product
\((D e_t)D^2\chi\) only requires \(L^1\). The direct \(L(c\chi)\)
and \(L_1\chi\) terms use the same flux and dual multiplier rules.

For a numerical majorant use the common pointwise disc \(10^{-61}\)
for the undifferentiated local action coefficient functions. Geometry,
force partials, material inverses and the \(L_o,L_p,U_o,J_o\)
injections have a sufficient joint pointwise envelope \(10^{45}\).
In particular \(\|L_o\|\le128,\ \|L_p\|\le2,\ \|U_o\|<10^{18}\)
are from the principal coefficient owner. The normalized material and
ordinary first-jet coefficient maps use the small-disc ordinary action
polarization. Cauchy's force bound \(16\cdot100/(10^{-13})^2\)
covers entries involving second force partials. The \(F_{pp}\)
denominator is separated from zero by its measured branch and the
small-disc continuation. The \(H^2\) coefficient inputs have sum
bound \(10^4\), and their \(H^1\) time inputs have sum bound \(10^{100}\),
including the material rates, \(p_t\), \(\psi_t\), \(s_t\), \(Z_t\)
and the canonical rates. The fixed chart factors have zero time rate.
Directional Cauchy estimates through order two and the spatial chain
rule give \(C=10^{280}\) for all these local coefficients in \(H^2\)
and their rates in \(H^1\). Divergence derivatives in the source
are then applied in the indicated weak or strong topology.

The rational majorant uses the \(H^1\) and dual product bounds, and
\(\|fg\|_{H^{-1}}\le2\|f\|_2\|g\|_2\).
The \(r_U\) and kinematic \(TZ\) evaluations fit \(C^3,C^5\),
the flux and local evaluations fit \(C^8,C^9\), and the clock
terms fit \(C^6\). This gives a common cap \(C^{11}\) for
\(F_*:\boldsymbol r_s\to L^2\), its fixed-slot coefficient
derivative \(\boldsymbol r_s\to H^{-1}\), and its weak evaluation
\(\boldsymbol r_w\to H^{-1}\).

## Weighted potential and the remaining input estimate

Use \(\Phi=G F_*\) with \(P_\Delta=-D(VD)\) and
\(P_\Delta G f=v(f-M_v f)\), where the weighted \(M_v\) remains
the physical range projection. In the adapted chart the transported
original output normalization is the fixed inverse-Jacobian-weighted
coordinate mean. From the [weighted Green bound](RES001_RTAU_PROJECTED_GREEN_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md)
subtract its inherited mean from the adapted-mean-zero solution.
The factor in both output norms is below three. The subtraction is
fixed in time. Differentiate the true density source and the stiffness:
\[
 P_\Delta G_t=(v(I-M_v))_t-(P_\Delta)_t G .
\]
The same known coefficient derivative bound applies with the factor
three. For moving reconstructed slots the exact rate is
\[
 \partial_t\Phi=G_t F_*(\boldsymbol r)
      +G(\partial_t^{\rm coef}F_*)(\boldsymbol r)
      +G F_*(\boldsymbol r_t).
\]
This yields
\[
 \|\Phi\|_{H^2}\le C^{12}|\boldsymbol r|_s,\qquad
 \|\Phi_t\|_{H^1}\le C^{12}(|\boldsymbol r|_s+|\boldsymbol r_t|_w).
\]
The complete added term
\(\Phi_t-(S^x+e)D\Phi-\eta\Phi\) has the same slot
dependence with sufficient cap \(C^{18}\). Here
\(\eta=(\partial_t-(S^x+e)D)\log a+ D(S^x+e)\) is the
original second-row multiplier. The spatial drift and mass product
use \(H^2\) for the potential and \(H^1\) for the coefficient.
The original weighted source mean stays in the first equation.

These are coarse transfer bounds. The numerical estimates of
\(r_{q,t},r_{p,t}\), the perturbation rates feeding them, and the
original finite-partner rates in the physical tangent norm remain
to be inserted. They cannot be taken from the background rates
above. The resulting force-potential bound must then be combined
with the remaining reconstructed ordinary and second-force terms.

The [rational calculation](../../../Analysis/MasterTests/outputs/rtau_weighted_potential_rate_transfer_v1_20261201/receipt.json)
and [independent exact audit](../../../Analysis/MasterTests/outputs/rtau_weighted_potential_rate_transfer_audit_v1_20261201/receipt.json)
check material Legendre differentiation, the weak commutator and
the moving weighted Green rate with the inherited output mean.
The calculation passed 5/5 and the separate audit passed 6/6. Both
replayed byte for byte. Numerical residence, dynamical coupling error and physical validity
remain open. Review deferred, physics_pass=false, gate_effect=NONE.
R-tau remains unadopted.
