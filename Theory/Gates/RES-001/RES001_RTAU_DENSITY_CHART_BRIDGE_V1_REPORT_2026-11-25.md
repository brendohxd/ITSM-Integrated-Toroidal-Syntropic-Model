# A09.2 corrected-density chart and initial inverse bridge

25 November 2026. Algebraic/input-chart bridge COMPLETE_SCOPED.
General evolving joint inverse and reduced cross blocks OPEN.
R-tau UNADOPTED; unchanged action; review DEFERRED;
Rule9_cleared=false; physics_pass=false; gate_effect=NONE.

## What advances

The preceding [joint trace/clock system](RES001_RTAU_JOINT_LIFT_V1_REPORT_2026-11-25.md)
uses total current I. The actual ordinary input is the corrected compensated
density w, not I. The exact conversion changes both trace and clock operators.
In particular, the raw regulator clock second derivative cancels from the
compensated density on the auxiliary constraint. It must not be carried
unchanged into a feedback estimate for w.

The [earlier initial force-coordinate estimate](../../../Analysis/MasterTests/outputs/rtau_strong_force_coordinate_v3_20261104/receipt.json)
already controls clock/metric feedback in corrected coordinates on its
compatible range. Its bound can be transported at the prepared initial slice.
It is an a priori bound, not a new surjectivity or background-admission proof.
This reuse avoids repeating the initial calculation; it does not extend its
scope to general future coefficients.

## Corrected density and current dictionary

Use the [owning force/density definitions](RES001_RTAU_ACTUAL_CORRECTED_DENSITY_V1_REPORT_2026-11-05.md):

    v=sqrt(det h), M=Nv, N=exp(-beta psi),
    p=(psi_t-S Dpsi)/N, s=Dpsi, pi_psi=v F_p,
    e=p F_p-F, rho=I/M, Sigma=rho+e+b Z^2/2.

Here F is the unchanged clock force function. Its partial derivatives F_q
hold p,s fixed and retain all metric/frame dependence. Write chi=delta psi,
xi=delta pi_psi, zeta=delta Z and sigma=delta v/v. On a locally regular
Legendre branch F_pp!=0, implicit canonical differentiation gives

    delta e=(p/v)xi-p F_p sigma-sum(F_q delta q)-F_s Dchi.

For the registered corrected variable write T_xi for its entire primitive
term, with its declared coordinate normalization:

    w=delta Sigma-T_xi-alpha Dchi, alpha=-(p F_ps+F_s).

At the old initial chart T_xi=c_old P_old xi. Its transported expression is
given below; no new evolution-normal-form coefficient is postulated. Then

    delta rho=w+T_xi-p F_ps Dchi-(p/v)xi
                 +p F_p sigma+sum(F_q delta q)-b Z zeta,
    delta I=M[w+T_xi-p F_ps Dchi-(p/v)xi
                 +(rho+p F_p)sigma+sum(F_q delta q)
                 -beta rho chi-b Z zeta].

This is a differential identity, not a new equation of state or new matter
input. The force function has no explicit undifferentiated psi dependence
in this action. Clock lapse dependence is retained by -beta rho chi.

For the trace direction delta q=tau f+delta q_free, sigma=f+sigma_free,
define theta=rho+p F_p+sum(F_q tau_q). If the actual current variation is

    delta I=L_trace f+S_chi chi+J_free,

the corrected equation is

    L_w f+S_w chi=r_w,
    L_w=M^-1 L_trace-theta,
    S_w=M^-1 S_chi+p F_ps D+beta rho,
    r_w=w+T_xi-(p/v)xi-b Z zeta
           +(rho+p F_p)sigma_free+sum(F_q delta q_free)-J_free/M.

Multiplication by M^-1 is on the left. All mean, momentum and auxiliary
conditions remain. Together with C f+Delta chi=r_aux, the corresponding
formal Schur expression is L_w-S_w K_Delta C, on the compatible range and
with the same off-range-extension caveat as the preceding owner. The total-I
Schur expression is not a substitute for this corrected-density operator.

## Constraint-dependent regulator cancellation

The [current owner](RES001_RTAU_PLANAR_CURRENT_OPERATOR_V2_REPORT_2026-11-19.md)
gives I_reg=b M(Z^2/2+Z Delta psi). The compensation therefore obeys

    I_reg+b M Z^2/2=b M Z(Z+Delta psi).

On a background satisfying Z+Delta psi=0 its tangent is

    delta(I_reg+b M Z^2/2)
       =b M Z[zeta+Delta chi+C f+R_aux].

It vanishes on the full auxiliary tangent. Deleting C f or R_aux before
combination leaves a real residual. Eliminating Z first gives the same
cancellation, including both volume/lapse variations. In particular the
raw coefficient b M Z kappa D^2chi cancels with the auxiliary contribution
in the compensation. This does not allow discarding the regulator from the
action, its evolution, its energy, or off-constraint data. Momentum feedback
from the total pi_psi Dchi term also remains; the entire clock operator is
not declared zero. The full other-action operator has not been independently
recomputed in this package.

## Transported primitive: profile and normalization

