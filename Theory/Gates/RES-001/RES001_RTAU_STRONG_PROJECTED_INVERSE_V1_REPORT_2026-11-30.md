# A09.2 quantitative strong projected constraint inverse

30 November 2026. The adapted projected constraint operator has an
inverse from \(H^1\times H^2_0\) to \(H^3\times H^4_0\) under the
spatial conditions below. The stronger of the two numerical caps is
\(433087528/3<1.45\times10^8\) in the declared sum norms. The actual
prepared root satisfies its coefficient conditions. The original finite
residuals remain separate equations, and the actual evolution still
requires a duration bound for this neighborhood.

## Prepared trace and clock coefficients

Use the [adapted weak inverse and original means](RES001_RTAU_COMPATIBLE_INVERSE_NEIGHBORHOOD_V1_REPORT_2026-11-30.md).
The 32-cell outward calculation starts from the [exact-root spatial caps](RES001_RTAU_PREPARED_SOBOLEV_CAPS_V1_REPORT_2026-11-30.md),
including the certified third shift jet in the first spatial derivatives
of the trace coefficients. In the original coordinate use the pinned
[other-action expression](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md)
and the independent canonical momentum variables in its lapse
improvement \(F_0\). The ordinary kinetic Legendre variation with
fixed momenta uses the actual raw prepared velocity and shift. It
leaves a local term from the (q,Dq) variation and from
\(\pi\cdot\mathcal L_S(\tau_*f)\).

Write \(\delta F_0=B_f f+B_d D_z f\) for the canonical fixed-momentum
variation, and write the local terms just described as
\(C_f f+C_d D_z f\). The original local trace coefficients are
\[
 a_2=-B_d/M,\qquad
 a_1=(C_d-B_f-D_zB_d)/M,\qquad
 a_0=(C_f-D_zB_f)/M-\Sigma .
\]
The last term is the normalization derivative. The fixed prepared
transverse trace satisfies \(\delta\ln M=f\), with clock fixed here.
Take the two \(F_0\) differentials with \(\delta q=\tau_* f\) and
\(\delta(D_zq)=(D_z\tau_*)f+\tau_*D_z f\). The one-derivative coefficient
caps therefore include the variation of the improvement and its
spatial gradient. For the corrected clock coefficient, evaluate
\(-[pF_{ps}+F_s]\) using the full norm-cubed force on the positive
prepared branch.

In the adapted coordinate the slope coefficient is
\(J a_1+(D_z J)a_2\), and the leading coefficient is \(J^2 a_2\).
The exact prepared leading value is \(-1/\bar a^2\), because the
original coefficient is \(-1/a^2\) and \(J=a/\bar a\). The interval
values overlap this identity on all cells. The adapted compensation is
\(J\alpha\), and the eliminated momentum multiplier \(b_m\) uses the
canonical and density factors of the adapted chart. The following
outward caps are for value and first derivative in the adapted
coordinate.

| Coefficient | Value sup cap | First derivative sup cap |
|---|---:|---:|
| \(a_0\) | 0.609054 | 0.031135 |
| \(a_1\) | 0.002309 | 0.003754 |
| \(b_m\) | 1.738461 | 0.012135 |
| \(\alpha\) | 0.000027955 | 0.000028015 |

## Strong conditions and momentum normalization

Keep the weak coefficient distance \(\delta\le10^{-9}\) and its
adapted projected inverse cap 215. In addition, impose the following
bounds on the supplied spatial coefficients. The \(W^{1,\infty}\)
column bounds the maximum of the value and first derivative norms.

| Coefficient | Norm used | Cap |
|---|---|---:|
| \(a_0,a_1,b_m,\alpha,T_B\) | \(W^{1,\infty}\) | \(10,2,4,1,32\), respectively |
| \(DA\) | \(L^\infty\) | 1 |
| \(H_a=(v_h\tau_*)Z\) | \(H^2\) | \(1/20\) |
| \(G_a=(V_h\tau_*)D\psi\) | \(H^3\) | \(1/20\) |
| \(V^{-1}\) with \(V>0\) | \(H^3\) | 2 |

At the prepared diagonal metric \(v_h\tau_*=v=a^2\bar a\) and
\(V_h\tau_*=V=a^2/\bar a\). The spatial caps for \(Z\) and \(\psi\),
and \(\|v\|_{H^2},\|V\|_{H^3}<2\), yield the two auxiliary
coefficient caps. These metric bounds follow by the first three
derivatives of \(e^{2\lambda}\) in the adapted coordinate.
The eliminated momentum derivative \(T_B\) is bounded using
\(\|D\tau_*\|_\infty\le1,\|\tau_*\|_\infty\le2\) and
the \(H^2\) cap on the adapted ordinary momenta. The normalized
periodic embedding gives \(\|\pi_o\|_\infty,\|D\pi_o\|_\infty<4\).
Including the factor \(\|W\|=2\) gives a bound below 32 for \(T_B\)
and its derivative. The metric and inverse derivative caps for
\(A_*=W^{-1}h_*^{-1}\) follow directly from its diagonal profile.

The prepared diagonal metric and original weights give
\(\|A_*\|,\|\Omega\|<1.01\) and
\(\|\langle\Omega A_*\rangle^{-1}\|<2.01\). Indeed the largest
inverse diagonal pivot is at most \(2(1.001)^3\). The weak distance
preserves \(\|A\|\le1.01\) and gives a moving mean inverse below three.
For
\(P_A k=A[k-\langle\Omega A\rangle^{-1}\langle\Omega A k\rangle]\)
this gives \(\|P_A\|_{L^2\to L^2}<5\). A matrix or row multiplier with
max \(W^{1,\infty}\) cap \(L\) has \(H^1\) multiplier norm at most
\(2L\) by the product rule. Including the constant normalized
momentum term, \(\|P_A\|_{H^1\to H^1}<9\). The bounds preserve the
original weighted mean and apply on the supplied coefficient set.

