# A09.2 weak rate of the ordinary geometry potential

30 November 2026. The actual differentiated trace and momentum
constraints give a conditional \(H^1\) rate for the normalized
potential of the first force row's metric and ordinary-clock
remainder. This composes the two constraint rate estimates in the
ordinary Legendre row. The combined potential inverse and complete
second force row remain separate.

## Ordinary material Legendre row

Let \(U=q_t-\mathcal L_S q\) be the material field rate and use the
ordinary canonical Legendre map \(\mathscr P(q,Dq,U)\). This uses the
original coordinate density, lapse and field-dependent spatial Lie
map. Write
\[
 A=\mathscr P_U,\quad B_m=\mathscr P_{Dq},\quad C_m=\mathscr P_q,
 \qquad
 \delta U=A^{-1}(\delta\pi-B_m D\delta q-C_m\delta q).
\]
The material field rate variation is
\(\delta U=\delta q_t-\mathcal L_S\delta q-\mathcal L_{\delta S}q\).
In the separated ordinary rows \(\delta U\) uses the nonauxiliary
ordinary inverse. The clock's own kinematic row remains separate.

For the ordinary principal vector \(o\) use the actual leading free
configuration and momentum injections
\[
 D\delta q=L_o o+r_q,\qquad \delta\pi=L_p o+r_p
\]
in these ordinary Legendre slots. The first injection keeps the
moving curvature-kernel free gradient and the entire frame derivative
row, with the compensated trace and derivatives of embeddings in
the tail. The second uses the original canonical momentum constraint
and its transported means. All fixed-coordinate or transformed
modulus derivatives are included in the free slots and reconstruction.
The preceding owners give \(r_p,r_q\in H^1\) and their rates in
\(L^2\) when the supplied weak rates and mean derivatives hold.
The same bounds apply to a clock gradient entering a lower slot
since \(\chi\in H^2\) and \(\chi_t\in H^1\).

Thus \(\delta U=U_o o+r_U\), where \(U_o=A^{-1}(L_p-B_m L_o)\) and
\[
 r_U=A^{-1}(r_p-B_m r_q-C_m\delta q),
\]
\[
 r_{U,t}=A^{-1}
 [r_{p,t}-B_m r_{q,t}-(B_m)_t r_q
        -C_m\delta q_t-(C_m)_t\delta q-A_t r_U] .
\]
The moving inverse term follows from differentiating \(A r_U\).
The \(H^1\) spatial multiplier and at least \(L^2\) coefficient-rate
bounds suffice for \(r_{U,t}\in L^2\). Retaining the new
curvature-based gradient injection is necessary when evaluating
\(U_o\) on a general mixed metric.

## Combined flux and local part in the material split

Use \(D=\partial_z\), \(v=\sqrt{\det h}\), \(V=vh^{zz}\), and
\(L=-v^{-1}D(VD)\). Define \(M=\partial_t-SD\) on scalars and
\(M_w=M-w DS\) on a planar weight \(w\). Write \(e=-v_\phi\),
\(T=M-eD\), \(s=D\psi\), \(Z=L\psi\), \(u=M\psi\),
\(\theta=M_1v/v\), and \(\upsilon=M_{-1}V/V\).
Keep \(\sigma=\delta S^z\) with its original harmonic part.
For \(m=\delta v/v\), \(n=\delta V/V\), \(J=Vns\), the metric source is
\(A_h=\delta L[h]\psi=-mZ-v^{-1}DJ\).

Let \(k=\delta h\), \(H=h^{-1}\) and
\(U_h=h_t-\mathcal L_S h\). The volume and stiffness rate variations
are the full material Legendre metric variations
\[
 \delta\theta=\tfrac12\operatorname{tr}(H\delta U_h-HkH U_h),\qquad
 \delta\upsilon=\delta\!\left[\theta-(H U_h H)^{zz}/h^{zz}\right],
 \qquad \delta H=-HkH .
\]
Their principal contractions on \(\delta U_h\) are the log-volume
and log-stiffness rows, since \(\theta,\upsilon\) are the directional
log derivatives in the material rate. In particular if
\(n=N_hk\), the derivative-in-\(\delta U_h\) part
of \(\delta\upsilon\) is \(N_h\delta U_h\).
Equivalently
\(\delta\theta=Mm-D\sigma-\sigma D\log v\) and
\(\delta\upsilon=Mn+D\sigma-\sigma D\log V\).
These identities keep the paired metric and clock shift terms together.

