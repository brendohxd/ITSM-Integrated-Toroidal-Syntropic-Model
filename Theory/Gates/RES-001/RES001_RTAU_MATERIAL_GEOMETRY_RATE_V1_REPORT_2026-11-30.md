# A09.2 material rate of the background geometry contribution

30 November 2026. On the supplied stronger branch, the background
geometry term in the first force row can be combined with the shift part
of clock advection before applying the auxiliary inverse. Its potential
has an \(H^2\) spatial estimate and an \(H^1\) rate estimate under the
conditions below.

## Combine the shift and operator rate

Use \(M_w=\partial_t-SD-w(DS)\) for a planar density of weight \(w\),
where \(D=\partial_z\), \(S=S^z\), and \(M=M_0\) is scalar material
differentiation. Denote ordinary periodic averaging by \(\langle\cdot\rangle\).
The volume \(v=\sqrt{\det h}\) has weight \(+1\), the stiffness
\(V=vh^{zz}\) has weight \(-1\), and \(M_1 Df=D M f\) for scalar \(f\).
These statements follow from the full planar tensor variation, including
the transverse shift components in the metric Lie derivative.

Write \(L=-v^{-1}D(VD)\), \(\theta=M_1 v/v\), and \(\dot V_m=M_{-1}V\).
The exact commutators are
\[
 \begin{aligned}
 L_1 f&=[M,L]f=-\theta L f-v^{-1}D(\dot V_m D f),\\
 L_2 f&=[M,L_1]f=(\theta^2-M\theta)L f
   +2\theta v^{-1}D(\dot V_m Df)
   -v^{-1}D((M_{-1}\dot V_m) Df).
 \end{aligned}
\]
In the preceding force-row split, \(b=S+e\) with \(e=-v_\phi\).
The identity \(L_t+[L,bD]=L_1+[L,eD]\) combines the earlier
clock-advection lift and the separate background \(L_t\chi\) term
without changing the underlying row. The relevant additional spatial
potential in this grouping is \(G L_1\chi\), accompanied by its weighted
mean. The advection commutator in the clock part uses \(e\), whose rate
depends on the proper clock and geometry coefficients, and the lapse
source is retained. The perturbed metric term \(A=\delta L[h]\psi\) and
the ordinary and shift reconstruction terms still require separate
composition.

## Control the coefficient rates from the material acceleration

Let \(U=h_t-\mathcal L_S h\) use the original full metric Lie derivative.
Use the actual affine Euler identity \(h_{tt}=a_{0,h}+\mathcal L_{S_t}h\)
from the initial acceleration owner, evaluated on the supplied branch
of the same unreduced action. Then
\[
 (\partial_t-\mathcal L_S)U
     =a_{0,h}-\mathcal L_S h_t-\mathcal L_S U .
\]
In particular the \(S_t\) and \(DS_t\) terms are retained through their
cancellation. The particular acceleration \(a_0\) uses the full temporal
inverse on the positive branch, with the shift-rate coefficient removed
algebraically. For this bound it suffices that \(a_{0,h}\in L^2\). In the
unreduced action row \(a_0=(L_{\dot q\dot q})^{-1}
[L_q-D L_{Dq}-L_{\dot q q}\dot q-L_{\dot q Dq}D\dot q]\), the
spatial differentiations use the supplied \(q,Z\in H^3\),
the reconstructed \(S\in H^3\), and \(\dot q\in H^2\). This gives
at least \(L^2\) for the metric forcing when the original matter and
constraint terms are supplied in \(L^2\) and the positive inverse is
uniformly bounded. The auxiliary coordinate carries no temporal
Legendre row. This argument requires no bound on the second shift rate,
and gives no finite-time bound for the evolving matter reconstruction.

Differentiating the determinant and inverse metric gives
\(\theta=\tfrac12\operatorname{tr}(h^{-1}U)\) and
\(\dot V_m=v[\theta h^{zz}-(h^{-1}U h^{-1})^{zz}]\).
Thus \(\theta,\dot V_m\in H^2\) and \(M\theta,M_{-1}\dot V_m\in L^2\)
under the supplied bounds. Only quadratic first-rate products and the
intrinsic acceleration enter the latter two expressions.

For compatible \(\chi\in H^2,\ M\chi\in H^1\), the source
\(f=L_1\chi\) lies in \(L^2\) and \(M f=L_2\chi+L_1(M\chi)\) lies
in \(H^{-1}\). In \(L_2\chi\), products of two \(L^2\) factors lie in
\(L^1\subset H^{-1}\) on the circle, and the last flux is \(L^2\) because
\(D\chi\in H^1\subset L^\infty\). In \(L_1(M\chi)\) the same conclusion
follows by the divergence and \(H^1\) multiplier bounds. The ordinary
\(\partial_t f\) has the same \(H^{-1}\) order since \(S Df\) is
\(H^{-1}\). These bounds are local in a supplied background norm.

## Weighted inverse and its rate

Let \(M_v f=\langle vf\rangle/\langle v\rangle\) and \(Q_v=1-M_v\). The
clock normalization remains \(\langle\Phi\rangle=0\), \(\Phi=G f\),
with \(L\Phi=Q_v f\). Periodic integration gives
\[
 \partial_t M_v f=M_v(Mf)+C_v(\theta,f),\qquad
 C_v(\theta,f)=M_v(\theta f)-M_v\theta\,M_v f.
\]
Consequently
\[
 LM\Phi=Q_v M f-C_v(\theta,f)-L_1\Phi,\qquad
 \langle M\Phi\rangle=\langle DS\,\Phi\rangle .
\]
The right side of the elliptic row has zero weighted mean because
\(M_v L_1\Phi=-M_v(\theta Q_v f)=-C_v(\theta,f)\). Its \(H^{-1}\)
norm is controlled as above. Inverting yields
\[
 M\Phi=G\!\left(Q_v M f-C_v(\theta,f)-L_1\Phi\right)
       +\langle DS\,\Phi\rangle\in H^1.
\]
The last term is the original periodic normalization rate. The extra
advection \(eD\Phi\) and the fast normalization multiplier times
\(\Phi\) also lie in \(H^1\) since \(\Phi\in H^2\). The first force row
retains \(M_v f=-M_v(\theta L\chi)\).

## Evidence and remaining scope

The [symbolic calculation](../../../Analysis/MasterTests/outputs/rtau_material_geometry_rate_v1_20261130/receipt.json)
passed 7/7. The [independent periodic pullback audit](../../../Analysis/MasterTests/outputs/rtau_material_geometry_rate_audit_v1_20261130/receipt.json)
passed 6/6, including a nonzero shift acceleration and a nonzero
ordinary-mean rate. Both replayed byte for byte. Rule-9 review is deferred.

The next calculation is the actual variation of the material metric
rate and its ordinary reconstruction after retaining the reverse
principal coefficient. The combined potential change still needs
a compatible inverse and feedback bound. Background persistence and the
physical time window remain open. physics_pass=false, gate_effect=NONE.
