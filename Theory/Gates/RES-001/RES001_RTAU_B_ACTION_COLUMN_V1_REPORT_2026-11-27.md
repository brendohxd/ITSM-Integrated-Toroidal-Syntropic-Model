# A09.2 · Full-action B column on the prepared slice

27 November 2026. The two action calculations for the ordinary
momentum probe \(B\) reduce to the same pairing on the prepared
\(R_\tau\) event. Both full and Schur reduced interval solves apply
over the registered root box. With the differentiated frame term
included,
\[
 |C_{F_\perp B}|<0.631529,\qquad |C_{G_\perp B}|<4.51610\times10^{-5}
\]
in normalized canonical pairing units. Both signed intervals include
zero. The \(A\) column, evolving domain and full block remain open.

## Direct action and Ward/Schur reduction

Use \(D=\partial_z\), the original normalized coordinate integral,
and \(\Omega=dq\wedge dp\) with canonical densities. Write the
action Hessian blocks \(A_v=\mathscr L_{vv}\), \(C=\mathscr L_{vq}\),
and \(D_v=\mathscr L_{v\,Dq}\) for its thirteen nonauxiliary rates.
All three use the actual prepared background shift and the lapse
gauge \(N=\exp(-2\psi/5)\), including its spatial derivative. For
the pure momentum drive \(B\), the action gives the affine
zero-corrective-shift rates
\[
 v_B=A_v^{-1}p_B,\qquad
 (\delta p_t)_B=C^\mathsf T v_B-D(D_v^\mathsf T v_B).
\]
The correction to these two rows is an original spatial constraint
flow. Its contraction with a test \(X\) is the negative original
linearized momentum constraint paired against the corrective shift.
This is zero for either compatible complement test, including harmonic
multipliers. The audit verifies the periodic tensor Ward identity
with the dual momentum-density Lie term. The original background
shift remains in all action coefficients.

After periodic integration by parts the direct pairing is
\[
 C_{XB}=
 \left\langle(Cq_X+D_vDq_X-p_X)^\mathsf T A_v^{-1}p_B\right\rangle
 -\Omega(X,\dot B).
\]
The auxiliary temporal and mixed rate blocks vanish in the original
export. The auxiliary variations remain part of the admitted test
and differentiated lift. For \(B\), its prescribed zero configurations
give a zero initial auxiliary perturbation. The auxiliary slot has no
canonical momentum contribution to this contraction.

The independent quadratic Legendre transform gives the mixed reduced
Hamiltonian term
\((p_X-Cq_X-D_vDq_X)^\mathsf T A_v^{-1}p_B\). The minus sign from
\(\Omega(X,X_H)=-\delta H[X]\) gives the same action rate. The Schur
calculation solves the three diagonal metric velocity columns and
recovers all other velocities through the eliminated block. It uses
the actual thirteen-rate Hessian before imposing this pure-momentum
support. Both inverse routes enclose the same exact rational centre
solves. Their full-source coefficient certificates have contraction
defects below \(0.01162\) for the original inverse, \(0.00242\) for
the eliminated block and \(0.01159\) for the Schur block. This is an
algebraic comparison with controlled numerical enclosures, with the
signed resolution of the entries pending.

## Enclosures and the unresolved overlap

The original \(zz\) momentum of \(B\), both transverse momentum
normalizers in \(F_\perp\), lapse-linked clock term and longitudinal
primitive are retained. The spatially constant part of the trace
mass contraction cancels against \(\langle a f_{F_\perp}w_*\rangle=0\).
The [moving-frame owner](RES001_RTAU_MOVING_MOMENTUM_PROBES_V1_REPORT_2026-11-27.md)
supplies the \(\dot B\) column. The momentum-test entry has exactly
zero frame subtraction. Its action contribution includes the
longitudinal momentum of \(G\) and the ordinary-plane projection.

| Root-box enclosure half-width after frame subtraction | \(F_\perp\) test | \(G_\perp\) test |
|---|---:|---:|
| Direct Euler | 1.055768 | \(4.518425\times10^{-5}\) |
| Ward/Schur | 1.021820 | \(4.516097\times10^{-5}\) |
| Ward/Schur with combined clock and longitudinal bound | 0.631529 | \(4.516097\times10^{-5}\) |

The sharper bound uses the exact split
\[
 W_X=\tfrac{3}{10}\chi_X+
 D^{-1}(I-\langle\cdot\rangle)\big[R f_X+(k-\tfrac{3}{10})D\chi_X\big],
 \qquad k=\pi_\psi/(2a).
\]
Over the sixteen actual root cells, \(|k-3/10|<0.000087954473\).
The leading clock and longitudinal terms add in this pairing. The
calculation gives an affine enclosure
\[
 C_{F_\perp B}=
 \gamma_0\langle\chi_{F_\perp}w_*\rangle+r,\qquad
 \gamma_0=1.27499345947190678317730493493,\quad |r|<0.206057491 .
\]
Here \(\gamma_0\) is a reference value used to bound the coefficient
variation in \(r\), in the registered units. A signed enclosure of
\(\langle\chi_{F_\perp}w_*\rangle\) with magnitude above \(0.162\)
would suffice to settle the sign using the present error budget.
The quartic pairing lower bound \(0.0614\) gives projected coordinate
magnitude bounds \(0.000735522\) and \(10.286\) for the \(F_\perp\)
and \(G_\perp\) coordinates respectively. These are prepared-slice
enclosures with unresolved signs and cannot establish dynamical
leakage, growth or an admissible time interval.

## Evidence and next calculation

- [Frozen specification](RES001_RTAU_B_ACTION_COLUMN_V1_SPEC_2026-11-27.md).
- [Calculation](../../../Analysis/MasterTests/rtau_b_action_column_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_b_action_column_v1_20261127/receipt.json).
  12/12 checks, 634 pins and byte-identical replay.
- [Independent Ward, inverse and primitive audit](../../../Analysis/MasterTests/audit_rtau_b_action_column_v2.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_b_action_column_audit_v2_20261127/receipt.json).
  9/9 checks, 638 pins and byte-identical replay.
- [Preserved first audit](../../../Analysis/MasterTests/outputs/rtau_b_action_column_audit_v1_20261127/receipt.json)
  has one failed check. Its proposed \(0.3\) half-width was too tight for
  the bound on the whole unconditioned configuration entry. The newer
  audit explicitly resolves the leading overlap term, checks the
  remaining error separately and certifies the wider total.

Next enclose the actual quartic compatible cofactor and its clock
overlap and compute the \(A\) action and moving-frame pairings. Any
reverse result must use the corresponding moving chart. The physical
domain and matter-force matching holds are unchanged. Review DEFERRED.
physics_pass=false. gate_effect=NONE.