With \(F=B_\chi\delta q\) the remaining raw clock response and
\(d_e=D(ve)/v\), the exact identity is
\[
 T A_h+L(F+\sigma s)=-v^{-1}D J_*+R_*+\sigma DZ ,
\]
\[
 \begin{aligned}
 J_*&=VnDu+Vs\,\delta\upsilon+(\upsilon-\theta+d_e)J
                      -eDJ+VDF,\\
 R_*&=-mTZ+(eDm-\delta\theta)Z+(Dd_e-D\theta)J/v .
 \end{aligned}
\]
The background \(L_t\chi\) and background shift commutator
were combined in the material geometry owner. They are not included
again in this source. The paired perturbed shift leaves \(\sigma DZ\)
directly in \(H^1\) from \(\sigma\in H^1\) and the supplied \(Z\in H^3\).
Its time derivative is not needed for this lift.

For \(L_h\) the metric part of \(L_o\) and \(U_{o,h}\) the metric part
of \(U_o\), retain the reverse flux coefficient
\[
 J_o=V B_\chi L_o+VsN_h(U_{o,h}-e L_h) ,
\]
where the first term uses only the slots in \(D F\).
The reverse derivative \(-v^{-1}J_o Do\) stays in the principal
operator. Define \(J_1=J_*-J_o o\) and
\(R_1=R_*-v^{-1}(DJ_o)o\). The coefficient gradient
\(-v^{-1}(DJ_o)o\) remains in the local source.

## Weak time estimate and normalized inverse

On the supplied stronger background the principal coefficients in
\(J_o\) are \(H^2\) with rates in \(H^1\). Use the same weak perturbation
rates as the momentum and trace owners, and \(o_t\in H^{-1}\)
for the local reverse coefficient. Higher background coefficient
rates used below are controlled by the material acceleration and
exact clock current. In particular \(u\in H^2\) and \(Mu\in H^1\)
from the Legendre clock relation and its canonical \(\pi_\psi\) rate.
With the material commutators \(L_1=[M,L]\), \(L_2=[M,L_1]\),
\[
 MZ=L u+L_1\psi,\qquad M^2 Z=L Mu+2L_1u+L_2\psi .
\]
These give \(TZ\in L^2\) and \((TZ)_t\in H^{-1}\), using
\(Z_t\in L^2\), \(e\in H^2\) and \(e_t\in H^1\) for the relative
advection terms.

Expanding \(DJ\), \(D F\) and the material log-stiffness variation
leaves \(J_1\) as a sum of coefficient multiples of \(r_p,r_q,r_U\)
and \(H^1\) configuration perturbations. For the differentiated
tails, the terms with \(Du_t,(D B_\chi)_t,D(e_t)\) are \(L^2\)
background factors multiplying \(H^1\) perturbations. The weak
rate estimates give \(J_1\in H^1\), \(J_{1,t}\in L^2\).
In \(R_1\) the rates of the local leading coefficients pair with
\(o\in L^2\) using \(L^1\subset H^{-1}\), and those coefficients
themselves are \(H^1\) multipliers on \(o_t\). The rate of \(mTZ\)
uses \(m\in H^1\), \(m_t\in L^2\) and the bound on \((TZ)_t\).
The differentiated \(Dd_e-D\theta\) term uses the \(H^1\) factor
\(J\), and its coefficient without a time derivative is \(L^2\).
Thus \(R_1\in L^2\), \(R_{1,t}\in H^{-1}\).

It follows that
\[
 \mathcal R=R_1-v^{-1}D J_1\in L^2,\qquad
 \mathcal R_t\in H^{-1},\qquad
 \Phi=G\mathcal R\in H^2,\quad \Phi_t\in H^1 .
\]
Here \(G\) is the same weighted periodic inverse with zero ordinary
mean. Its rate includes the moving projection as in the clock and
material geometry owners. The divergence contributes zero to the
weighted mean, so \(L\Phi=\mathcal R-M_v R_1\).
The weighted mean \(M_v R_1\) stays as a local source. Its removal is
not part of the estimate.

## Verification and remaining work

The [symbolic composition](../../../Analysis/MasterTests/outputs/rtau_ordinary_geometry_lift_rate_v1_20261130/receipt.json)
and [independent metric and matrix audit](../../../Analysis/MasterTests/outputs/rtau_ordinary_geometry_lift_rate_audit_v1_20261130/receipt.json)
each passed 5/5 and replayed byte for byte. The audit uses direct
nonconformal metric variation and a separate coupled moving temporal
inverse. It detects a missing relative-advection flux.

This gives the conditional rate of a correction on the supplied
compatible data. Next establish an inverse bound for the simultaneous
clock, background geometry and ordinary geometry changes on that image.
The full second force row and the actual coupled weak-rate hypotheses,
range and charge persistence and physical time window remain open.
Review DEFERRED. physics_pass=false, gate_effect=NONE.
