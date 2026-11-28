# Frozen planar quartic force energy at H1 regularity

28 November 2026. A09.2 component. R-tau remains unadopted.
The [contract](RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_SPEC_2026-11-28.md)
reuses the raw rows and principal cancellation of the
[19 November regularity owner](RES001_RTAU_COUPLED_REGULARITY_V2_REPORT_2026-11-19.md)
and the [material and shift domain](RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md).
The reciprocal force pair on a frozen positive planar metric conserves
an H1-equivalent energy. The bound takes an H1 inverse temporal mass
without using its second spatial derivative as a bounded coefficient.

## Divergence and adjoint forms

Use the original \(2\pi\)-periodic derivative \(D\), normalized averages,
\(v=\sqrt{\det h}\), \(\kappa=h^{zz}\), \(V_\Delta=v\kappa\),
\(a_\phi=1/L_{\dot\psi\dot\psi}>0\), and \(g=bNv>0\). Here \(V_\Delta\)
is a spatial divergence coefficient. Define \(P=-D(V_\Delta D)\) and
\(L=v^{-1}P\). The reciprocal part, including its multiplication terms, is

\[
 Z_t=L(a_\phi\xi),\qquad
 \xi_t=-L^*(gZ)=-P(bNZ),\qquad \xi=\delta\pi_\psi.
\]

The coefficient of \(D Z\) in the second row is
\(D(g\kappa)+(g\kappa)DN/N\), with \(DN/N=-\beta D\psi\). The audit
finds a nonzero defect when the lapse derivative is omitted. The previous
local-weight principal cancellation is consistent with this divergence
structure. Advection and the other local and reconstructed terms remain
outside the autonomous reciprocal block.

With \(x=\sqrt g Z\), \(y=\sqrt{a_\phi}\xi\),
\(r=\sqrt g/v\) and \(s=\sqrt{a_\phi}\), set \(B=rPs\). Then

\[
 \mathcal A=\begin{pmatrix}0&B\\-B^*&0\end{pmatrix},\qquad B^*=sPr.
\]

For \(V_\Delta\in H^2\) bounded below by \(\nu>0\), the positive periodic
form \(\langle V_\Delta |Df|^2\rangle\) defines \(P\) with domain \(H^2\).
For a weak domain element, the flux \(V_\Delta Df\) is in \(H^1\)
because \(P f\in L^2\). Division by the positive \(V_\Delta\) gives
\(Df\in H^1\). The converse follows by differentiating the product.
The bounded multipliers \(r,s\) have bounded inverses. Thus \(B\) is closed
and densely defined on \(s^{-1}H^2\), with adjoint domain \(r^{-1}H^2\).
The block adjoint on \(r^{-1}H^2\oplus s^{-1}H^2\) is \(-\mathcal A\).
Its unitary group commutes with the spectral weights of \(I-\mathcal A^2\).
The conserved doubled energy is

\[
 2E=\|(I+BB^*)^{1/4}x\|_2^2+\|(I+B^*B)^{1/4}y\|_2^2 .
\]

The two weighted constant potentials \(bNZ\) and \(a_\phi\xi\) span the
kernels. The means \(\langle vZ\rangle\) and \(\langle\xi\rangle\) are
conserved by periodic integration. The identity in each spectral
weight gives the kernel a positive norm. Coupled range and harmonic
reconstruction remain part of the full system.

## Quantitative equivalence

Use \(\|f\|_{H^2}^2=\|f\|_2^2+2\|Df\|_2^2+\|D^2f\|_2^2\).
Periodic integration and Poincaré give
\(\|Df\|_2\le\nu^{-1}\|P f\|_2\). The divergence identity then gives

\[
 \|f\|_{H^2}\le\|f\|_2+C_P\|P f\|_2,\qquad
 C_P=(1+\sqrt2)/\nu+\|DV_\Delta\|_\infty/\nu^2 .
\]

For the \(x\) graph norm use \(m=r,o=s\), and for \(y\) use \(m=s,o=r\).
Set \(G_m(f)=(\|f\|_2^2+\|oP(mf)\|_2^2)^{1/2}\). Then

\[
 \alpha_m\|mf\|_{H^2}\le G_m(f)\le\beta_m\|mf\|_{H^2},
 \quad
 \alpha_m=(\|m\|_\infty+C_P/\inf o)^{-1},\quad
 \beta_m=(\inf m)^{-1}+\|o\|_\infty
 (\|V_\Delta\|_\infty+\|DV_\Delta\|_\infty).
\]

Consider \(K_f(t)^2=\inf_{f=f_0+f_1}(\|f_0\|_2^2+t^2G_m(f_1)^2)\).
For one spectral value \(\sigma\) of the graph norm operator the minimum
is \(t^2\sigma^2/(1+t^2\sigma^2)\) times the squared projection.
Integrating \(K_f(t)^2/t^2\) on \(t>0\) therefore gives \(\pi/2\) times
the corresponding energy summand. The same integral in the \(H^2\)
graph gives \(\pi\|mf\|_{H^1}^2/2\). The two graph bounds and
\(\|mf\|_2/\|m\|_\infty\le\|f\|_2\le\|mf\|_2/\inf m\)
give the comparison below by rescaling \(t\) in each integral:

\[
 \frac{\alpha_m}{\|m\|_\infty}\|mf\|_{H^1}^2
 \le \|(I+B_m^*B_m)^{1/4}f\|_2^2
 \le\frac{\beta_m}{\inf m}\|mf\|_{H^1}^2,
\]

where \(B_r=B^*\) and \(B_s=B\). In the original fields \(rx=bNZ\) and
\(sy=a_\phi\xi\). For either multiplier \(j=bN,a_\phi\), the product bound
is \(\|jf\|_{H^1}\le(\|j\|_\infty+C_e\|Dj\|_2)\|f\|_{H^1}\) with
\(C_e=(\sum_{n\in\mathbb Z}(1+n^2)^{-1})^{1/2}\). Applying the same
expression to \(1/j\) gives the lower bound in the original pair.
The material-domain construction supplies the spatial coefficients for
compatible supplied states. The rate is \(H^1\) and the positive mass
is a smooth function of the local data on its certified branch.

## Controls and next calculation

The executable and separate trigonometric audit pass 12/12 and 8/8.
In the artificial Fourier controls the inverse mass's \(H^2\) norm grows
from 1.0606602 to 3.5440139 while its \(H^1\) norm stays below 1.013.
The relative discrete generator/energy commutation defect is below
\(10^{-12}\). The continuum norm bounds follow from the argument above.

The next calculation is the time variation of this energy on the
physical domain. The moving mass rate must come from the force Legendre
map and the actual constrained generator. Spatial bounds at a supplied
slice give no bound on that rate along evolution. The differentiated
constraints, mixed terms, advection, source and physical domain
persistence remain open. Review DEFERRED. physics_pass=false.
gate_effect=NONE.

- [Calculation receipt](../../../Analysis/MasterTests/outputs/rtau_frozen_fast_graph_energy_v1_20261128/receipt.json)
- [Independent control receipt](../../../Analysis/MasterTests/outputs/rtau_frozen_fast_graph_energy_audit_v1_20261128/receipt.json)
