# A09.2 · Prepared momentum lifts and moving-frame pairing

27 November 2026. For the registered action and prepared \(R_\tau\) event,
the two pure momentum probes have explicit compatible first jets in
the fixed canonical coordinates. The \(B\) column of the moving-frame
subtraction has \(|\Omega(F_\perp,\dot B)|<1.576\times10^{-5}\) and
\(\Omega(G_\perp,\dot B)=0\) exactly. The sign of the first entry is
unresolved. The action-rate column and physical evolution remain open.

## Continuation and compatibility

Write \(\lambda=\log a\), \(\Lambda=\dot a/a=H+\cos(2z)/31000\),
\(\xi=\delta\pi_\psi\), \(P=\delta p_{hxx}+\delta p_{hyy}\), and
\(\delta p_{hzz}=W/a\) for the pure canonical momentum probes.
The unchanged longitudinal row is
\[
 D(2a^2\delta p_{hzz})-D(a^2)\delta p_{hzz}-D(a^2)P-(D\psi)\xi=0 .
\]
Dividing by \(2a\) gives \(DW=a_zP+(D\psi)\xi/(2a)\).
The [frozen first-jet choices](RES001_RTAU_MOVING_MOMENTUM_PROBES_V1_SPEC_2026-11-27.md)
keep the two initial labels \(w_*=c_3\sin(3z)+c_4\sin(4z)\) and
\(\chi=d_3\sin(3z)/3+d_4\sin(4z)/4\) fixed in the momentum probes.
The earlier coefficient-only rates held the canonical slots fixed.
The transported weights supply the other terms in their derivatives.

For \(B\), \(\xi=0\) and \(aP=w_*\), so \(D\dot W=(D\Lambda)w_*\).
This has zero mean by its Fourier support. If \(P\) is frozen instead,
the original mean rate is \(-c_3/1612000000\).
For \(G\), \(\xi/a=\chi\) and \(P=0\) initially. The raw first jet
gives \(\langle (D\dot\psi)\chi/2\rangle=-d_3/188000\). Since
\(\langle\lambda_z\sin z\rangle=-1/26000\), add
\[
 \dot P_G=-\frac{13d_3}{94}\,\frac{\sin z}{a},\qquad
 D\dot W_G=\frac{(D\dot\psi)\chi}{2}+a_z\dot P_G .
\]
This trace-momentum adjustment keeps the stipulated quartic
normalization and cancels the original mean exactly. It does not
change the initial \(G\) direction. The primaries and their first-jet
extensions are pure canonical momenta. In the reflection-preserving
jet the primitives are odd and \(a,\Lambda\) are even, so the original
zero momentum mean holds for \((\dot W-\Lambda W)/a\). The transverse
means and sources stay zero. The auxiliary and U(1) variations remain
zero. The original integrated clock-current variation and its rate
vanish by parity in the canonical multipliers and periodicity of the
improvement. The corrected-density source moves with that original
current rather than supplying an extra frozen constraint.

The root-uniform \(\|\dot W\|_{L^2}\) bounds are \(3.4\times10^{-5}\)
for \(B\) and \(5.0\times10^{-6}\) for \(G\). The proofs use the
prepared conformal first jet with the original periodic chart. They do
not establish conformality or preservation over a finite interval.

## Ordinary configuration repair and the \(B\) subtraction

On the odd source plane write the actual longitudinal row as
\(\boldsymbol\ell=(\ell_3,\ell_4)\) and the normalized compatible
coefficients as \(\mathbf c\), with \(\boldsymbol\ell\cdot\mathbf c=0\)
and \(|\mathbf c|^2=2\). The density pivot is nonzero on the whole root
box. The first-jet correction preserving that normalization is
\[
 \dot{\mathbf c}
 =-\frac{\dot{\boldsymbol\ell}\cdot\mathbf c}
          {|\boldsymbol\ell|^2}\,\boldsymbol\ell .
\]
It differs from the earlier single-pivot correction by a multiple of
the original compatible source. The same multiple of \(A\) is
annihilated by both complement tests. Apply the projected inverse to
\(\dot{\mathbf c}\) in addition to the fixed-source trace rate. The
certified source-rate \(L^2\) bound is \(3829.868\), giving the
corrected trace-rate \(H^1\) bound \(1217.733\). These loose bounds
establish a first-jet repair and do not resolve the sign or demonstrate
smallness of the correction.

The \(B\) subtraction uses
\(\Omega(F,B)=\langle a f_F w_*\rangle=m\) and
\(\Omega(A,B)=\omega>0.0573\). Since \(G_\perp\) and \(\dot B\)
both have zero configuration slots, their pairing is zero. The
longitudinal momentum rate is present in \(\dot B\) and has zero
paired longitudinal configuration in \(F_\perp\). The surviving
trace term is
\[
 \Omega(F_\perp,\dot B)
 =-\langle a f_{F_\perp}\Lambda w_*\rangle
 =-\frac{1}{31000}\langle a f_{F_\perp}\cos(2z)w_*\rangle .
\]
The homogeneous term cancels exactly by complement orthogonality.
The bound uses \(f_F=-G_\Sigma S_w(d)\), the actual normalized clock
column and the odd \(L^2\) to \(H^{-1}\) gain. This tightens
\(\|f_F\|_{H^1}<0.976376\) for the raw quartic test. In the ordinary
correction, the rational trace trials give
\(|\langle a f_A\cos(2z)w_*\rangle|<0.000988617\).
An independent norm calculation combines the two orthogonal parts of
the dual test in quadrature. This gives the \(1.576\times10^{-5}\)
bound above, in original canonical pairing units. With the inherited
quartic pairing lower bound \(0.0614\), the magnitude of the
corresponding projected-rate correction is below \(2.567\times10^{-4}\).

## Evidence and next calculation

- [Calculation](../../../Analysis/MasterTests/rtau_moving_momentum_probes_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_moving_momentum_probes_v1_20261127/receipt.json).
  15/15 checks, 629 source pins and byte-identical replay.
- [Separate trigonometric and pairing audit](../../../Analysis/MasterTests/audit_rtau_moving_momentum_probes_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_moving_momentum_probes_audit_v1_20261127/receipt.json).
  8/8 checks, 631 source pins and byte-identical replay.

Next evaluate the \(B\) action-rate column with the same canonical
momentum probes in both the variation of the full action and the
Ward/Schur reduction. The \(A\) subtraction still needs the corrected
clock and momentum rates contracted with both quartic tests. The full
\(2\times2\) comparison, reverse block and evolving domain remain open.
Review DEFERRED. physics_pass=false. gate_effect=NONE.
