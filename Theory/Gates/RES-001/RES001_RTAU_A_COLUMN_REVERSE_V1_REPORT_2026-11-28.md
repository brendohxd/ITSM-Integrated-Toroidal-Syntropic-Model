# A09.2 · Prepared two-plane action comparison and reverse pairing

28 November 2026. Direct action variation and Ward/Schur reduction
now give the same \(2\times2\) canonical pairing on the prepared
\(R_\tau\) event, with the differentiated constraints and moving frame
in both columns. The conservative half-widths for \(A\) are
\(0.326111\) and \(0.237799\) in the registered canonical units.
The positive configuration entry for \(B\) survives. The compatible
first jets also give the transpose relation for the reverse
canonical pairing at the same event.

| Quartic test | Ordinary drive \(A\) | Ordinary drive \(B\) |
|---|---:|---:|
| \(F_\perp\) | \([-0.326111,\,0.326111]\) | \([0.00016939049,\,0.347947302]\) |
| \(G_\perp\) | \([-0.237799,\,0.237799]\) | \([-4.516097,\,4.516097]\times10^{-5}\) |

These are whole-root signed enclosures for the prescribed projections.
Three entries still include zero. The intervals and the equality of
the two formulas do not supply a finite-time stability result.

## Direct and reduced A calculation

Write \(Q_X=(q_X,Dq_X)\) for canonical configurations and their
spatial derivatives, \(A_v=\mathscr L_{vv}\), \(V=\mathscr L_{vQ}\),
and \(T=\mathscr L_{QQ}\) in the original fixed coordinate. The direct
Euler equations at zero corrective shift give
\[
 v_A=A_v^{-1}(p_A-VQ_A),\qquad
 \langle q_X,(\delta p_t)_A\rangle
 =\langle Q_X,TQ_A+V^\mathsf T v_A\rangle .
\]
Periodic integration by parts retains the gradient flux and its
variable coefficients. The original momentum Ward identity kills
the contraction of the corrective shift with the compatible test.
The background shift and the lapse and its gradient remain in the
full action Hessian. The paired auxiliary value and gradient terms
combine into \(\langle\zeta_X,\delta_A E_Z\rangle=0\) using the original
stationary auxiliary row. Its temporal and mixed velocity columns
are exactly absent. This accounts for the auxiliary contribution
without freezing or setting the quartic probe's auxiliary variation
to zero.

The independent partial Legendre transform yields the mixed
quadratic Hamiltonian term \(\langle (p_X-VQ_X)^\mathsf T
A_v^{-1}(p_A-VQ_A)-Q_X^\mathsf T TQ_A\rangle\). Its negative is the
canonical action pairing because \(\Omega=dq\wedge dp\). The
reduced solve retains the complementary velocity sources as well as
the recovered complementary rates. The full and Schur inverse
interval certificates contract over the actual prepared root box.
Separate coarse action half-widths before the moving subtraction are
\((0.558568,0.010021)\) directly and \((0.326111,0.008069)\) by the
reduced matrix. The reduced estimate combines the configuration
coefficient terms before taking magnitudes.

The original configurations of \(A\) and \(F_\perp\) use the two
transverse diagonal metric slots and the clock. Their nonzero
canonical momenta lie in the reconstructed metric slots. The
derivative of \(A\) retains these supports. Therefore
\(\Omega(F_\perp,\dot A)=0\). The quartic momentum test instead gives
\[
 \Omega(G_\perp,\dot A)=
 -\langle a\chi_F\dot\chi_A\rangle
 +\frac{\ell}{\omega}\left\langle a w_*(\dot f_A+2\Lambda f_A)\right\rangle,
 \qquad \ell=\Omega(A,G),\quad \omega=\Omega(A,B).
\]
The repaired \(A\) trace, differentiated clock map and actual
\(\Lambda=\dot a/a\) give
\(|\Omega(G_\perp,\dot A)|<0.229730\).
This moving correction dominates that entry's current uncertainty.

## First-jet closure and reverse pairing

For the raw \(F\) jet, use
\(L_\Sigma\dot f_F^0=-\dot L_\Sigma f_F-\dot S_w d_*\) at fixed
clock-gradient input. Apply the original normalized auxiliary
reconstruction and original momentum rows. The actual coefficient
rates give \(\|\dot f_F^0\|_{H^1}<5.841805\) and
\[
 |\dot\ell_F^0|
 =\left|\langle \dot R f_F+R\dot f_F^0+\dot k d_*\rangle\right|
 <0.020656.
\]
The nonzero pivot from the
[actual quartic cofactor](RES001_RTAU_QUARTIC_COFACTOR_V1_REPORT_2026-11-28.md)
allows the normalized cofactor correction in this source plane.
For the longitudinal row \(L=(\ell_{F,3},\ell_{F,4})\) and cofactor
\(d\) in the two harmonic coefficients, the correction is
\(\dot d=-(\dot L\cdot d)L/|L|^2\). It preserves the coefficient norm
and cancels the longitudinal mean rate. The associated field rate
satisfies \(\|\partial_t D\chi_F\|_{L^2}<995.600\) and
\(\|\dot f_F\|_{H^1}<68.705\). These bounds are loose. The remaining
first-jet rows follow from the same weighted primitives, auxiliary
reconstruction, charge parity and unchanged charged matter slots.
The canonical momentum partners use their
[verified jets](RES001_RTAU_MOVING_MOMENTUM_PROBES_V1_REPORT_2026-11-27.md).

Differentiate the actual ordinary-plane projection. The
Hamiltonian action term is symmetric under exchange of the
two test and drive slots. For the frame terms,
\(\Omega(O,F)=0\) implies \(\Omega(O,\dot F)=\Omega(F,\dot O)\)
on the compatible first jet. Thus \(C_{OF}=C_{FO}^{\mathsf T}\).
The projected coordinate maps use distinct two-form blocks:
\[
 M_{FO}=S_F^{-1}C_{FO},\qquad
 M_{OF}=S_O^{-1}C_{FO}^{\mathsf T}.
\]
Both are recorded with interval entries in the receipt. The
nonzero signed \(B\)-to-\(F_\perp\) canonical entry is also a
positive \(F_\perp\)-to-\(B\) canonical entry. The exact moving
fixture rejects both omission of the frame derivatives and a
plain transpose of the weighted coordinate map.

## Verification and outstanding physics

- [Frozen criteria](RES001_RTAU_A_COLUMN_REVERSE_V1_SPEC_2026-11-28.md).
- [Calculation](../../../Analysis/MasterTests/rtau_a_column_reverse_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_a_column_reverse_v1_20261128/receipt.json).
  10/10 checks, 646 pins and byte-identical replay.
- [Separate cofactor, moving-frame and weighting audit](../../../Analysis/MasterTests/audit_rtau_a_column_reverse_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_a_column_reverse_audit_v1_20261128/receipt.json).
  13/13 checks, 648 pins and byte-identical replay.

The prepared projection and its reverse are supported at one event.
The existing first-jet rates do not bound the operators on a future
background interval. A compatible finite-time tube with positive
pivots, physical norm and off-plane leakage estimates is the next
substantive evolving-domain dependency. The independent B1
sourced portal lane can proceed while that dependency remains open.
Review DEFERRED. physics_pass=false. gate_effect=NONE.
