# A09.2 quantitative spatial caps for the exact prepared root

30 November 2026. This calculation bounds the original prepared shift
through fifth spatial derivative and the adapted canonical and lapse
data at the Sobolev orders shown below. It uses the certified continuum
root with its correction uncertainty and retains the full momentum and
lapse Euler fluxes. These are initial spatial inputs to the quantitative
duration calculation. Common residence, energy-growth, moving-frame
and signed-readout constants still require interval-wide bounds.

## Higher derivatives of the original shift equation

Use the [periodic root certificate](RES001_R4C1_RTAU_PERIODIC_INVERSE_V1_REPORT_2026-10-31.md),
the [whole-circle third derivative](RES001_R4C1_RTAU_CLOCK_DENSITY_V3_REPORT_2026-11-01.md)
and the [smooth exact preparation](RES001_RTAU_SMOOTH_PREPARED_INITIAL_DATA_V1_REPORT_2026-11-30.md).
In the original coordinate \(z\) use the 32 spatial cells and the
frozen profiles on each entire cell. The stored \(\eta/(1-q)\) gives
a common correction below \(1.139\times10^{-5}\) for \(H,\omega\) and
each shift component through second derivative. The trigonometric
centre and this correction initialize only those derivatives.

Write \(W=D_zS\) and \(K=\mathscr L_{WW}\). The exact equation
\(E_S=\mathscr L_S-D_z\mathscr L_W=0\) gives, for \(k=1,2,3\),
\[
 K S^{(k+2)}=f_k,\qquad f_k=\left.D_z^k E_S\right|_{S^{(k+2)}=0}.
\]
The lower Taylor coefficients contain the already enclosed exact
derivatives. The zero highest coefficient only extracts the affine
forcing. If the Lagrangian gradient is represented by Taylor
coefficients \([z^j]\), the two contributions to \(f_k\) are
\(k![z^k]\mathscr L_S\) and \(-(k+1)![z^{k+1}]\mathscr L_W\).
The raw lapse and lapse gradient are held fixed for the shift Euler
derivative and evaluated at their exact prescribed field profiles.

For each cell the certified original momentum defect bounds
\(\|K-K_0\|_\infty\) in the row-sum norm, with
\(K_0=\operatorname{diag}(1/2,1/2,-1/15)\). Write the cell bound as
\(d\) and let \(b=15d<1\). A componentwise interval for
\(K_0^{-1}f_k\) widened in every component by
\[\frac{b}{1-b}\sup\|K_0^{-1}f_k\|_\infty\]
contains the exact higher derivative. This follows from
\((1+K_0^{-1}(K-K_0))S^{(k+2)}=K_0^{-1}f_k\) and a Neumann estimate.
At third order intersect with the independent whole-circle cap. The
interval recurrence then evaluates fourth and fifth derivatives.
No higher derivative of the finite-centre error enters the recurrence.

## Adapted canonical and reconstructed lapse data

Evaluate \(\pi_i=\partial\mathscr L/\partial\dot q_i\) directly in the
original action, using the exact clock substitution. Independently
differentiate the raw \(N,N_z\) slots and use
\[
 E_N=\mathscr L_N-D_z\mathscr L_{N_z},\qquad
 \rho=E_N/\sqrt h,\qquad I_{\rm loc}=N E_N .
\]
The velocities multiplying the auxiliary primary momentum vanish
identically from the reduced density. The computed auxiliary momentum
is zero. The regulator and norm-cubed force are included, and the
force argument has a positive interval lower endpoint on every cell.

For the [fixed adapted coordinate](RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_REPORT_2026-11-25.md)
use \(J=e^\lambda/\langle e^\lambda\rangle_z\) and
\(D_x=J^{-1}D_z\). The constant average is enclosed between
\(e^{-1/13000}\) and \(e^{1/13000}\). In the initial planar chart the
metric covariant slots with one or two longitudinal indices have
powers \(J^{-1},J^{-2}\). The contravariant frame longitudinal slot
has factor \(J\), and scalars are unchanged under the slot transformation. For a field with pullback
factor \(J^s\), the canonical density factor is \(J^{-1-s}\), as
follows by preserving \(\pi_i\delta q_i\,dz\). The density
\(I_{\rm loc}\) transforms by \(J^{-1}\) and \(\rho\) as a scalar.

