# A09.2 smooth exact prepared data and compatible time jets

30 November 2026. The existing R-tau continuum root already satisfies
the original declared planar initial constraints and fixed charges.
The local shift equation and a positive force gap now give smooth
canonical data and a compatible time tangent on that exact root.
The declared constraints also hold order by order in the formal
same-action time recursion. This is the initial-data input to the
[mixed energy](RES001_RTAU_FULL_MIXED_TANGENT_V1_REPORT_2026-11-30.md).
Actual time evolution and inverse residence remain open.
R-tau remains unadopted. Review deferred, physics_pass=false,
gate_effect=NONE.

## Reuse the actual continuum root

The [31 October certificate](RES001_R4C1_RTAU_PERIODIC_INVERSE_V1_REPORT_2026-10-31.md)
has a true \(C^2\) periodic root \((S_*,H_*,\omega_*)\) in the declared
initial-data reflection class. Its contraction bound is below \(0.080746\),
the distance to its explicit symmetry centre is below \(1.139\times10^{-5}\)
in its certified norm, and \(\rho>0.14850\) on the entire correction ball.
The continuum momentum and charge equations use all allowed periodic
harmonics, their original mean/range conditions, and the lapse Euler flux.
The exact auxiliary relation and positive lapse supply their initial
constraints. The finite Fourier centre itself is only an approximation.

Freeze the original profiles, including raw velocities determined by
\(H_*,\omega_*\). Denote the prepared physical action density by
\(\mathscr L(z,S,W;H_*,\omega_*)\), \(W=DS\), using the same lapse and
auxiliary preparation. The shift Euler equation is exact:
\[
 E_S=\mathscr L_S-\partial_z^{\rm explicit}\mathscr L_W
               -\mathscr L_{WS} W-K D^2S,\qquad K=\mathscr L_{WW}.
\]
The explicit derivative here acts on all frozen coefficient profiles.
The mixed term acts on the shift value \(S\). The binary upper
endpoints of the full shift derivative defect imply in particular
\[
 \|K-K_0\|_\infty < 0.002125,\qquad
 K_0=\operatorname{diag}(1/2,1/2,-1/15).
\]
Each original defect row bounds a sum of absolute value-, gradient-,
and second-derivative coefficient defects, so it bounds the matrix
row sum for the latter alone. The norm-cubed force depends on the
shift value via the proper clock derivative, and has no shift-gradient
Hessian contribution on these profiles. The local Neumann bound is
\[
 \|K^{-1}\|_\infty
  \le \frac{15}{1-15\|K-K_0\|_\infty}<15.5.
\]
This is an inverse bound for an indefinite constraint block. Its
negative pivot carries no energy-positivity implication.

## Positive force patch and spatial regularity

Use the orthonormal ADM frame at the prepared event. Let \(w\)
be the physical spatial frame vector, \(k\) the physical spatial
clock gradient, \(p=(\psi_t-S^zD\psi)/N\), and
\(\gamma=\sqrt{1+|w|^2}\). The original force argument is
\[
 Y=|k|^2-p^2+(\gamma p+w\cdot k)^2
    =\left|k+w\left(p+\frac{w\cdot k}{\gamma+1}\right)\right|^2 .
\]
The profiles have \(k_x=0\) and
\(w_x=(1+\cos z/2)/37000\ge1/74000\). The whole-ball input bounds
\(|w|,|k|\le10^{-4}\), \(|S^z|\le10^{-2}\),
\(|D\psi|\le10^{-4}\), \(N\le1.01\), and the frozen raw velocity
\(\psi_t\ge1/5-1/47000\) give
\[
 p\ \ge\ \frac{1/5-1/47000-10^{-6}}{1.01},\qquad
 p+\frac{w\cdot k}{\gamma+1}\ge p-5\times10^{-9}.
\]
The \(x\) component alone is then larger than \(1/400000\).
In particular \(Y>1/160000000000\) across the certified root and
the same force-domain bounds. The actual \(Y^{3/2}\) term is smooth
on an open patch containing this preparation. A branch meeting
\(Y=0\) would require a different regularity argument.

On that patch solve the original shift equation for \(D^2S_*\)
by applying \(K^{-1}\) to its displayed lower terms. Its right
side is a smooth function of \((z,S_*,DS_*,H_*,\omega_*)\)
with periodic coefficient profiles. Starting at \(C^2\), the
composition is \(C^1\), giving \(S_*\in C^3\), and repetition
gives \(C^\infty\) on the entire periodic circle. Equivalently
\((S_*,DS_*)\) solves a regular first-order spatial ODE. This argument
upgrades the actual continuum root and makes no claim that the
finite Fourier coefficients capture all its high modes.

