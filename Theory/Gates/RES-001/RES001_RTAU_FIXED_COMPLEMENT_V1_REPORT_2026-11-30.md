# A09.2 fixed complement for the four original constraint residuals

30 November 2026. The four original finite residuals admit an inverse
using directions frozen at the exact prepared root. In the coefficient
neighborhood below the residual-to-amplitude inverse is bounded by
600000. The full fixed source correction has strong norm bounded by
\(3.78\times10^9\) times the residual max norm. These bounds are in the
registered normalized planar chart and do not supply a time of residence.

## Frozen directions and original residual derivative

Use the [nonlinear source chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md)
and the [explicit moving columns](RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_REPORT_2026-11-30.md).
Let \(D_t\) be the source-column operator at the compatible base and
choose \(D_0=D_*\) from this specific construction. This fixes the
normalization left free in the finite complement choice of the
nonlinear chart. In particular there is no added constant in
\(\delta e=Ae_zP_\rho(\delta\pi_A Dq_A)\) and
\(\eta=\langle\Omega\delta e\rangle\) uses the original weights.
The three free momentum profiles are fixed in the adapted coordinate.
On the same tangent kernel the finite graph still has zero first
derivative at the anchor. This construction changes neither the
canonical prepared tangent nor the action or charge levels.

Let \(\ell_t=D\mathcal R\) denote the original finite residual
derivative after projected reconstruction. In a column of \(D_t-D_0\)
only \(\zeta=\delta Z,\ w=\delta w_*,\ \eta\) can remain. Set
\(d=\|\zeta\|_{H^1}+\|w\|_2+|\eta|\).
The trace source consists of \(w\) and the contribution from
\(A\langle\Omega A\rangle^{-1}\eta\). The projected auxiliary source
is \(Q_0(v\zeta)\). Use the inherited coefficient conditions for the
weak projected bound 215 with \(\alpha=\alpha_*\) in this fixed source
chart. Moving compensation is required for physical rate coordinates,
but the clock source in this chart has the fixed anchor coefficient.
For \(v\le2,\ \|b_m\|\le4,\ \|A\|\le1.01\) and
\(\|\langle\Omega A\rangle^{-1}\|\le3\),
\[
 W_f=\|f\|_{H^1}+\|\chi\|_{H^2}
 \le215\{\|w\|_2+13|\eta|+2\|\zeta\|_2\}\le2795d.
\]
The original auxiliary mean is \(-\langle v\zeta+H_a f\rangle\)
and the longitudinal mean is
\(\langle s_0 f+s_1Df+\pi_\psi D\chi\rangle\).
With value caps \(0.1,5,9,3\) on \(H_a,s_0,s_1,\pi_\psi\) these are
bounded by \(2d+0.1 W_f\) and \(17W_f\).
The phase variation is zero because the reconstructed trace touches
only metric configurations and these differences have zero free
matter canonical variations. The transverse rows are exact in the
planar chart.

On a compatible base put \(\rho=I_{\rm loc}/M\), \(M=Nv\),
\(a_v=v_h\tau_*/v\), \(\beta=2/5\), \(b=5/11\). Since
\(\delta\pi_\psi=0\), the proper-rate partial obeys
\(\delta F_p=-F_p a_v f\). The projected auxiliary row gives a
constant \(\delta R_{\rm aux}=-v(\zeta+\delta\Delta_h\psi)\).
Differentiating the full original clock current yields
\[
 \delta I_{\rm loc}=M\left[
 w+(\rho+pF_p)a_v f+(F_q\cdot\tau_*)f
 +(\alpha_*+F_s)D\chi-\beta\rho\chi-b Z\zeta\right]
 -bNZ\delta R_{\rm aux}.
\]
The last term retains the off-range current and cancels the
direct auxiliary variation at fixed canonical fields for a compatible
base. The force partials use fixed proper rate and the adapted clock
slope. Require \(M,N\le2,\ |Z|\le0.01,\ |a_v|\le2\) and unit caps on
\(|\rho|,|pF_p|,|F_q\cdot\tau_*|,|F_s|,|\alpha_*|\).
Then the clock mean is bounded by \(20W_f+3d\).
Together these rows give \(\|\ell_t(\zeta,w,\eta)\|_\infty\le56000d\).

