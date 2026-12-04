# A09.2 two-state material commutator bound

Use the unchanged planar R-tau comparison equations on the same compatible kernel chart. Both states must satisfy the reconstructed auxiliary constraint. Norms below are normalized periodic Sobolev norms. This estimate treats the material metric rates as supplied inputs. `physics_pass=false`, `gate_effect=NONE`. Rule-9 review is deferred.

Let \(s=D\psi\), \(a=v^{-1}\), and \(b=\dot V_m\), with the weight \(-1\) derivative from the [material geometry owner](RES001_RTAU_MATERIAL_GEOMETRY_RATE_V1_REPORT_2026-11-30.md). On the original auxiliary constraint the commutator is \(B_m=-\theta Z-aD(bs)\). For \(\Delta f=f_x-f_p\), subtract before estimating:
\[
 \Delta B_m=-\theta_x\Delta Z-\Delta\theta Z_p
 -a_xD(b_x\Delta s+\Delta b\,s_p)-\Delta a\,D(b_p s_p).
\]
For \(j=1,2\), let \(C_j=2^{1+j/2}(\sum_n(1+k_n^2)^{-j})^{1/2}\), where \(k_n=2\pi n/L\). Weighted Fourier convolution and Cauchy–Schwarz give \(\|fg\|_{H^j}\le C_j\|f\|_{H^j}\|g\|_{H^j}\). Here the weight inequality follows from \(1+(k+l)^2\le 2[(1+k^2)+(1+l^2)]\) and concavity for \(j=1\), or linearity for \(j=2\). Also \(\|Df\|_{H^1}\le\|f\|_{H^2}\). Thus
\[
\begin{aligned}
\|\Delta B_m\|_{H^1}\le{}& C_1(\|\theta_x\|_{H^1}\|\Delta Z\|_{H^1}+\|Z_p\|_{H^1}\|\Delta\theta\|_{H^1})\\
&+C_1 C_2[\|a_x\|_{H^1}(\|b_x\|_{H^2}\|\Delta s\|_{H^2}+\|s_p\|_{H^2}\|\Delta b\|_{H^2})\\
&\hspace{3em}+\|\Delta a\|_{H^1}\|b_p\|_{H^2}\|s_p\|_{H^2}].
\end{aligned}
\]

## Recover the slope difference with the original normalization

Put \(a_V=V^{-1}\), \(q=-v_x\Delta Z-\Delta v\,Z_p\). Both states satisfy \(D(Vs)=-vZ\), so \(\langle q\rangle=0\). Define \(W=Pq-\Delta V\,s_p\), with \(P\) the zero-mean primitive. Exact subtraction gives
\[
 \Delta s=a_{V,x}(W-\langle a_{V,x}W\rangle/\langle a_{V,x}\rangle).
\]
In particular, the constant in this equation is determined by \(\langle\Delta s\rangle=0\). With \(c_P=(1+k_*^{-2})^{1/2}\), the bounds are
\[
\begin{aligned}
\|W\|_{H^2}&\le c_P C_1(\|v_x\|_{H^1}\|\Delta Z\|_{H^1}+\|\Delta v\|_{H^1}\|Z_p\|_{H^1})+ C_2\|\Delta V\|_{H^2}\|s_p\|_{H^2},\\
\|\Delta s\|_{H^2}&\le \|a_{V,x}\|_{H^2}(C_2+\|a_{V,x}\|_2/\langle a_{V,x}\rangle)\|W\|_{H^2}.
\end{aligned}
\]
The independent clock mean remains in the full reconstruction. It drops out only of this slope formula.

## Effect on the chart estimate

The auxiliary material commutator needs only a fast \(H^1\) difference through \(Z\) and an ordinary \(H^2\) difference through the reconstructed geometry and material metric rate. The exact formulas \(\theta=\tfrac12\operatorname{tr}(h^{-1}U)\) and \(b=v[\theta h^{zz}-(h^{-1}Uh^{-1})^{zz}]\) show where \(\Delta U\) enters. They are locally Lipschitz in \(H^2\) on a bounded positive metric set by the product bound and the inverse identity \(\Delta h^{-1}=-h_x^{-1}\Delta h\,h_p^{-1}\). It is the actual material rate \(U\) that must be compared. Freezing it would erase the \(\Delta b\) flux.

This closes the product and mean-reconstruction part of one term in the displaced fast comparison. Applying it to the registered trajectory still needs a bound on \(\Delta U\) in the coupled ordinary norm, the other reconstructed force-current and Ward differences, and the differentiated forced energy estimate. No new chart transition or physical interval is certified.
