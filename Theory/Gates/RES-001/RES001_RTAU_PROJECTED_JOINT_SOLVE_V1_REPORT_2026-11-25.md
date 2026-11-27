# A09.2 constructive initial projected joint solve and residual map

25 November 2026. Initial projected existence/uniqueness and explicit
constraint/charge residual construction COMPLETE_SCOPED. A source-specific
validated numerical field, full physical admission and evolving domain OPEN.
R-tau UNADOPTED; review DEFERRED; Rule9_cleared=false;
physics_pass=false; gate_effect=NONE.

## Result and precise advance

The corrected initial trace/clock system now has a convergent construction
on the complete projected source space, not just an a priori bound on
already compatible solutions. The base trace inverse is bounded H^-1 to
H1, including its negative, nonzero mean block. The joint iteration has
q<0.002181<1 in H1 and an inverse bound below 2.652 in the stated assembled
weak-source norm. Clock H2 and canonical configuration H1/momentum L2
regularity follow in this fixed smooth-coefficient initial chart.

Six explicit residual rows determine whether a projected reconstruction
satisfies the original auxiliary/momentum and I/U1 charge rows. Rejected
data are not admitted by ignoring those rows. An off-auxiliary correction
is included so the exported total-I charge is the original charge even for
rejected projected data. A nonzero global-U1 symmetry tangent is checked;
it is not presented as a new propagating physical mode.

The construction is uniform under the registered initial coefficient
enclosures. The executable certifies the operator bounds, implements the
all-mode reference multipliers and Neumann/error controllers, and checks
exact range components. It does not yet supply a validated actual-coefficient
field/operator oracle for a source-specific non-symmetry numerical run.
Finite matrix and Laurent fixtures test the formulas; they are not the
prepared physical background or an evolution simulation.

## Global projected base inverse

Use exactly the inherited original-coordinate periodic momentum extension,
then transport it with the weighted means and residual profile already owned
by the [current operator](RES001_RTAU_PLANAR_CURRENT_OPERATOR_V2_REPORT_2026-11-19.md).
The corrected V4 operator with its outer measure retained is

    Lbar_Sigma=M L_Sigma=L_reference+E,
    L_reference=-D^2+(17/16)P0-(4951/8400)mean,
    ||L_reference^-1||_(H^-1 to H1)=8400/4951.

For every nonzero integer n, (1+n^2)/(n^2+17/16)<=1. The mean inverse is
-8400/4951 and remains part of the solve. No Fourier cutoff or parity
restriction is introduced. The base perturbation is bounded by the sealed
weak-current error plus the actual corrected coefficient differences:

    E_global=weak_error+max_all_cells|c0+8/25|+max_all_cells|c1|,
    weak_error<0.151646125,
    mass_error<0.051152526, gradient_error<0.008325839,
    E_global<0.211124490,
    k_base=(8400/4951)E_global<0.358199498<1,
    ||Lbar_Sigma^-1||_(H^-1 to H1)<2.643542560.

Each maximum is taken separately over all sixteen cells with full root
uncertainty. Their union covers the whole circle, checked against an exact
Machin enclosure of pi. This is a conservative global operator envelope.
The earlier compatible-data bound is preserved, but its smaller constant is
not substituted for this newly established projected weak-space estimate.
The larger numerical bound reflects the broader construction and norm.

The [corrected reconstruction owner](RES001_RTAU_SIGMA_RECONSTRUCTION_REPAIR_V1_REPORT_2026-11-04.md)
and [weak graph owner](RES001_RTAU_WEAK_GRAPH_V1_REPORT_2026-11-03.md) provide
the action coefficient identities and full nonlocal weak-current error.
No held rho/Sigma interpretation or old dependent bound is restored.

## Measure and fixed-chart transport

In the original prepared chart, M=N a_old^3, r=1/13000,
psi0=eps(1/29+1/31), s1=eps(1/29+2/31), eps=1/1000, beta=2/5.
Multiplication by M on H^-1 is bounded by

    M_mult<=exp(3r+beta psi0)[1+3r+beta s1].

