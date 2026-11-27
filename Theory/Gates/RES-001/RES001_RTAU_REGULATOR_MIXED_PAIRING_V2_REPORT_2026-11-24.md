# General-planar regulator mixed pairing: a checked dependency

24 November 2026. Conditional raw-action component COMPLETE_SCOPED.
The full ordinary-to-quartic contract remains OPEN. R-tau UNADOPTED;
review DEFERRED; Rule9_cleared=false; physics_pass=false; gate_effect=NONE.

## What was checked

For the same lapse-gradient-complete regulator used in the canonical-density
source, define v=sqrt(det h), a=v*h^zz, N=exp(-beta*psi),
L=Delta_h psi=D(a Dpsi)/v. On a smooth periodic circle its raw density is

    l_raw=b*N*v*Z^2/2-b*N*a*(DZ)*(Dpsi)-b*a*Z*(DN)*(Dpsi).

Integration by parts gives l_bar=b*N*v*(Z^2/2+Z*L), with

    l_raw-l_bar=-b*D(N*a*Z*Dpsi).

The stationary auxiliary equation is Z=-L. Therefore the eliminated density
is l_eff=-b*N*v*L^2/2, up to that periodic divergence. This calculation uses
the spatial regulator functional; it is not a full temporal Legendre or
physical constraint reduction.

## Exact mixed pairing

Let k=delta_h h be an independent metric tangent and chi=delta psi an
independent clock tangent. Put sigma=tr(h^-1 k)/2, delta a=a*sigma+v*delta h^zz,

    L_h=D(delta a*Dpsi)/v-sigma*L,
    L_chi=Delta_h chi,
    L_hchi=D(delta a*Dchi)/v-sigma*L_chi.

All metric slots are retained through v and h^zz; no conformal restriction
is used in the generic identity. The mixed functional is the fixed normalized
coordinate integral of the following density:

    B(k,chi)=-b*mean[N*v*(
      sigma*(L*L_chi-beta*chi*L^2/2)
      +L_h*L_chi+L*L_hchi-beta*chi*L*L_h)].

N changes with chi; it is not treated as an independent fixed lapse during
the clock variation. The metric volume variation remains inside the density.
This formula has two separately implemented derivations: differentiation of
the eliminated functional, and the mixed Hessian of l_bar with its stationary
auxiliary Schur correction. For b nonzero, v>0 and N>0, that correction is

    B_eliminated=B_fixed_Z-b*mean[N*v*L_h*Delta_h chi].

Holding Z fixed therefore loses a generally nonzero term. This is an
omission-sensitive control, not evidence that an existing ITSM calculation
actually omitted it. Earlier initial/conformal work already retains metric
auxiliary response; it must not be relabelled as a newly discovered error.

## Controls and dimensions

A periodic rational/Fourier off-shell fixture has nonconformal transverse
Schur block G=[[2,2f],[2f,3+2f^2]], f=cos(z)/10, mixed modulus
m=(1/7,-1/9), c=3/2, and h=[[G+mm^T/c,m],[m^T,c]]. Thus det h=9 and h is
positive. The metric tangent is delta G=eta*G with eta=1+sin(z)/7, keeping
m,c fixed. Actual volume/inverse variation gives sigma=eta and delta a=2eta.
The test field and metric tangent have retained nonzero means; the background
clock fixture has zero mean. For the diagnostic b=1,
beta=0 control, the full mixed pairing is 171229/493686545625 and its
auxiliary-feedback correction is 179467919/5430552001875, both exact.
This is not an admitted constrained background or the registered parameter
choice. Positivity alone supplies no charge/current compatibility.

The independent audit differentiates a generic jet functional and checks its
actual expanded monomials. With physical derivative dimension 1, [psi]=[chi]=d,
[beta]=-d, [Z]=d+2, [b]=-2d, and dimensionless h,N, every density term has
dimension 4. First coefficient derivatives have dimension 1. Deliberately
removing the derivative dimension fails the check. A normalized circle needs
its physical length conversion restored; this bookkeeping determines no
physical length or matter normalization. The b=0 check is of the eliminated
regulator expression, not inversion of the singular auxiliary Hessian at b=0.

## Evidence and remaining dependency

[Specification](RES001_RTAU_REGULATOR_MIXED_PAIRING_V1_SPEC_2026-11-24.md).
[Main executable](../../../Analysis/MasterTests/rtau_regulator_mixed_pairing_v1.py):
11/11 local controls, 514 input pins, exact replay.
[Separate jet/Schur audit V2](../../../Analysis/MasterTests/audit_rtau_regulator_mixed_pairing_v2.py):
11/11, 517 pins, exact replay. V1 audit and its receipt remain preserved;
V2 strengthens dimensional checking to inspect the actual expression.
These are two same-assistant code paths, not independent peer review.

Receipts are retained in `Analysis/MasterTests/outputs/rtau_regulator_mixed_pairing_v1_20261124/`
and `rtau_regulator_mixed_pairing_audit_v2_20261124/`. All input bytes,
sidecars and mtimes were preserved. No original equation or input was changed.

The first remaining dependency is the actual general-planar ordinary lift
into canonical fields/momenta satisfying the retained current, momentum,
charge and gauge conditions. The old conformal Y18 identification cannot be
inserted as that lift. This raw regulator pairing is only one term to pull
back through it. The full xi_t source additionally contains other lapse-linked
sectors and full force Legendre response; zeta_t needs actual metric/clock
rates and their moving reconstruction. No raw mixed Hessian is identified
with a reduced physical cross block.

Next derive that ordinary lift and its compatible domain, then use it to
assemble and compare the complete one-direction pairing, retaining all
weighted means, finite-rank, shift and time-drift terms. Reverse coupling,
ordinary coercivity/zero-speed partners, full H1 remainder, nonlinear time
domain and physical validity remain OPEN. MAT-001 BLOCKED; K_Q NOT_DERIVED;
V NOT_COMPUTED; G1-G6 INCOMPLETE. The separate T3/celestial hypothesis supplies
no input. No paper/site/vault change, external dispatch, commit, push or
deployment is part of this calculation.

## V2 wording correction

V1 is preserved. V2 corrects only the fixture-mean description: chi and eta
have mean one, while psi has mean zero. Equations, code and receipts are unchanged.