For each field group and integer order \(m\), the code applies the
variable \(D_x\) at each derivative and bounds
\[
 \|u\|_{H^m_x}^2=\left\langle
   J \sum_{j=0}^m\binom mj |D_x^j u|^2
 \right\rangle_z
\]
by the sum of cell sup bounds divided by 32. Component norms in a
group are squared and added. This is the normalized periodic Bessel
Sobolev norm, with the original z integration and adapted measure.
The code rounds the upper norm endpoints outward on a dyadic grid
with denominator \(2^{24}\). These are estimates for the exact root,
including its continuum correction.

## Result and force-domain margin

The following upper caps are rounded upward from the stored dyadic
enclosures. The field group sizes and the adapted measure are retained.

| Prepared quantity | Norm | Upper cap |
|---|---|---:|
| Ordinary configurations | \(H^3_x\) | 2.236252 |
| Ordinary canonical momenta | \(H^2_x\) | 1.947522 |
| Clock configuration | \(H^4_x\) | 0.000652075 |
| Clock canonical momentum | \(H^3_x\) | 0.600102 |
| Auxiliary field \(Z\) | \(H^3_x\) | 0.001147926 |
| Reconstructed dust density \(\rho\) | \(H^2_x\) | 0.261435 |
| Adapted clock lapse density \(I_{\rm loc}/J\) | \(H^2_x\) | 0.261455 |

The upper component sup caps for \(D_z^3S,D_z^4S,D_z^5S\) are
\(0.024518,0.038847,0.070995\), respectively. These are componentwise
bounds. The third-order result tightens the inherited 0.155352 cap
for each individual component. The cell lower endpoints also give
\(\rho>0.188\) and \(Y>2.7\times10^{-11}\) at the prepared root.

The last bound supplies an explicit margin in the local physical
force inputs. Write \(R=k+wA\), where
\(A=p+(w\cdot k)/(\sqrt{1+|w|^2}+1)\), so \(Y=|R|^2\).
Compare the Euclidean orthonormal-frame components pointwise with
the prepared values. In a maximum input drift of \(10^{-6}\) in
\((k,w,p)\), the inherited input bounds give \(|w|,|k|\le 1/5000\)
and \(|p|\le1/2\) for both evaluations. Set \(W=K=1/5000\).
The difference of the quotient in \(A\) is at most
\((W|\delta k|+K|\delta w|)/2+W^2K|\delta w|/4\).
The last term uses the derivative bound \(|D_w\sqrt{1+|w|^2}|\le W\)
on that ball. Substitution in \(\delta R\) bounds its magnitude by
less than twice the maximum input drift. Since \(|R_*|>5\times10^{-6}\),
these nearby force inputs obey \(Y>9\times10^{-12}\). This radius
is expressed in physical pointwise inputs. Converting it to a
compatible reference-chart ball requires a quantitative chart bound.

## Verification and remaining duration inputs

The [frozen specification](RES001_RTAU_PREPARED_SOBOLEV_CAPS_V1_SPEC_2026-11-30.md),
[outward interval receipt](../../../Analysis/MasterTests/outputs/rtau_prepared_sobolev_caps_v2_20261130/receipt.json)
and [separate factorial, canonical and lapse-flux audit](../../../Analysis/MasterTests/outputs/rtau_prepared_sobolev_caps_audit_v2_20261130/receipt.json)
give 5/5 and 6/6 checks with 935 and 937 inputs. Both replayed exactly.
The first interval run failed at a scalar/interval type conversion
in the adapted measure. V2 explicitly converts the dyadic Jacobian
upper endpoint to an interval before multiplying. The earlier source
and private log are retained.

The next duration inputs are a cap for the prepared rate in the strong
reference norm and a numerical inverse neighborhood with its chart
derivatives and mixed evolution constants. The displayed field caps
and force margin constrain those calculations. They leave the time
of residence, the signed readout remainder at a numerical time,
uniqueness and the physical EFT validity window open.
Review DEFERRED, `physics_pass=false`, `gate_effect=NONE`.
