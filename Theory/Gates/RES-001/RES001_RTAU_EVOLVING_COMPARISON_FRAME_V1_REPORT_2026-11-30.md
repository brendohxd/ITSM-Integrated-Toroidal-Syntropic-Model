# A09.2 constrained moving comparison frame on the planar solution

30 November 2026. The prepared ordinary and quartic planes admit a
comparison frame on a nonzero interval of the constrained planar
solution. The full canonical Gram is fixed at its prepared value.
The positive B-to-F entry and the weighted reverse relation persist
for this frame. The full off-plane rate is bounded in the reconstructed
weak canonical norm, with its initial value retained. The duration
and leakage cap are expressed using local operator bounds. They have
no evaluated numerical values. Actual linearized initial-value
evolution, the physical validity window and matching remain open.

## Recover the registered first jets in the fixed source kernel

Use the [actual planar solution](RES001_RTAU_PLANAR_LOCAL_EXISTENCE_V1_REPORT_2026-11-30.md)
\(x(t)\) from the exact prepared datum \(x(0)=0\) in the
[compatible nonlinear chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md).
Write \(\Psi\) for its reconstructed canonical components, including the
finite partners, and \(F:\mathcal Y\to\mathcal X\) for the reference rate.
For each time \(\|x(t)\|_{\mathcal Y}\le C_*(t+\sqrt t)\), and
\(\dot x=F(x)\) in \(\mathcal X\) almost everywhere. Since \(F\) is
locally Lipschitz from the strong to the weak tier near zero, its
one-sided initial rate is \(F(0)\). More precisely, with
\(\rho(t)=C_*(t+\sqrt t)\),
\[
 \|F(x(t))-F(0)\|_{\mathcal X}\le M_F\rho(t).
\]
The canonical initial rate agrees with the
[exact prepared jet](RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_REPORT_2026-11-30.md):
the same field Euler fluxes, initial harmonic gauge values, weighted
means and charge branches are used. The canonical initial rate uses the
instantaneous harmonic values. The remainder of the harmonic history is
held as specified by the planar owner.

Let \(\eta_i^0,j_i^0\) denote the four initial reconstructed tests and their
registered time jets from the [prepared comparison](RES001_RTAU_A_COLUMN_REVERSE_V1_REPORT_2026-11-28.md),
in order \(A,B,F_\perp,G_\perp\). Use the complete compatible lift for
the following inverse, then take its canonical components. The free
source slots and the fixed reference projection of the finite graph give
a left inverse of the lift differential. Therefore there are unique
reference columns \(e_i,h_i\) with canonical images
\[
 D\Psi(0)e_i=\eta_i^0,\qquad
 D\Psi(0)h_i=j_i^0-D^2\Psi(0)[F(0),e_i].
\]
To see the range of the second equation, differentiate the projected
spatial rows and the four original residuals of the chart for the
registered first jet, including the cofactor correction in the quartic
source plane. The chart Hessian term has precisely the inhomogeneous
right-hand sides in those differentiated equations. Their difference
lies in the homogeneous tangent kernel with the same gauge, mean and
charge data. The implicit inverses, finite complement and free-source
recovery give the asserted preimage. The smooth prepared coefficients
and the finite harmonic input and jet data give \(e_i,h_i\in\mathcal Y\)
by the trace and clock elliptic recovery. This uses the functional
prepared probes, with finite root boxes used to enclose their pairings.

Set \(L(t)=(e_i+t h_i)_i\) and \(P(t)=D\Psi(x(t))L(t)\). These are
chosen test paths in the actual moving constrained tangent spaces. All
their differentiated constraints hold because the underlying chart
satisfies the full spatial constraints and both fixed charges. Their
canonical time derivatives exist almost everywhere and are
\(D^2\Psi(x)[F(x),L]+D\Psi(x)\dot L\). At zero these reproduce the
registered first jets exactly.

## Conditioning and two-form

