# A09.2 actual initial weak-feedback margin

25 November 2026. Initial compatible-range absorption and homogeneous
uniqueness component COMPLETE_SCOPED. Existence for arbitrary sources,
physical admission and an evolving inverse/domain remain OPEN.
R-tau UNADOPTED; review DEFERRED; Rule9_cleared=false;
physics_pass=false; gate_effect=NONE.

## Result

On the prepared initial data and certified root box, the remaining corrected
clock/metric feedback has the conservative dimensionless absorption bound

    q < 0.002156 < 1.

This closes an initial a priori estimate using the actual coefficients and
the already validated corrected trace reconstruction. It also establishes
uniqueness for homogeneous compatible data in this linear chart, after its
clock mean and retained free/global data are specified. It is not a physical
coupling strength, growth rate, likelihood or precision prediction. No future
coefficient interval, arbitrary-source admission, healthy physical kinetic
form or GR recovery follows from a small initial number.

## Inputs and preserved scope

Use the [actual other-sector operator](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md),
[weak flux bound](RES001_RTAU_WEAK_JOINT_RANGE_V2_REPORT_2026-11-25.md) and
[corrected chart dictionary](RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md).
The unchanged prepared initial fields have

    r=1/13000, eps=1/1000,
    a_old=exp(eps cos z/13),
    psi=eps(cos z/29+cos(2z)/31),
    s1=eps(1/29+2/31), s2=eps(1/29+4/31).

The full certified initial H, omega and C2 shift uncertainty are retained.
Needed coefficients depend only on zeroth state jets and first metric
gradients; an unused third shift jet is not fixed as a physical assumption.
The positive force-norm branch is taken from its sealed whole-domain owner.
Its nonzero norm-cubed term remains in the total force momentum.

The earlier corrected strong-lift V4 supplies G0<2.614652701 for the trace
per unit compensated-density L2 forcing with the other independent input
norms zero. This is the corrected Sigma chart, not a held earlier lift.
The existing normal-form V2 supplies ||alpha_old||<0.000027942.
The free input norm and projected/range convention remain those of these
owners; no new ensemble or target coefficient is selected.

## Actual coefficient and chart bounds

Direct interval evaluation over the whole circle and root box gives

    R_old=||RV_e/(N v)||infinity <1.740680258,
    Pi_old=||pi_psi||infinity <0.600218963.

Here the first norm bounds the three eliminated metric-momentum coefficients
in Euclidean norm, and the second is the TOTAL force canonical momentum.
The force derivative is evaluated from the full frame/metric-dependent force
with its certified positive Y enclosure. It is not replaced by a clock-only
quadratic expression. These constants are in the registered control units.

For the fixed adapted initial chart, let Abar=mean(a_old), J=a_old/Abar,
G_metric=a_old^2 I2, c=Abar^2, and Omega=diag(1/J,1/J,1/J^2).
Then J lies between exp(-2r) and exp(2r). With the transported residual
rho_J=1/J one obtains the following conservative bounds:

    ||A||<=exp(2r), ||Omega||<=exp(4r),
    ||mean(Omega A)^-1||<=2 exp(4r),
    C_PA<=exp(2r)[1+2 exp(10r)],
    1+||P rho_J||L2<=exp(2r).

These follow from the positive diagonal initial A and its weighted means;
they are not asserted for arbitrary future mixed-modulus metrics. The
momentum density and metric source rates transform as

    ||pi_new||<=exp(2r) Pi_old,
    ||r_e,new||<=exp(2r) R_old,
    ||alpha_new||<=exp(2r)||alpha_old||.

The trace L2 inverse estimate transports with at most exp(2r), so G_bound=
exp(2r)G0. Weighted primitive normalization and old independent means are
retained. The lapse/volume factors are included in r_e.

For the weak auxiliary solve in that chart,

    a_aux=a_old^2/Abar, b_aux=a_old D_old psi,
    1/a_aux,min<=exp(3r),
    ||v_new Delta psi||<=exp(3r)(s2+r s1).

Consequently

    D_bound=exp(4r)s1+exp(6r)(s2+r s1),
    B_bound=exp(2r)||alpha_old||
              +exp(6r)R_old C_PA Pi_old,
    q=G_bound B_bound D_bound.

All bounds use the full normalized circle, including constant modes. They
give D_bound<0.000262628, B_bound<3.137934253, G_bound<2.615054986,
and q<0.002156. Exact-rational binary-endpoint and exponential-tail arithmetic
is used for the certificate; the decimal bounds here are rounded outward.

## Absorption, uniqueness and what is still missing

For an actually compatible reconstructed solution, separate the clock solve
into its trace-dependent part and prescribed-source part. The trace estimate
then absorbs the remaining feedback:

    ||f||L2 <= G_bound ||r_external||L2
                 +q ||f||L2 + G_bound ||clock_external||L2,
    ||f||L2 <= 2.621[||r_external||L2+||clock_external||L2].

The bound 2.621 encloses G_bound/(1-q). The external terms have their
assembled corrected-source meaning; this is not a new all-data physical norm
or a replacement for the original free-configuration/momentum estimates.
For homogeneous compatible inputs the estimate forces f=0, then Dchi=0.
The prescribed clock mean removes the remaining constant; the retained
momentum means and free variables fix their respective homogeneous partners.

An a priori estimate on the compatible range is not a proof that arbitrary
data have a solution in that range. A Neumann construction requires a
consistently extended projected trace inverse and source maps; the physical
auxiliary, longitudinal/transverse momentum and I/U1 charge conditions still
must be imposed afterward. This package does not claim new surjectivity,
physical background admission or a finite-time domain from the earlier
compatible-range receipt. The initial small margin is useful input for
that continuation problem; actual coefficient/range persistence is still owed.

## Verification and next action

[Contract](RES001_RTAU_INITIAL_WEAK_FEEDBACK_V1_SPEC_2026-11-25.md).
Primary: 9/9 checks, 545 pinned sources;
[receipt](../../../Analysis/MasterTests/outputs/rtau_initial_weak_feedback_v1_20261125/receipt.json).
Independent arithmetic control: 11/11, 547 pins;
[receipt](../../../Analysis/MasterTests/outputs/rtau_initial_weak_feedback_audit_v1_20261125/receipt.json).
The audit decodes endpoints independently and uses the coarser rational
exp(x)<=1/(1-x) bound. It still obtains q<1. This is an arithmetic audit,
not an independent full-action implementation or external scientific review.
Immutable replay and preservation checks are required for delivery.

Next construct the consistently projected corrected joint solve with all
range residuals exported, then admit its physical data and control actual
coefficient/range drift. Proceed to the full ordinary/quartic cross pairing
only with its legitimate ordinary lift. Moving-domain/H1 nonlinear
continuation, both cross blocks, interactions/window, GR and matching remain
OPEN. MAT-001 BLOCKED; K_Q NOT_DERIVED; V NOT_COMPUTED; G1-G6 INCOMPLETE.
HYP-T3-CEL-01 remains separately Open and supplied no input.
