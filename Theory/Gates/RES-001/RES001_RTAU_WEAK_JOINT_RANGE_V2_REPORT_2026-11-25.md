# A09.2 weak auxiliary solve and joint compatible range

25 November 2026. Weak periodic reconstruction and conditional feedback
estimate COMPLETE_SCOPED. Actual evolving inverse/domain OPEN.
R-tau UNADOPTED; review DEFERRED; Rule9_cleared=false;
physics_pass=false; gate_effect=NONE.

## Result

The metric trace need only be in L2 to reconstruct the clock gradient in L2
through the auxiliary constraint. Keeping its divergence form avoids imposing
an extra derivative on the trace. The flux integration constant is essential.
This controls the order of the corrected clock feedback; it is not proof
of an admitted background or arbitrary-source solvability.

The proof uses the [density/chart bridge](RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md)
and [joint-system definitions](RES001_RTAU_JOINT_LIFT_V1_REPORT_2026-11-25.md).
The fixed spatial chart and coefficients are retained throughout; no repeated
projection of physical evolution is performed.

## Flux reconstruction, including its range

Use normalized 2*pi coordinate means and D=d/dz. Set

    v=sqrt(det h), a=v h^{zz}, L=Delta_h psi,
    b_aux=(v/c) Dpsi,
    C f=v^-1 D(b_aux f)-L f.

The trace direction is delta G=G f, with mixed/longitudinal data retained
as separate sources. For C f+Delta_h chi=r_aux, define

    g=v r_aux+v L f.

Then the exact periodic equation is

    D(a Dchi)=g-D(b_aux f),  mean(g)=0.

The displayed mean is necessary. For a,v bounded positive, smooth
coefficients and f,r_aux in L2, its compatible solution is

    r=-b_aux f+P g,
    k_flux=-mean(a^-1 r)/mean(a^-1),
    Dchi=a^-1(r+k_flux),
    chi=P(Dchi)-mean(w_clock P(Dchi))/mean(w_clock)+chi_mean,

where P=D^-1(I-mean), w_clock is the declared positive normalization weight
and mean(w_clock chi)/mean(w_clock)=chi_mean. The derivative equation holds
in distributions. No pointwise derivative of f is required. If the trace is
subsequently H1 and the coefficients/source have the corresponding regularity,
the same equation supplies the usual additional clock regularity; it is not
assumed at the weak step.

For an incompatible g, the same projected formula leaves flux residual
-mean(g). It is an explicitly extended diagnostic, not a solution of the
unprojected equation. Nonzero clock mean is retained independently.

## Sharp flux-normalization bound

For u=a^-1, define the operator

    T_a r=u r-u mean(u r)/mean(u).

It is self-adjoint, annihilates constants and is positive semidefinite:

    <r,T_a r>=mean(u |r|^2)-|mean(u r)|^2/mean(u)>=0.

Weighted Cauchy-Schwarz proves positivity. The subtracted rank-one form is
nonnegative, so T_a<=multiplication(u)<=a_min^-1 I as quadratic forms.
Thus ||T_a||_(L2 to L2)<=1/a_min. In particular

    ||Dchi||L2 <= [||b_aux||infinity+||v L||infinity]/a_min * ||f||L2
                  + ||v r_aux||L2/a_min.

The bound assumes a>=a_min>0. On the normalized circle ||P||L2<=1; restoring
a different physical circumference restores its Poincare factor. Positivity
of this spatial normalization is not positivity of the physical kinetic form.

## Corrected current feedback and conditional inverse criterion

When the ordinary Legendre reconstruction makes the local compensated
clock column vanish, the corrected clock operator is

    S_w chi=-alpha Dchi-r_e dot P_A,Omega P_rho(e_z pi_psi Dchi),
    r_e=Rvel_e/(Nv), alpha=-(p F_ps+F_s).

The total force momentum pi_psi remains in the momentum constraint. P_rho
uses the transported longitudinal residual profile from the current owner;
it is not replaced by a constant profile. With A=B^-T, Nbar=mean(Omega A),

    C_PA=||A||infinity*(1+||Nbar^-1||*||Omega||infinity*||A||infinity),
    B_clock=||alpha||infinity
            +||r_e||infinity*C_PA*(1+||P rho||L2)*||pi_psi||infinity,

one has ||S_w chi||L2<=B_clock ||Dchi||L2. This is conditional on the actual
coefficient hypotheses and the stated local clock cancellation; a toy block
does not establish those physical coefficients. The corresponding feedback
is bounded on L2 trace data by

    F_bound=B_clock*(||b_aux||infinity+||v L||infinity)/a_min.

For an independently justified, consistently projected trace inverse of norm
G, q=G*F_bound<1 gives the standard Neumann bound G/(1-q). An a priori
estimate on compatible data gives the corresponding a priori absorption and
homogeneous uniqueness. It does not alone prove surjectivity or existence
for arbitrary sources. The zero-mode trace block must be controlled by the
actual trace inverse, not inferred from its elliptic principal coefficient.

Besides mean(g)=0, the full momentum problem retains the current owner's
longitudinal condition mean(s_trace f+pi_psi Dchi+other sources)=0, transverse
compatibilities, prescribed weighted momentum means and independent I/U1
charge tangents. These conditions can restrict the data even when the
projected equations have a unique solution. Clock normalization is not a
replacement for physical charge compatibility.

## Controls and limits

The exact variable-coefficient fixture has

    a=v=1/(2+cos z/7), c=1, m=0,
    psi=-2 cos z-cos(2z)/28,
    b_aux=sin z, v L=cos z,
    f=1+sin z/3+cos(2z)/5.

It has nonzero trace mean and gives k_flux=1/6. Omitting the constant leaves
mean(Dchi)=-1/3. Normalizing with w_clock=1+cos z/9 adds 1/45 to the
coordinate-mean-zero primitive. The incompatible trace 1+cos z/3 instead
has mean(g)=1/6 and leaves flux defect -1/6. This metric/clock fixture is
off-shell, not a full R-tau solution or physical perturbation.

The primary executable also checks the exact weighted-variance identity,
rank term and noncommuting block ordering. A separate audit uses exact
positive-semidefinite matrix minors and independently integrated real
trigonometric expressions. It is a same-assistant local audit, not external
review or an independent full-action implementation.

[Contract](RES001_RTAU_WEAK_JOINT_RANGE_V1_SPEC_2026-11-25.md).
Primary V2: 21/21 checks, 542 pinned sources;
[receipt](../../../Analysis/MasterTests/outputs/rtau_weak_joint_range_v2_20261125/receipt.json).
Separate audit V2: 10/10, 544 pins;
[receipt](../../../Analysis/MasterTests/outputs/rtau_weak_joint_range_audit_v2_20261125/receipt.json).
Both replay byte-identically and preserve pinned sources, sidecars and mtimes.
[Failed V1](RES001_RTAU_PLANAR_FOLLOWTHROUGH_V1_FAILURES_2026-11-25.md) is retained;
V2 changes structural matrix equality to an exact cancelled-residual test.

Next evaluate the actual initial coefficients and compatible-range absorption
margin, and control a justified evolving coefficient domain. Full ordinary
lift, both reduced cross blocks, nonlinear continuation, physical interactions
and matching remain OPEN. MAT-001 BLOCKED; K_Q NOT_DERIVED; V NOT_COMPUTED;
G1-G6 INCOMPLETE. HYP-T3-CEL-01 remains separately Open and unused.