## Regularity and bounds in the strong inverse

Let \((r,g)\in H^1\times H^2_0\), and set
\(R=\|r\|_{H^1},G=\|g\|_{H^2}\) and
\(W_0=\|f\|_{H^1}+\|\chi\|_{H^2}\) for its weak solution. Then
\(W_0\le215(R+G)\). Write \(F_j=\|f\|_{H^j}\). The exact leading
identity and its weak coefficient drift give \(|a_2^{-1}|\le2\) and
\(|D a_2^{-1}|\le1\). The adapted leading value is constant at the
anchor. In the exact momentum source \(\mathcal M(f,\chi)\) of the
weak inverse owner, the input coefficients \(s_0,s_1,\pi_\psi,T_B\)
have value caps \(5,9,3,17\). The primitive \(P_\rho\) has gain
\(L^2\to H^1\) below three by its mean subtraction and the periodic
Fourier multiplier. Therefore \(\|\mathcal M\|_2\le51 W_0\) and
\(\|\mathcal M\|_{H^1}\le115 W_0\). The latter includes the
\(2\cdot32\) bound on the local \(T_B f\) term.

Solve the trace for \(D^2f\) in its distributional equation and use
the \(L^2\) coefficients to obtain
\[
 F_2\le 2R+[2+2(2+10+4\cdot5\cdot51+1)]W_0
     =2R+2068W_0 .
\]
This first recovery supplies \(Df\in H^1\). Now use the \(H^1\)
coefficient bounds in the same expression for \(D^2f\), including the
full momentum source. The multiplier \(a_2^{-1}\) has \(H^1\) norm
as a multiplier below four. Consequently
\[
 F_3\le 18F_2+4R+33208W_0\le40R+70432W_0
     \le15142920(R+G).
\]
Both recoveries use \(\chi\) at its already available \(H^2\) order.
All constant modes are controlled by the original weak inverse.

For the auxiliary row use the divergence equation directly. With
\(P\) and \(Q_0\) the adapted mean-free primitive and projection,
\[
 B=-P(g+Q_0(H_a f))-Q_0(G_a f),\qquad
 D\chi=V^{-1}(B+c),\quad
 c=-\frac{\langle V^{-1}B\rangle}{\langle V^{-1}\rangle}.
\]
The derivative of \(G_a f\) is integrated exactly. The weighted constant
is fixed by periodicity of the original solution. The periodic
product constants 16 and 32 on \(H^2\) and \(H^3\) follow by applying
Leibniz and \(\|u\|_\infty\le2\|u\|_{H^1}\) to each differentiated
product. In order \(k\) this gives the sufficient algebra bound
\(2(1+4)^{k/2}\). Together with the primitive norm below two, these
give \(\|B\|_{H^3}\le2G+(16/5) F_3\). Positivity gives
\(|c|\le\|B\|_\infty\le2\|B\|_{H^3}\). Integrating the mean-free
clock slope yields \(\|\chi\|_{H^4}\le384\|B\|_{H^3}\).
This yields the full strong sum-norm bound \(18622763784\).
The weak solution is thereby in the strong domain, and uniqueness
follows from the weak inverse. This is a projected inverse with the
original finite compatibility still to be imposed.

## Near-identity stiffness improvement and verification

If \(\|V^{-1}-1\|_{H^3}\le1/100\), use the exact zero mean of \(B\)
to obtain \(|c|\le\|B\|_{H^3}/99\). Multiplication by
\(V^{-1}=1+(V^{-1}-1)\) has \(H^3\) norm at most \(1+32/100\).
The auxiliary bound improves to \(\|\chi\|_{H^4}\le(8/3)\|B\|_{H^3}\).
Combining with the trace estimate gives \(433087528/3\) in strong
sum norm. The prepared root lies in this narrower spatial set:
the value and the first three adapted derivatives of
\(\log V^{-1}=\log\bar a-2\lambda\) are bounded by \(1/2000\),
using \(|D_z^j\lambda|\le1/13000\) and the fixed \(J\) chain.
The exponential gives the corresponding four sup caps on
\(V^{-1}-1\) below \(1/1000\), hence the \(H^3\) cap is below 0.01.

The [frozen specification](RES001_RTAU_STRONG_PROJECTED_INVERSE_V1_SPEC_2026-11-30.md),
[prepared interval calculation](../../../Analysis/MasterTests/outputs/rtau_strong_projected_inverse_v1_20261130/receipt.json)
and [separate trace and periodic flux audit](../../../Analysis/MasterTests/outputs/rtau_strong_projected_inverse_audit_v1_20261130/receipt.json)
give 6/6 and 5/5 checks with 953 and 955 pinned inputs. Both replayed
byte for byte. The audit
checks the improvement and measure terms, the variable-coordinate
slope term and the nonzero weighted auxiliary constant.

This supplies the strong spatial projected inverse in the duration
argument. The next quantitative conditions are the fixed-complement
inverse and residence bounds for the declared coefficient sets along
the actual constrained evolution. Numerical time, uniqueness and
physical EFT validity remain open. Review DEFERRED,
`physics_pass=false`, `gate_effect=NONE`.
