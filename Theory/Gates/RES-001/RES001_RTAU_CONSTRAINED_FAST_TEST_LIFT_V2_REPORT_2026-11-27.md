# A09.2 · Constrained quartic test pair on the prepared R-tau slice

27 November 2026. The registered R-tau initial slice admits a nonzero
quartic configuration test and a separate canonical momentum test. Their
four-dimensional span with the previously admitted ordinary pair has a
nondegenerate initial two-form. All six original rows are satisfied on
the fixed prepared root, with root-uniform norm bounds in the inherited
enclosure. This calculation supplies test directions for the dynamical
ordinary-to-quartic comparison.

## Construct the configuration test

Use the prepared conformal chart \(h=a^2 I\), \(v=a^3\),
\(a=\exp(\lambda)\), \(\lambda=\cos(z)/13000\), and
\(\psi=(\cos(z)/29+\cos(2z)/31)/1000\). Write \(D=\partial_z\),
\(M=Nv\), \(L=\Delta_h\psi\), and let angle brackets denote the
normalized original-coordinate mean. The chart, root and charge targets
are those of the [original projected solve](RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_REPORT_2026-11-25.md).
The \(\xi=\delta\pi_\psi\) slot and the projected corrected-density input
\(w_o\) are zero. Set all free ordinary slots and additive momentum means
to zero.