Use the original canonical \(\Omega=\langle\delta q\wedge\delta\pi\rangle\)
with the fixed original-coordinate average. All changes of metric weight
are in the reconstructed slots. The bilinear form is bounded on the
weak canonical product norm, with norm \(b_\Omega\). Write
\(P=[O,F_r]\). Let \(S_o=\Omega(O,O)\), \(S_f=\Omega(F_r,F_r)\) and
\(D=\Omega(O,F_r)\), with first argument indexing the rows. Then
\[
 F_\perp(t)=F_r-O S_o^{-1}D,\qquad
 \Omega(F_\perp,F_\perp)=S_f+D^{\mathsf T}S_o^{-1}D.
\]
Here \(D(0)=D'(0)=0\) because the registered canonical jets satisfy
the differentiated ordinary-quartic orthogonality. The prepared pivots
exceed 0.0573 (ordinary) and 0.0614 (quartic) in magnitude by the
[ordinary](RES001_RTAU_DENSITY_SYMPLECTIC_PAIR_V2_REPORT_2026-11-27.md)
and [quartic](RES001_RTAU_CONSTRAINED_FAST_TEST_LIFT_V2_REPORT_2026-11-27.md)
owners. Shrink the interval so both repaired pivots exceed one half of
their respective prepared bounds. Indeed if \(\|P\|\le M_P\) and
\(\|\dot P\|\le M_{\dot P}\), the raw Gram drift has norm at most
\(2b_\Omega M_P M_{\dot P}t\), and the Schur correction adds at most
\(\|S_o^{-1}\| (2b_\Omega M_P M_{\dot P}t)^2\).

Scale the second column of each pair by its prepared pivot divided by
its instantaneous pivot. The result is \(U=D\Psi L N\), with \(N\) the
explicit finite orthogonalization and scaling matrix. Its Gram is the
constant \(S_0=S_o(0)\oplus S_f(0)\), and \(N(0)=1\). Only within-pair
scaling affects \(N'(0)\), since the first cross jet vanishes. It cannot
change any of the four initial cross pairings. This comparison frame
does not choose quotients along the clock or phase charge flows.

In the weak canonical norm the full-plane projection and its bound are
\[
 \Pi=U S_0^{-1}\Omega(U,\cdot),\qquad
 \|\Pi\|\le b_\Omega\|S_0^{-1}\|\|U\|^2 .
\]
It is a projection by \(\Omega(U,U)=S_0\). At each time its complementary
range is the symplectic annihilator of all four columns. Both block
projections follow by restricting to their own Gram. This is a finite
conditioning statement and requires no strong inverse for \(\Omega\) on
the full physical state space.

## Same-action drift, complement and reciprocity

In canonical variables the actual reconstructed rate is
\(\mathcal V(x)=D\Psi(x)F(x)\). With \(R=L N\), variation of this
rate and the frame derivative give the exact canonical generator defect
\[
 D\mathcal V(x)R-\dot U
 =D\Psi(x)\big[(DF(x)L-\dot L)N-L\dot N\big]=J_c.
\]
The two \(D^2\Psi\) terms cancel after both differentiations, including
the lapse, shift and constrained lift in the rate. The off-plane
generator defect is
\[
 \mathcal L=(1-\Pi)D\Psi(x)(DF(x)L-\dot L)N.
\]
Only the within-frame \(\dot N\) term drops out. In particular the
derivative of the raw labels \(\dot L\) survives. If \(M_1=\sup\|D\Psi\|\)
on the weak chart ball, \(M_D=\sup\|DF\|_{\mathcal Y\to\mathcal X}\) on
the strong ball, and \(M_U,M_N,M_L\) bound \(U,N,L\) in the indicated
operator norms, a full canonical leakage bound is
\[
 \|\mathcal L\|\le (1+b_\Omega M_U^2\|S_0^{-1}\|) M_1 M_N
          (M_D M_L+\|\dot L\|_{\mathbb R^4\to\mathcal X}).
\]
Here \(L\) uses the strong norm. All local bounds are finite by
smooth reconstruction, continuity at the anchor and the Gram margins.
The result controls the full rate outside the test planes, with finite
partners retained. It does not establish small leakage relative to
the positive in-plane entry.

For reciprocity, the [canonical charge frame](RES001_R4C1_RTAU_SYMPLECTIC_CHARGE_FRAME_V1_REPORT_2026-11-01.md)
gives the Legendre identity \(H_{\rm total}=-I-\langle S E_S\rangle\).
In the first variation, the shift multiplies the original momentum row.
Its smearing may depend on the state because both \(E_S\) and its tangent
variation vanish on the compatible chart. The auxiliary first variation
also vanishes on its actual row, and the spatial improvement integrates
to zero on the periodic domain. Consequently, for the pulled-back
closed two-form \(\omega=\Psi^*\Omega\),
\(\omega_x(F(x),v)=-DI(x)v=0\) on this fixed-I chart. This identity
holds first on smooth compatible states and extends at the stated orders
by the spatial products and continuous reconstruction. It leaves the
physical clock flow in the state. Differentiating in strong tangent
directions and using closedness gives
\[
 D\omega_x[F](u,v)+\omega_x(DF(x)u,v)+\omega_x(u,DF(x)v)=0.
\]
This identity holds for comparison directions on the actual background.
The fixed Gram differentiates as zero. Together these imply that
\(C=\Omega(U,J_c)\) is symmetric almost everywhere. The reverse
canonical block is the transpose, with projected-coordinate blocks
\(S_f(0)^{-1}C_{FO}\) and \(S_o(0)^{-1}C_{FO}^{\mathsf T}\). Equality
of these maps by a plain transpose would discard the different Grams.

## Persistence of the signed comparison entry

Define the anchored modulus
\[
 m_D(r)=\sup_{\|y\|_{\mathcal Y}\le r}\|DF(y)-DF(0)\|_{\mathcal Y\to\mathcal X}.
\]
It tends to zero by the strong-to-weak \(C^1\) rate property. The weak
smooth chart bounds both \(D\Psi\) and \(D^2\Psi\) locally with Lipschitz
differences. The raw frame, its Gram, the normalization and its time
derivative then differ from their prepared values by at most constants
times \(t+\rho(t)\). Here the bound on \(\dot N\) follows by differentiating
its explicit rational expression in the raw Gram, using the
\(F(x(t))-F(0)\) bound in \(\dot P\) and the two pivot margins. Applying
the product estimate to the defect and projection gives finite constants
\(K_1,K_2\) with
\[
 \|C(t)-C(0)\|+\|\mathcal L(t)-\mathcal L(0)\|
 \le K_1(t+\rho(t))+K_2 m_D(\rho(t)).
\]
The initial cross entry for row \(F_\perp\), column \(B\) keeps the
prepared lower bound above \(0.00016939049\). Take any positive
\(T_1\le T_*\) satisfying the pivot margins and the last right-hand side
below \(0.00008469\) on \([0,T_1]\). Such a \(T_1\) exists since the
bound tends to zero at zero. The entry and its reverse exceed
\(0.00008469\) almost everywhere on that interval in the same canonical
units. The bound makes no sign claim for the other three entries. It
applies to the declared comparison frame, whose initial jet was fixed
before applying the continuation. Different time-dependent test paths
can change the connection term and the resulting cross entry.

## Verification and next dependency

The [frozen specification](RES001_RTAU_EVOLVING_COMPARISON_FRAME_V1_SPEC_2026-11-30.md)
has [six frame and anchored-margin checks](../../../Analysis/MasterTests/outputs/rtau_evolving_comparison_frame_v1_20261130/receipt.json)
with 922 pinned inputs and [six independent canonical-flow controls](../../../Analysis/MasterTests/outputs/rtau_evolving_comparison_frame_audit_v1_20261130/receipt.json)
with 924. Both replayed byte for byte. The controls reject dropped
reconstruction drift, the wrong Schur sign, plain reverse transposition
and missing off-plane forcing. The analytic chart and rate argument
above gives the interval statement.

The next calculation requires the actual constrained variational
initial-value evolution on this Sobolev background. It must pass from
compatible tests to the full tangent equations and control the error
between dynamical perturbations and the comparison frame. The analytic
interval used here has unevaluated constants. The target \([0,0.05]\),
physical EFT interactions and validity window remain open. Review
DEFERRED, `physics_pass=false`, `gate_effect=NONE`.