For the fixed adapted chart J=a_old/Abar, scalar U obeys ||U||H1<=exp(r).
The dual scalar pullback requires its Jacobian:

    <U^-1 g,phi>_old=<g,U(phi/J)>_new,
    ||U^-1||_(H^-1_new to H^-1_old)<=exp(3r)(1+r).

Consequently a sufficient normalized projected trace inverse bound is

    G_weak<=exp(4r)(1+r) M_mult ||Lbar_Sigma^-1|| <2.645955656.

This is the actual weak-space bound used here. It is not the earlier
L2-compatible-data gain. Mean weights, scalar-versus-density transforms and
the fixed chart are retained; no time-dependent pullback has been certified.

## Joint Banach construction and controlled errors

Reuse the [actual other-action operator](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md)
and [weak auxiliary flux construction](RES001_RTAU_WEAK_JOINT_RANGE_V2_REPORT_2026-11-25.md).
Write the projected clock derivative as

    Dchi=K_f f+k_external,
    ||K_f f||L2<=D_bound ||f||L2, D_bound<0.000262628,
    S_w chi=F_clock(Dchi), ||F_clock||<=B_bound<3.137934253.

The corrected trace equation is L_Sigma f+F_clock(Dchi)=r_w. On H1 set

    Phi(f)=G_Sigma[r_w-F_clock(k_external)-F_clock(K_f f)].

All free configurations/momenta, retained means, auxiliary source and
correctly normalized primitive terms are in r_w and k_external. The bounded
embeddings H1 to L2 to H^-1 give

    ||Phi(f)-Phi(g)||H1 <= q ||f-g||H1,
    q=G_weak B_bound D_bound<0.002180553<1,
    ||joint trace inverse||<G_weak/(1-q)<2.651737909<2.652.

The base Neumann series is
sum_j(-L_reference^-1 E)^j L_reference^-1. The outer static iteration
f_0=0, f_(n+1)=Phi(f_n) converges for every assembled projected source
r_w in H^-1 and r_aux in L2. Iteration is a static constraint reconstruction,
not repeated projection of time evolution. It retains the clock mean as an
independent prescribed datum because F_clock depends only on Dchi.

The tail after n terms is at most q^n/(1-q)*||Phi(0)||H1. If evaluation
at step j has certified error delta_j, add
sum_(j=0)^(n-1) q^(n-1-j) delta_j. The same rule applies to the inner base
series with k_base. In the unit-first-term norm convention, 28 base terms
and 5 outer terms each bound their respective exact-oracle tail factor by
1e-12. These are relative norm factors, not field accuracy for an unevaluated
physical source. Inner numerical errors must enter the outer error budget.

Regularity is compatible with the original source spaces: smooth fixed
coefficients, free configurations H1, free momenta L2, corrected density L2,
auxiliary observable L2 and finite global data give an assembled H^-1 trace
source. Once f is H1, the auxiliary equation gives

    ||D^2chi||L2 <= a_min^-1[||v r_aux||L2
       +||b_aux||infinity ||Df||L2
       +(||Db_aux||infinity+||v Delta psi||infinity)||f||L2
       +||Da||infinity ||Dchi||L2].

Thus chi is H2 after its declared mean normalization. The weighted momentum
reconstruction supplies eliminated momenta in L2, with their prescribed
means. This is an initial linear lift within the inherited gauge/ensemble;
it is not nonlinear or dynamical physical admission.

## Original local and charge residuals

Set g_aux=v(r_aux+Delta psi*f) and R_aux=mean(g_aux). The original local
auxiliary row evaluated on the projected solution is -R_aux/v.
For the momentum tangent let g_m=delta j+delta C and k_known=
delta B^T e_background+delta ell. Reconstruct

    v_m=P g_m-e_z P(rho_J)mean(g_m,z)-k_known,
    k_m=mean(Omega A)^-1[eta-mean(Omega A v_m)],
    delta e=A(v_m+k_m).

