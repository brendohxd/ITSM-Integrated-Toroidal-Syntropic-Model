# A09.2 actual general-planar compensated operator

25 November 2026. General operator/clock-column component COMPLETE_SCOPED.
Physical admission and evolving joint inverse OPEN. R-tau UNADOPTED;
review DEFERRED; Rule9_cleared=false; physics_pass=false; gate_effect=NONE.

## Result and relation to the preceding bridge

The normalized other-sector canonical density Sigma has no local clock
configuration column after the ordinary Legendre reconstruction. This follows
from the actual action's lapse/velocity structure, not an assumed frozen lapse.
The general-planar trace operator and remaining nonlocal clock feedback are
now explicit. Direct raw variations at two nonconformal mixed-modulus controls
agree with the canonical arrays, including clock, trace and ordinary sources.

This closes the local-coefficient dependency left by the
[density/chart bridge](RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md).
It does not delete the force sector or regulator from the physical action.
The other expression is the previously defined exact compensated sector,
retaining ADM gravity, frame, alignment, canonical matter and potentials.
The full force momentum remains in the original momentum constraint.

## Structural proof of the zero local clock column

For the ordinary rates write u=(RV+B N_z)/N, where B has the actual frame
components gamma h^{iz}; metric/matter components and their slot factors are
included in the rate definition. The other action has the form

    L_other=N[F(q,d,u)+G(q,d)]-N_z K(q,d),
    p_i=partial F/partial u_i,
    B0=N[p dot B-K].

F here includes the volume. It has no direct psi, Dpsi or psi_t argument.
On a locally invertible ordinary Legendre branch, u=u(q,d,p) is independent
of N and N_z at fixed canonical data. Thus, putting Bbar=p dot B-K,

    I_other=L_other-p dot RV-D B0
           =N[F-p dot u+G-D Bbar],
    Sigma=I_other/(N sqrt(h)).

The N_z Bbar terms cancel exactly, and N cancels in Sigma. Consequently its
local canonical psi and spatial-clock-derivative columns vanish. This uses
the full improvement; without it the cancellation fails. It assumes local
ordinary Legendre invertibility, not positive kinetic energy or physical
background admission. The force scalar's canonical momentum is zero only
in this other-sector Legendre expression; it is retained in the total state.

## Actual coefficient arrays

Use the [current owner's](RES001_RTAU_PLANAR_CURRENT_OPERATOR_V2_REPORT_2026-11-19.md)
q=(metric6,frame3,u,v,r,psi,Z), S and T_S conventions. In the other expression
set p_o,psi=p_o,Z=0, use all twelve ordinary momenta, and retain

    F0=N gamma h^{iz} p_Vi-N MP2 curvature_flux/2,
    M=N sqrt(h), I_other=L_other-p_o dot(qdot-Lie_S q)-D F0.

With canonical F0 partials holding p independent, define

    A0_i=[L_other,qi+(T_S^T p_o)_i-D(F0,qi)]/M
           -Sigma partial_qi log M,
    A1_i=[L_other,di+S^z p_o,i-F0,qi-D(F0,di)]/M,
    A2_i=-F0,di/M,
    P0_i=[-RV_i-D(F0,pi)]/M,
    P1_i=-F0,pi/M.

P0/P1 refer to the twelve ordinary canonical momentum slots. The force and
auxiliary momenta are not inserted as independent other-sector velocities.
These arrays give the full local variation delta Sigma. A0_psi=A1_psi=
A2_psi=0; the auxiliary column is absent. The measure derivative is retained
in A0. In particular log-M metric off-diagonal factors are not halved.

For the general planar gauge h=[[G+mm^T/c,m],[m^T,c]], Dm=Dc=0, let
tau=(Gxx,Gxy,0,Gyy,0,0,0,...). The local trace coefficients are

    a2=A2 dot tau=-MP2/2*[2/c+(m^T G^-1 m)/c^2],
    a1=A1 dot tau+2 A2 dot Dtau,
    a0=A0 dot tau+A1 dot Dtau+A2 dot D^2tau.

The strictly negative principal coefficient gives trace ellipticity in this
constraint equation. It is not a characteristic speed or ghost verdict;
the constant trace mode and lower-order spectrum still need an actual inverse.

## Momentum reduction and corrected clock source

Retain the current owner's weighted P_A,Omega, trace map T, prescribed mean
data, and transported longitudinal primitive P_rho. With r_e=RV_e/M,

    L_Sigma f=a2 D^2 f+a1 Df+a0 f-r_e dot T f,
    S_Sigma chi=-r_e dot P_A,Omega P_rho(e_z pi_psi Dchi).

All free metric/frame/matter, momentum and modulus sources use the displayed
arrays and the full momentum reconstruction. Their means are source data,
not silently zero. For w=delta Sigma-T_xi-alpha Dchi, the corrected clock
operator is

    S_w chi=S_Sigma chi-alpha Dchi.

T_xi retains the weighted primitive normalization established by the preceding
bridge. The derivative of chi in the total momentum source survives even
though the local clock column vanishes. Longitudinal/transverse compatibility,
clock mean and I/U1 charge tangents are not supplied by the projected solve.

## Actual-action verification

The new helper makes isolated in-memory copies of the other-sector body and
density, preserving the parent engine and every original source byte. It
removes exactly the named force/regulator expressions and their unused force
norm calculation; no action coefficient is changed. The weak curvature and
all other physical sectors remain. Raw and clock-pulled lapse expressions
are evaluated separately.

Two positive mixed-modulus local metrics use
G=[[2+3t^2,3t],[3t,3]], with nonzero spatial t jets. Fixture A has
m=(1/7,-1/9), c=3/2; B has m=(-1/11,1/13), c=5/4. det G=6 and c>0
establish metric positivity. These are off-shell jets. Each twelve-rate
temporal Hessian inverse is validated by an interval Neumann residual below
6.5e-49. Canonical momentum reconstruction, raw lapse-gradient improvement,
general principal coefficient and clock/auxiliary columns are checked.
Direct clock, trace and arbitrary ordinary canonical variations agree with
the assembled normalized operator to enclosures below 3e-48.

[Contract](RES001_RTAU_OTHER_PLANAR_OPERATOR_V1_SPEC_2026-11-25.md).
Main V2: 34/34 checks, 541 pinned sources;
[receipt](../../../Analysis/MasterTests/outputs/rtau_other_planar_operator_v2_20261125/receipt.json).
Separate analytic audit: 9/9, 543 pins;
[receipt](../../../Analysis/MasterTests/outputs/rtau_other_planar_operator_audit_v1_20261125/receipt.json).
The audit independently checks general-metric curvature contraction and an
explicit regular indefinite Legendre example, and inspects the actual-action
receipt. It is not a second full-action implementation or external review.
Immutable replay is required for delivery. The [failed V1 arithmetic-context
attempt](RES001_RTAU_PLANAR_FOLLOWTHROUGH_V1_FAILURES_2026-11-25.md) is retained.

Next apply the weak flux solve and actual initial coefficient bounds, then
control the joint range and a justified evolving domain before assembling
the full ordinary/quartic cross blocks. MAT-001 BLOCKED; K_Q NOT_DERIVED;
V NOT_COMPUTED; G1-G6 INCOMPLETE. HYP-T3-CEL-01 stays separately Open.
