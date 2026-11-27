# A09.2 constrained density symplectic pair on the prepared slice

27 November 2026. The named two-plane, original partner residuals and
root-uniform nonzero symplectic pairing are COMPLETE_SCOPED in the
fixed-charge initial chart. The general ordinary-to-quartic pairing,
kinetic signatures, physical complement estimates and evolution remain
OPEN. R-tau UNADOPTED; G1-G6 INCOMPLETE; MAT-001 BLOCKED;
K_Q NOT_DERIVED; V NOT_COMPUTED. Review DEFERRED; Rule9_cleared=false;
physics_pass=false; gate_effect=NONE.

## Independent constrained partner

The [frozen specification](RES001_RTAU_DENSITY_SYMPLECTIC_PAIR_V1_SPEC_2026-11-27.md)
starts from the [compatible odd source](RES001_RTAU_DENSITY_RESIDUAL_MATRIX_V1_REPORT_2026-11-27.md)
w_star = c3 sin(3z)+c4 sin(4z) with c3^2+c4^2=2 at the same actual
prepared root. Call its lifted tangent A. It has trace f_A, zero
transverse anisotropy and mixed/longitudinal metric variations, zero
free momenta and clock momentum variation, and a reconstructed clock
configuration and eliminated metric momenta.

For partner B set all configuration variations and all free canonical
momenta to zero except delta p_hxx=delta p_hyy=w_star/(2a). Write
P_B=delta p_hxx+delta p_hyy=w_star/a. Use the original coordinate,
mean and same action. Variation of the full canonical momentum equation
with the prepared metric and fixed frame fields gives

    D(a^2 delta p_hxz) = D(a^2 delta p_hyz) = 0,
    D(2a^2 delta p_hzz) - D(a^2) delta p_hzz = D(a^2) P_B.

The two transverse zero mean data give zero transverse metric momentum
variations. In the longitudinal equation set delta p_hzz=W/a. The
integrating factor leaves

    D W = a' P_B = lambda' w_star,
    W = -ell/2 sum_(n=3,4) c_n [sin((n-1)z)/(n-1) - sin((n+1)z)/(n+1)],
    ell=1/13000.

The harmonics n±1 are nonzero, so this is a periodic primitive of the
full original source, with no projection or mean defect. W and W/a are
odd, and delta p_hzz has the specified zero original mean. Omitting
this response gives a nonzero original longitudinal residual. The
auxiliary row vanishes with every configuration variation zero and
unchanged auxiliary primary momentum. The matter configuration and
momenta are unchanged, so the original U1 tangent vanishes.

At fixed configurations, lapse and spatial jets, the canonical
Legendre identity cancels the variation of the normal rates in
I = L - p dot RV - D B0. Allow the corresponding reconstructed shift
and velocities. The improvement B0 depends on the fixed metric,
frame, lapse and frame momenta in this variation. Its variation is zero.
The original current is therefore

    delta I_B = -[ (RV_hxx+RV_hyy)*w_star/2 + RV_hzz*W ]/a.

The diagonal normal rates are even under the actual prepared root's
reflection. This current is odd, giving zero original I mean. All six
original residuals of B vanish. At fixed configurations and clock
momentum the force energy and auxiliary compensation variations vanish,
so the corrected density input for B is w_B=delta I_B/M. This input is
computed from the constrained canonical tangent. The coupled inverse
therefore recovers f_B=0 with the stated free trace momentum P_B.

## Nonzero symplectic two-plane

Use the full weak two-form of the
[charge frame](RES001_R4C1_RTAU_SYMPLECTIC_CHARGE_FRAME_V1_REPORT_2026-11-01.md)
with convention Omega=dq wedge dp and normalized original coordinate
mean. The trace slots are the only surviving pair terms. B has zero
configuration variation and neither tangent has harmonic metric
variation. The harmonic momenta need not be deleted or set to zero
to establish their pair contribution is zero. The clock and auxiliary
momentum variations are zero, as are the free matter/frame momenta.
The anisotropy and tensor-cross configurations are zero. The clock and
auxiliary constraints and the independently reconstructed momenta are
retained as parts of the respective tangent lifts.

The original canonical hxx and hyy terms give exactly the same result
as the reduced trace slot:

    omega = Omega(A,B) = mean(a^2 f_A P_B) = mean(a f_A w_star).

The four-column matrix supplies exact rational frozen trial
polynomials T3,T4. For T=c3*T3+c4*T4 the certified correlated error
is ||f_A-T||H1<0.00126 for the full allowed ratio. The Gram pairing
mean(T*w_star) is the quadratic form of the symmetric part of the
sin(3z),sin(4z) coefficients of T3,T4, with c3^2+c4^2=2 and
mean(sin(nz)^2)=1/2. Gershgorin bounds and the independent rational
principal-minor check both give the strict enclosure

    0.0573 < Omega(A,B) < 0.1007.

The bound includes ||T||L2<0.116 and the error in the actual a weight:
||a-1||infinity<1/12999. These are registered control-unit values at the
same fixed slice. No new dimensionful normalization or coupling is
introduced. A, B/omega is a unit symplectic pair in this convention.
For an allowed tangent X, the projection onto this specific two-plane
is [Omega(X,B) A - Omega(X,A) B]/omega. This is a fixed-slice pairing
identity and is not a projection prescription for physical evolution.

## Charge representatives and remaining work

Both tangents have zero variation of the original frame's phase
and origin witnesses because their charged matter configurations
are unchanged. The volume variation of A integrates an odd trace
against even a^3, and that of B is identically zero. The actual
volume, phase and origin response matrix stays nonsingular by its
inherited root-uniform determinant bound. These two representatives
therefore lie in its linear complement. Both tangents annihilate
dI and dQ, so adding either characteristic charge direction to
either representative cannot change the pairing. A nonzero pairing
excludes a null class for this two-plane after the stated spatial
and fixed-charge reductions. Retain X_H0=-X_I as physical clock flow
in the Cauchy problem, exactly as the charge-frame owner requires.

The next calculation uses this pair as a constrained initial control
for the [ordinary-to-quartic pairing](RES001_RTAU_ORDINARY_QUARTIC_PAIRING_V1_CONTRACT_2026-11-24.md).
It still needs a separately justified fast test lift, direct action and
Ward/Schur comparison, and the applicable drift on the declared domain.
An initially nondegenerate two-plane does not establish that the
Hamiltonian preserves that two-plane or that the full physical form
has a bounded strong inverse.

## Evidence

- [V2 calculation](../../../Analysis/MasterTests/rtau_density_symplectic_pair_v2.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_density_symplectic_pair_v2_20261127/receipt.json),
  18/18 checks, 589 pins, byte-identical replay.
- [V2 separate Fourier and rational audit](../../../Analysis/MasterTests/audit_rtau_density_symplectic_pair_v2.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_density_symplectic_pair_audit_v2_20261127/receipt.json),
  13/13 checks, 591 pins, byte-identical replay.
- [Preserved V1 attempt](../../../Analysis/MasterTests/outputs/rtau_density_symplectic_pair_v1_20261127/receipt.json)
  failed two exact equality controls because simplification alone left
  equivalent trigonometric forms unreduced. V2 applies exact trig
  expansion before the equality checks. The separate audit uses
  Laurent modes and the original integrating factor.

The paired result inherits the prepared action and root, longitudinal
range, corrected density, odd source, spatial gauge and charge-frame
dependencies. Local checks do not clear Rule 9.