The weighted momentum mean is exactly eta. The ORIGINAL local momentum
defect is

    -(mean(g_m,x),mean(g_m,y),rho_J mean(g_m,z)).

All three mean residuals are exported. Replacing rho_J by 1 changes the
off-range defect and is rejected. The clock mean is normalized explicitly;
the auxiliary primary momentum tangent is zero by the source-chart definition.

There is a further off-auxiliary chart distinction. Let w_o denote the
other-sector extension solved above, and w_comp the physical compensated
input. On an auxiliary-constrained background their tangents obey

    w_comp=w_o+b Z D_aux, D_aux=-R_aux/v.

Let I_base be the [physical-density dictionary](RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md)
evaluated with w_o. The actual original total-current variation is

    delta I_original=I_base-b N Z R_aux.

This follows by differentiating I_reg+b M Z^2/2=b M Z(Z+Delta psi).
The extra term vanishes on the auxiliary range but is retained for rejected
projected inputs. The final two charge residuals are

    R_I=mean(delta I_original)-delta Q_I,
    R_U1=mean(u delta p_v-v delta p_u+p_v delta u-p_u delta v)-delta Q_U1.

The full six-row vector is R=(R_aux, mean(g_m,x), mean(g_m,y),
mean(g_m,z), R_I, R_U1). A projected solution satisfies THESE original
linear constraints and charge tangents if and only if R=0, with its already
specified gauge, primary and mean conditions. Checking R does not certify
the remaining action equations, physical kinetic signature or on-shell
background. No prescribed input is silently changed to force a pass.

For homogeneous fixed-charge targets these are bounded linear functionals
of the projected source chart. Its admissible row kernel is closed and has
codimension at most six; no rank-six assumption is made. On the infinite-
dimensional declared free-function space that kernel is infinite-dimensional.
This is a statement about linear constraint/charge compatibility. It does
not identify healthy propagating modes, complete a gauge quotient or establish
nonlinear admission around a solved spacetime background.

## Executable controls and remaining work

[Frozen contract](RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_SPEC_2026-11-25.md).
Global operator/tail certificate: 15/15, 554 pins;
[receipt](../../../Analysis/MasterTests/outputs/rtau_projected_joint_solve_v1_20261125/receipt.json).
Explicit range controls: 22/22, 557 pins;
[receipt](../../../Analysis/MasterTests/outputs/rtau_projected_range_v1_20261125/receipt.json).
Off-range original-charge identity: 8/8, 560 pins;
[receipt](../../../Analysis/MasterTests/outputs/rtau_offrange_charge_v1_20261125/receipt.json).
Separate global endpoint/range audit: 12/12, 563 pins;
[receipt](../../../Analysis/MasterTests/outputs/rtau_projected_joint_audit_v2_20261125/receipt.json).
All four replay byte-identically, preserving input bytes, sidecars and source
mtimes. The audit uses independently decoded endpoints and a different coarse
exponential bound; it is not an independent full-action implementation or
external scientific review.

Controls retain nonzero momentum means and expose incompatible residuals
(1/6,1/11,-1/13,1/17,1/14,1). A separate off-range charge control gives
-5/66 despite zero projected charge. The global U1 tangent
delta(u,v,p_u,p_v)=(-v,u,-p_v,p_u) is nonzero and preserves matter invariants,
the momentum source and U1 charge. This unquotiented symmetry control is not
a newly established physical degree of freedom. No source-specific numerical
field for the actual non-symmetry physical datum is claimed by these fixtures.

Next implement the validated actual-coefficient field/operator oracle and
evaluate the reconstructed original rows for a specified non-symmetry initial
datum, then use a legitimately admitted ordinary lift in the cross-pairing
calculation. Actual coefficient/range drift, full on-shell/nonlinear domain,
both full cross blocks, interactions/window, GR and matching remain OPEN.
MAT-001 BLOCKED; K_Q NOT_DERIVED; V NOT_COMPUTED; G1-G6 INCOMPLETE.
HYP-T3-CEL-01 remains separately Open and supplied no input.