Fix a degree-one periodic chart u=Phi(z), J=Phi'>0 and scalar pullback
U f=f composed with Phi^-1. Hold Phi fixed during this tangent. Scalars
transform by U, whereas xi_u=U(xi_z/J) is a canonical density. With
rho_J=U(1/J), normalized means in the respective coordinates satisfy

    mean_u(rho_J)=1, mean_u(xi_u)=mean_z(xi_z).

Let P_u=D_u^-1(I-mean_u). The scalar primitive transported from the old chart is

    B_rho g=P_u g-P_u(rho_J) mean_u(g),
    Q_rho g=B_rho g-mean_u(rho_J B_rho g),
    U(P_z xi_z)=Q_rho xi_u.

Indeed D_u Q_rho g=g-rho_J mean_u(g), and
mean_u(rho_J Q_rho g)=0. These derivative and weighted-mean conditions fix
the primitive uniquely. The unnormalized B_rho has the correct derivative
but generally the wrong constant. Thus

    w_u=U(delta Sigma)-U(c_old) Q_rho xi_u
                          -U(J alpha_old) D_u chi_u = U(w_z).

For the same force function, the J in alpha agrees with differentiating
F with respect to the transformed spatial gradient. No mean of xi, chi or
the physical charge is set pointwise to zero.

An exact omission control uses Phi=z+(1-cos z)/5, hence 4/5<=J<=6/5,
xi_z=2+cos z+sin(2z), and P_z xi_z=sin z-cos(2z)/2. The transported
primitive has coordinate mean 1/10 but weighted mean zero. B_rho subtracts
1/10; Q_rho restores it. Dropping this normalization changes w by
U(c_old)/10, with a nonconstant difference when c_old=1+cos z/9.
This is a chart diagnostic, not an admitted physical perturbation or the
actual prepared map. Time-dependent maps require additional drift terms.

## Quantitative initial reuse and its limit

The sealed strong-force V3 receipt gives a feedback endpoint below 0.002129
and all eight clock-H2 coefficients below 2.005 on actual compatible initial
data. The [adapted initial-chart estimate](RES001_RTAU_PLANAR_CURRENT_OPERATOR_V2_REPORT_2026-11-19.md)
has r=1/13000 and

    ||U||_(H2_old to H2_new)<=exp(3r)+(r/2)exp(7r)<1.0003.

Exact-rational checks of the stored binary endpoints and rational exponential
upper bounds therefore yield

    ||chi_new||H2 < 2.006 U8_old,

where U8_old is the SUM of the eight original registered input norms, with
the complete corrected coordinate transported as above. These are control
units and the inherited original input norm, not an unweighted new-chart
input norm or physical coupling. This is an equivalent fixed initial slice;
it proves no positive-time domain, generic mixed-modulus inverse, or admission
of arbitrary new data. Compatibility and original global charges remain owed
separately. No actual future operator neighborhood is certified.

With physical length restored, [D]=1, [psi]=d, [xi]=3-d, [F]=[rho]=[w]=4,
[p]=d+1, [b]=-2d and [Z]=d+2. The normal-form coefficients have
[alpha]=3-d and [c_old]=d+2; [P]=-1, so both corrections have dimension 4.
Dimensionless chart Jacobians and normalization constants supply no physical
length, acceleration scale or matching coefficient.

## Verification and next step

[Frozen contract](RES001_RTAU_DENSITY_CHART_BRIDGE_V1_SPEC_2026-11-25.md).
Primary dictionary/transport controls: 26/26, 526 pins;
[receipt](../../../Analysis/MasterTests/outputs/rtau_density_chart_bridge_v1_20261125/receipt.json)
SHA-256 `bf1e4f08845b5c4d0119c43519a8be532b4c4f48eabb04ea52671db99730b770`.
Separate Laurent/Legendre audit: 13/13, 528 pins;
[receipt](../../../Analysis/MasterTests/outputs/rtau_density_chart_bridge_audit_v1_20261125/receipt.json)
SHA-256 `ccc6c60efa12c243edb09f2c62d12c4e5781984835266dff1ef5ea9a60b2f384`.
Regulator cancellation: 11/11, 534 pins;
[V2 receipt](../../../Analysis/MasterTests/outputs/rtau_compensated_auxiliary_bridge_v2_20261125/receipt.json)
SHA-256 `595a90f06d45e9f14460268f37ec05d09edc246f1d7c3acfecc1c9ba55809020`.
All three replay byte-identically and preserve pinned bytes, sidecars and
source mtimes. The [failed cancellation V1](RES001_RTAU_COMPENSATED_AUXILIARY_BRIDGE_V1_FAILURE_2026-11-25.md)
is retained: a structural comparison rejected equivalent expanded/factored
polynomials. V2 tests their exact difference and a nonzero omission residual.
Local implementations are same-assistant checks, not independent peer review.

Next assemble the actual general-planar corrected other-action operator with
the transported normalization, constrain its joint range and bound its
inverse on a justified coefficient domain. Reuse the initial estimate; do
not restart the initial feedback calculation or claim the total-I operator
has already supplied the w inverse. Then complete the requested full
ordinary/quartic pairing and reverse block. Moving domain, full H1 nonlinear
continuation, physical interactions/window and matching remain OPEN.
MAT-001 BLOCKED; K_Q NOT_DERIVED; V NOT_COMPUTED; G1-G6 INCOMPLETE.
HYP-T3-CEL-01 remains separately Open and supplied no input.
