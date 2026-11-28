# A09.2 · Neutral energy with \(H^2\) spatial coefficients

28 November 2026. The exact neutral-sector \(H^1\) energy
inequality can use \(L^2\) bounds on the second derivatives of the
shift and metric/lapse coefficients. This reduces the spatial
regularity needed for that component to \(H^2\) on the periodic
coordinate. The actual common evolution must still supply those
bounds and the material time derivatives.

Use the original variables from the
[nonlinear continuation owner](RES001_RTAU_NONLINEAR_CONTINUATION_V2_REPORT_2026-11-19.md):
\(A=N/v,\ B=Nv h^{zz},\ C=Nv,\ u=D r,\ p=\pi_r\) and
\(F=C\,\partial_r V_r\), with \(v=\sqrt{\det h}\).
Let \(P=\|\sqrt A(p,p_z)\|_2,\ U=\|\sqrt B(u,u_z)\|_2\) so
\(E_r=(P^2+U^2)/2\). Bounds on positive coefficients use
\(0<A_{\min}\le A\le A_{\max}\) and the same convention for \(B\).
The normalized periodic embedding is
\(\|f\|_\infty\le c_e\|f\|_{H^1}\) with \(c_e=\sqrt5\),
from the sum of the reciprocal Fourier weights.

For example the mixed second-derivative term satisfies
\[
 |\langle A p_z B_{zz}u\rangle|
 \le c_e\sqrt{A_{\max}/B_{\min}}\|B_{zz}\|_2\,P U .
\]
The opposite term exchanges \(A,B\) and \(P,U\).
The two shift commutators use squared norms, giving a combined
coefficient bounded by
\(2c_e\max(\sqrt{A_{\max}/A_{\min}},\sqrt{B_{\max}/B_{\min}})
\|S_{zz}\|_2\) times \(E_r\).
The exact energy identity retains every other term. With
\({\cal D}_t=\partial_t-SD\), it gives
\[
 \dot E_r \le (K_2+1)E_r+\frac{A_{\max}}2\|F\|_{H^1}^2,
\]
where
\[
\begin{aligned}
 K_2={}&\max(\|{\cal D}_t\log A\|_\infty,
            \|{\cal D}_t\log B\|_\infty)
      +3\|S_z\|_\infty+\|(AB)_z/\sqrt{AB}\|_\infty\\
 &+c_e\Big[
   2\max(\sqrt{A_{\max}/A_{\min}},\sqrt{B_{\max}/B_{\min}})
          \|S_{zz}\|_2
   +\sqrt{A_{\max}/B_{\min}}\|B_{zz}\|_2
   +\sqrt{B_{\max}/A_{\min}}\|A_{zz}\|_2\Big].
\end{aligned}
\]
The \(+1\) is the Young bound on the retained force source. The
previous mean and \(H^2\) bounds for \(r\) continue to apply.

The actual source is
\(\partial_r V_r=m_r^2r+\lambda_r r^3+(g_r/2)(U_c^2+V_c^2)r\),
with \(U_c,V_c\) the charged condensate components. The
one-dimensional \(H^1\) product constant \(5\) gives
\[
 \|F\|_{H^1}\le 5\|C\|_{H^1}\left[
 m_r^2\|r\|_{H^1}
 +25\lambda_r\|r\|_{H^1}^3
 +25\frac{g_r}{2}
   (\|U_c\|_{H^1}^2+\|V_c\|_{H^1}^2)\|r\|_{H^1}\right].
\]
Here the fixed couplings are positive in the registered action.

## Geometry and the remaining derivative test

For the actual lapse \(N=e^{-\beta\psi}\), retaining all six spatial
metric entries,
\[
\begin{aligned}
 {\cal D}_t\log A&=-\beta{\cal D}_t\psi
             -\tfrac12\operatorname{tr}(h^{-1}{\cal D}_t h),\\
 {\cal D}_t\log B&=-\beta{\cal D}_t\psi
             +\tfrac12\operatorname{tr}(h^{-1}{\cal D}_t h)
             -\frac{[h^{-1}({\cal D}_t h)h^{-1}]^{zz}}{h^{zz}} .
\end{aligned}
\]
The spatial formulas use the same determinant and inverse-metric
identities. On a uniformly positive common domain, \(H^2\) bounds
on \(h,\psi,S\) suffice for the spatial coefficient terms by the
one-dimensional \(H^1\) algebra. The material log rates are supplied
if the actual \({\cal D}_t h,{\cal D}_t\psi\) are bounded in \(H^1\).
The nonconformal check separates the inverse-metric term that an
incorrect volume-only estimate would miss.

The positive functional fixture \(h=\operatorname{diag}(b_n,b_n,1)\)
with unit lapse and
\(b_n=1+\epsilon n^{-5/2}\sum_{k=n}^{2n-1}\cos(kz)\)
gives \(A=1/b_n,\ B=b_n\). Its second-derivative \(L^2\) norm
is uniformly bounded and \(|B_{zz}(0)|\ge\epsilon\sqrt n\).
The reciprocal remains uniformly \(H^2\). This separates the
new criterion from a sup norm for second derivatives on actual
positive metric coefficients. The fixture is outside an
on-shell or constraint-admission claim.

## Evidence

[Frozen criteria](RES001_RTAU_H2_COEFFICIENT_ENERGY_V1_SPEC_2026-11-28.md),
[V2 executable](../../../Analysis/MasterTests/rtau_h2_coefficient_energy_v2.py),
and [receipt](../../../Analysis/MasterTests/outputs/rtau_h2_coefficient_energy_v2_20261128/receipt.json).
12/12 checks and byte-identical replay. Exact nonconformal identities
and independent Fourier norm checks cover the new terms.
The [first attempt](../../../Analysis/MasterTests/outputs/rtau_h2_coefficient_energy_v1_20261128/receipt.json)
is preserved with both failed trigonometric simplification checks.
V2 uses algebraic sine and cosine slots with the exact periodic
chain rule to verify those identities without changing the equations.

Next apply the actual canonical material velocities and periodic
shift solver to the common \(H^2\) geometry domain. The remaining
test is whether those reconstructed bounds and the force sector
close together without derivative loss and with positive pivots.
No evolving physical interval follows from the component estimate.
Review DEFERRED. physics_pass=false. gate_effect=NONE.