The original Legendre map, full lapse Euler density, exact auxiliary
readout and their pullbacks are smooth spatial fields on this root.
The fixed adapted coordinate has a positive smooth Jacobian and
retains the original tensor and canonical density weights. Thus
the ordinary \(H^3/H^2\) and compensated-density \(H^2\) inputs,
balanced fast \(H^3\) inputs, and all finite means of the joint
energy are finite at the exact initial event. The positive temporal,
projected inverse and first-change estimates there retain the
scope of their whole-root owners. Smoothness does not give a
numerical high Sobolev cap or a quantitative time of residence.

## Exact first time tangent

Use the actual canonical Euler fluxes and the
[initial acceleration owner](RES001_R4C1_RTAU_INITIAL_ACCELERATION_V1_REPORT_2026-11-01.md)
for the initial material acceleration, including the paired shift
and clock rates. The linearized weighted metric gauge determines
the shift derivative and true modulus accelerations using its
original normalized constants. The shift harmonic convention stays
part of the data. The first auxiliary derivative is the exact row
\[
 vZ_t+v_t Z=-D(V D\psi_t+V_t D\psi).
\]
Its original weighted range holds by integration. The original lapse
and dust-multiplier equations are differentiated as reconstruction
identities. The spatial Ward law gives the original momentum tangent
zero from the exact initial momentum and complete field Euler rows,
including their mean equations.

For the physical clock use the
[local clock identity](RES001_R4C1_RTAU_CLOCK_IDENTITY_V2_REPORT_2026-11-01.md),
whose remaining constraint part is the local divergence
\(D(N^2 h^{iz} E_{S_i})\) after the field Euler rows vanish.
Thus the actual clock current has zero residual on the exact
prepared jet, including its induced matter flux.
The U(1) Euler current gives the other fixed-charge tangent.
Both conclusions refer to the exact root, and the older
finite-centre independent residual boxes retain their original scope.
In this construction \(\psi_t,Z_t,\pi_{\psi,t}\) are smooth
periodic fields evaluated from the unchanged action, so the
time-tangent energy also has a finite initial value.

## Formal compatibility beyond the first jet

A formal recurrence can be defined without dividing by the global
charge constraint at every order. In the fixed spatial gauge take
ordinary canonical variables and the clock canonical pair as the
evolved fields, retaining the spatially constant metric moduli and
the original mean equations. Use \(Z=L[h]\psi\) and the original
lapse and density reconstructions as identities, with their
original measures. Invert the temporal Legendre map pointwise.
For \(K_h=h^{-1}\), \(R=\operatorname{diag}(1,1,1/2)\) and
the material modulus rates \(b_m\), set
\[
 d_*=\langle K_h\rangle^{-1}\langle K_h R b_m\rangle,\qquad
 DS=K_h(d_*-Rb_m).
\]
Integrate periodically with a specified smooth harmonic gauge
history agreeing with the prepared event. The modulus evolution
uses the resulting constants, so the fixed spatial gauge is preserved
by the resulting kinematics. No time-dependent reflection or
conformality restriction is imposed.

These reconstructions define the untruncated kinematic and canonical
Euler right-hand sides on smooth fields wherever their pointwise
inverses are defined. They use finite spatial derivatives and periodic
primitives. Formal differentiation at the exact initial datum therefore
determines each next coefficient from previously determined
coefficients and the specified harmonic history. The positive initial
inverse margins justify the algebraic inverse series by their invertible
zeroth coefficient.

On the formal Euler and reconstructed auxiliary/lapse rows the spatial
Ward identity is \(C_t=\mathcal L_S C\) in the original momentum-density
convention. Since \(C(0)=0\), the first nonzero formal coefficient
would have one lower time degree on the left than on the right.
Induction gives \(C=0\) at every formal degree, including the
longitudinal mean equation. The full clock identity then gives the
original local clock current at each degree, and the phase current
does the same for U(1). Their original periodic integrals keep
the two specified charges. The argument is for the declared
classical planar constraint system. It establishes formal compatibility,
without a convergence estimate, uniform neighborhood or a constructed
solution.

## Verification and next step

The [frozen contract](RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_SPEC_2026-11-30.md)
pins the continuum root. The [calculation](../../../Analysis/MasterTests/outputs/rtau_smooth_prepared_initial_data_v1_20261130/receipt.json)
passed 6/6 with 855 pins, including the exact binary Hessian margins
and positive force patch. The [separate audit](../../../Analysis/MasterTests/outputs/rtau_smooth_prepared_initial_data_audit_v1_20261130/receipt.json)
passed 4/4 with 857 pins. It tests the boost identity, differentiated
nonconstant indefinite shift block and a missing Ward-compatibility
coefficient. Both replayed byte for byte.

Start a constructive local evolution from this exact root. The
required next estimate is uniform control of a consistent approximation,
including all original constraint or Euler defects that it introduces.
A spatial truncation that violates the local Ward law needs an explicit
defect estimate before it can use the constrained mixed energy.