## Finite matrix margin and strong source norm

In addition to the inherited moving-column and projected conditions,
take \(\epsilon=10^{-13}\) as a sufficient bound on the change from
the exact root of \(A,b_m,U_r/M,U_{v_c}/M\) in \(L^\infty\), and
of \(r,v_c,v^{-1}\) in \(H^1\). The three momentum columns keep
the same bounded free profiles. Using the primitive norm below two
on \(L^2\), the momentum difference obeys
\(\|\Delta\delta e\|_2
 \le2(0.001+1.01)\epsilon<3\epsilon\).
The original weighted mean drift is below \(6\epsilon\).
The actual density source is
\(w=-(U_A/M)\delta\pi_A-b_m\cdot\delta e\);
its drift is below \(14\epsilon\). This expression contains no
direct lapse-improvement momentum partial for these slots. Hence
\(d<20\epsilon\) per momentum column, and \(d\le\epsilon\) for the
auxiliary column. Sum the column bounds to obtain
\[
 \|\ell_t(D_t-D_0)\|_{\infty\to\infty}
 \le3416000\epsilon .
\]
The inverse of \(\ell_tD_t\) has cap 450000. The Neumann slack for
\(\ell_tD_0\) is at least \(21157/25000\); the fixed-amplitude cap
is therefore below 600000. Row ordering is auxiliary, longitudinal,
phase and clock. Permuting the last two rows to the nonlinear-chart
ordering preserves the max norm.

The actual 32-cell calculation uses the enclosed exact-root shift
jets through order three. It bounds the \(H^2\) material ratios
for the two free and three eliminated momentum slots below ten
with their canonical coordinate weights, and the \(H^2\) matrix
\(A_*\) below two. It gives \(\|Dq_{r,v_c,*}\|_{H^1}<0.001\),
\(\|\rho_J-1\|_{H^1}<0.01\), and a sine profile \(H^2\) cap 12
with max \(W^{1,\infty}\) cap four. The original weighted momentum
primitive has \(H^1\to H^2\) norm below three by the mean-offset
bound and the periodic Fourier multiplier. With the inherited
\(H^2\) product constant 16, each momentum column has
\(\|\delta e\|_{H^2}\le16\cdot2\cdot3\cdot2\cdot4\cdot0.001<1\)
and \(\|w\|_{H^2}\le16(10\cdot12+10)=2080\).
Its mean has norm below two. The auxiliary direction has
\(\|v_*^{-1}\|_{H^3}<2\) since \(v_*^{-1}=V_*^{-1}/\bar a^2\)
and the prepared [strong inverse owner](RES001_RTAU_STRONG_PROJECTED_INVERSE_V1_REPORT_2026-11-30.md)
bounds \(V_*^{-1}\) at this order. Thus the source-column
operator into the strong sum norm is below 6300. Composing with
the finite inverse gives \(3.78\times10^9\) as the strong
source right-inverse cap for the four original residuals.

## Verification and remaining time estimate

The [specification](RES001_RTAU_FIXED_COMPLEMENT_V1_SPEC_2026-11-30.md),
[outward calculation](../../../Analysis/MasterTests/outputs/rtau_fixed_complement_v1_20261130/receipt.json)
and [separate symbolic and arithmetic audit](../../../Analysis/MasterTests/outputs/rtau_fixed_complement_audit_v1_20261130/receipt.json)
give 6/6 and 5/5 checks with 959 and 961 pinned inputs.
Both replay byte for byte. Two setup attempts failed at the
interval/jet interface and derivative array length, respectively.
Their source bytes, sidecars and logs were preserved locally.

The \(10^{-13}\) condition is a sufficient spatial coefficient
criterion. Establishing a quantitative compatible source-chart
radius and uniform rates for the actual evolution is still required
to infer a numerical duration. Uniqueness and physical EFT validity
remain open. Review DEFERRED, \(\texttt{physics_pass=false}\),
\(\texttt{gate_effect=NONE}\).