Take \(d=D\chi\) in the span of \(\cos(3z)\) and \(\cos(4z)\), with
\(\langle\chi\rangle=0\). First solve the compensated, projected
other-action equation \(f=-G_\Sigma S_w(d)\), where \(G_\Sigma\) and
\(S_w\) include the inherited momentum reconstruction and clock feedback.
Parity and uniqueness make \(f\) odd. The linear auxiliary equation fixes
the quartic slot:
\[
 C f=v^{-1}D(a\psi' f)-Lf=a^{-2}\psi'f',\qquad
 \zeta=-C f-\Delta_h\chi=-a^{-2}(d'+\lambda'd+\psi'f').
\]
The original auxiliary equation now vanishes pointwise. The equivalent
weighted auxiliary compatibility condition also vanishes by odd parity.
The transverse momentum reconstruction satisfies the two transverse
divergence rows with their normalized primitives. U(1) charge is
unchanged through the fixed matter configuration and momentum. The
original integrated clock current \(I\) has an odd variation in the
inherited parity chart, retaining its regulator contribution
\(-bMZ\zeta\). The fixed charge/origin/volume witness conditions use
the same slice and normalized means as the parent solve.

The remaining longitudinal mean is
\[
 \ell(d)=\langle R f+\pi_\psi d/(2a)\rangle,\qquad
 R=a(\lambda' P_{\rm bg}-P_{\rm bg}')/2.
\]
With \(\ell_n=\ell(\cos(nz))\), use
\[
 d_*=\sqrt2\,\frac{\ell_4\cos(3z)-\ell_3\cos(4z)}
                       {\sqrt{\ell_3^2+\ell_4^2}},
\]
or \(d_*=\sqrt2\cos(3z)\) if both pivots vanish. This cancels the original
longitudinal mean and gives \(\|d_*\|_{L^2}=1\),
\(3\leq\|d_*'\|_{L^2}\leq4\), and
\(1/4\leq\|\chi\|_{L^2}\leq1/3\).
All six rows vanish for the resulting lift \(F\). The two pivots define
the coefficients as functionals of the actual root. A fixed numerical
coefficient vector has yet to be enclosed.

The projected Green and clock-feedback bounds, with both chart conversions
retained, give \(\|f\|_{H^1}<8.4\).
With \(r=1/13000\) and
\(s_1=(1/29+2/31)/1000\), the error in replacing \(\zeta\) by \(-d_*'\)
is bounded by \(4(e^{2r}-1)+e^{2r}(r+8.4s_1)<0.0016\).
Consequently \(\|\zeta\|_{L^2}>2.9984\).

## Distinguish the compensated source from the original current

For the original regulator contribution \(I_{\rm reg}\), use the
[density chart bridge](RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md):
\[
 I_{\rm reg}+\tfrac12 bMZ^2=bMZ(Z+\Delta_h\psi).
\]
At the prepared root, its tangent is
\(bMZ(\zeta+\delta\Delta_h\psi)\). It is zero for \(F\).
For an off-range tangent the correction is
\(-bNZ R_{\rm aux}\) with \(R_{\rm aux}=-v(\zeta+\delta\Delta_h\psi)\).
Adding \(-bZ\zeta\) to the already-compensated trace forcing would count a
source that is canceled by the auxiliary reconstruction. The original
current dictionary still contains its explicit regulator term.

The [earlier auxiliary control](RES001_RTAU_ACTUAL_AUXILIARY_ORACLE_V1_REPORT_2026-11-27.md)
included the extra source allowance for \(w_o=\xi=0\) and
\(\zeta=1/4+\cos(3z)\). The corrected forcing removes it. A fresh bound
with the corrected equation gives \(R_{\rm aux}^{\rm mean}<-0.245743\),
so that datum still fails compatibility. The original report and receipts
are preserved.

## Construct the canonical partner and compare two-forms

Choose \(G\) with all configuration variations zero,
\(\xi=a\chi\), and all other independent momenta and means zero. Solve
\(D W=\psi'\chi/2\) with zero mean and set \(\delta p_{hzz}=W/a\).
The forcing has no constant Fourier mode because \(\psi'\) uses
harmonics 1 and 2 while \(\chi\) uses 3 and 4. The odd primitive \(W\)
satisfies the original longitudinal equation with its integrating factor.
Both transverse rows, the auxiliary row and the U(1) row then vanish.
The current variation \(\delta I=-Np\,\xi-RV_{hzz}W/a\) is odd.
Its compensated corrected-density slot is
\(w_G=-(RV_{hzz}/M)W/a-T_\xi\), where \(T_\xi\) is the inherited
periodic primitive term in the density chart. Thus \(G\) can have a
nonzero ordinary source slot. Quartic momenta in the two-form are
evaluated with the original longitudinal reconstruction present.

Use the convention \(\Omega=dq\wedge dp\) and the
[previous ordinary pair \(A,B\)](RES001_RTAU_DENSITY_SYMPLECTIC_PAIR_V2_REPORT_2026-11-27.md).
Set \(\omega=\Omega(A,B)\), \(m=\Omega(F,B)=\langle a f_F w_A\rangle\),
and \(l=\Omega(A,G)=\langle a\chi_A\chi\rangle\).
The remaining two cross entries \(\Omega(A,F)\), \(\Omega(B,G)\) are zero
from their canonical slots. Direct contraction gives
\(\kappa=\Omega(F,G)=\langle a\chi^2\rangle\in(0.06249,0.11113)\).
The ordinary-plane complement is
\(F_\perp=F-(m/\omega)A,\ G_\perp=G-(l/\omega)B\).
It retains the fast slots since \(A,B\) have zero fast slots.
With the inherited ordinary trace and clock bounds,
\[
 0.0614 < \Omega(F_\perp,G_\perp)=\kappa-ml/\omega < 0.1123 .
\]
The full four-slot determinant is \((\omega\kappa-ml)^2>0.0000123\).
This is an initial symplectic separation in the stated normalization.
In particular the cross entries \(m,l\) are retained in the bound.

## Reproduction and next calculation

- [Frozen specification](RES001_RTAU_CONSTRAINED_FAST_TEST_LIFT_V1_SPEC_2026-11-27.md).
- [V2 executable](../../../Analysis/MasterTests/rtau_constrained_fast_test_lift_v2.py)
  and [primary receipt](../../../Analysis/MasterTests/outputs/rtau_constrained_fast_test_lift_v2_20261127/receipt.json).
  19/19 checks, 596 pins, byte-identical replay. V1's
  [preserved receipt](../../../Analysis/MasterTests/outputs/rtau_constrained_fast_test_lift_v1_20261127/receipt.json)
  failed an exact trigonometric simplification in the canonical partner
  primitive. V2 verifies it by exact product-to-sum and exponential expansion.
- [Separate Laurent-mode and two-form audit](../../../Analysis/MasterTests/audit_rtau_constrained_fast_test_lift_v2.py)
  and [audit receipt](../../../Analysis/MasterTests/outputs/rtau_constrained_fast_test_lift_audit_v2_20261127/receipt.json).
  12/12 checks, 598 pins, byte-identical replay.

Evaluate the dynamical ordinary-to-quartic pairing on these admitted
tests by direct action variation and independently by Ward/Schur
reconstruction. Retain the derivative of the moving lift, constraint
and gauge reconstruction, physical weights, and mean terms as required
by the [dynamical pairing contract](RES001_RTAU_ORDINARY_QUARTIC_PAIRING_V1_CONTRACT_2026-11-24.md).
The full cross generator, reverse block, kinetic signatures and
evolving physical domain remain open. The scope is fixed-root, prepared
initial linear data. R-tau UNADOPTED; review DEFERRED;
Rule9_cleared=false; physics_pass=false; gate_effect=NONE.
