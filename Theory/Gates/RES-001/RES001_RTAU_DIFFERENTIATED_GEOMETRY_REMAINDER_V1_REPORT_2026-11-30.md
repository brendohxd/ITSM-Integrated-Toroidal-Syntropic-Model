# A09.2 differentiated geometry and paired shift remainder

30 November 2026. Exact planar assembly of the first force row on the
unchanged R-tau action. The paired shift is evaluated before estimating
the physical remainder. The spatial estimate below uses the supplied
stronger background and the indicated reconstruction bounds.

## Nonconformal variation and material rate

Use \(D=\partial_z\), \(v=\sqrt{\det h}\), \(V=v h^{zz}\),
\(L=-v^{-1}D(VD)\), \(s=D\psi\), \(Z=L\psi\). Define
\(m=\delta v/v\), \(n=\delta V/V\) and \(J=Vns\). For arbitrary
planar metric perturbations, including off-diagonal components,
\[
 A=\delta L[h]\psi=-mZ-v^{-1}DJ,\qquad \zeta=L\chi+A .
\]
Let \(T=\partial_t-bD\) with \(b=S^z-v_\phi\). The exact clock row is
\(T\chi=Y+c\chi+F+\sigma s\), where \(F\) is the ordinary raw-clock
term and \(\sigma=\delta S^z\) includes its reconstructed harmonic
part. The two planar log variations under the shift are
\[
 m_g=D\sigma+\sigma D\log v,\qquad n_g=-D\sigma+\sigma D\log V .
\]
The transverse shift Lie terms in the metric drop out of these two
contractions. The shift is included once via
\[
 L(\sigma s)-m_g Z-v^{-1}D(Vn_gs)=\sigma DZ.
\]
This identity uses the linearized clock and metric Lie derivatives
together. In the full-tensor periodic fixture, omitting either partner
leaves a term with leading coefficient \(\pm k^2/4\) at the reference
point. That fixture checks cancellation on a gauge tangent. It supplies
no physical high-mode obstruction on the gauge quotient.

## Exact flux and local terms

After the weighted clock lift, the additional first-row source is
\(L_t\chi+TA+L(F+\sigma s)\). Set
\(\nu=v_t/v\), \(d=D(vb)/v\), \(\widetilde{Tm}=Tm-m_g\) and
\(\widetilde{TJ}=TJ-Vn_gs\). The source is exactly
\[
 -v^{-1}D J_*+R_0,\qquad
 J_*=V_t D\chi+\widetilde{TJ}+dJ+VDF ,
\]
\[
 R_0=-\nu\zeta-(\nu m+\widetilde{Tm})Z-mTZ
     +\sigma DZ+v^{-1}(Dd)J .
\]
The \((Dd)J\) term is required when the material-advection term is
put in divergence form. The clock-lift weighted mean from the previous
calculation stays in the row separately.

For the registered ordinary vector \(o\), write
\(D\delta q=L_o o+R_q\) and
\(\delta h_t-\mathcal L_{\delta S}h=V_o o+R_h\) for the relevant
ordinary projections, with other reconstructed partners carried in the
remainders. If \(F=B\delta q\) and \(n=N_h\delta h\), the ordinary
principal flux coefficient is
\[
 J_o=V B L_o+VsN_h(V_o-b L_h),\qquad L_h=(L_o)_h .
\]
The formula keeps the ordinary derivative in
\(-v^{-1}J_o Do\) and retains \(-v^{-1}(DJ_o)o\) when subtracting that
principal term. At the conformal event \(Q_{\rm aux}=-VsN_h/v\).
To compare with the initial material row, its raw ordinary coefficient
is \(V_{\rm raw}=V_o-S^z L_h\). Indeed, subtracting
\(\mathcal L_{\delta S}h=\delta S^zDh+B_{\rm gauge}D\delta S\)
removes the varied shift, and subtracting \(S^zD\delta h\) removes
the background shift advection. Thus \(V_o-bL_h=V_{\rm raw}+v_\phi L_h\)
and the reverse coefficient has the existing form
\(-h^{zz}BL_o+Q_{\rm aux}V_{\rm raw}+v_\phi Q_{\rm aux}L_h\).

Where \(R_q,R_h\) and the other reconstruction terms have the stated
\(H^1\) bounds, the flux tail \(J_1=J_*-J_o o\) is \(H^1\).
Here \(V_t\in H^2\), \(D\chi\in H^1\), \(d\in H^1\),
and the differentiated local metric term uses \(T(Vs)\in H^1\).
The local tail \(R_1=R_0-v^{-1}(DJ_o)o\) is controlled in \(L^2\)
using \(Dd\in L^2\), \(\widetilde{Tm}\in L^2\) and \(TZ\in L^2\).
For the background \(TZ\), differentiating \(Z=L\psi\) suffices with
\(\psi_t\in H^2\) and \(V_t\in H^2\) on the supplied branch. The original
initial force-pair bounds are scoped to the prepared event. Their
time-dependent continuation is an additional requirement.

The resulting source \(\mathcal R=R_1-v^{-1}DJ_1\) has an \(L^2\)
estimate under those hypotheses. Its divergence part has zero weighted
mean. The exact spatial candidate for a further potential lift is
\[
 G\mathcal R=G R_1+
 P_0\left[(J_1-c_J)/V\right],\qquad
 c_J=\frac{\langle J_1/V\rangle}{\langle 1/V\rangle},
\]
where \(P_0\) is the zero-mean periodic primitive and \(G\) is the
weighted Green inverse from the clock-lift owner. The leftover weighted
mean is \(M_v R_1\). An \(H^2\) spatial bound on this candidate follows
from the \(L^2\) bound on \(\mathcal R\). To use it in the \(H^1\) energy,
derive the rate of the combined source under the actual differentiated
constraints and control the feedback of the lift on the coupled rows.
A sufficient rate estimate is \(\partial_t\mathcal R\in H^{-1}\).
An \(L^2\) remainder estimate by itself leaves \(H^1\) closure open.
Any surviving derivative loss must be tested on physical compatible
probes after this combination.

## Verification and scope

- [Symbolic assembly receipt](../../../Analysis/MasterTests/outputs/rtau_differentiated_geometry_remainder_v1_20261130/receipt.json)
  passed 5/5 checks, including preservation of both shift partners and
  the differentiated principal coefficient.
- [Independent nonconformal audit](../../../Analysis/MasterTests/outputs/rtau_differentiated_geometry_remainder_audit_v1_20261130/receipt.json)
  passed 6/6 checks. It varies the full metric tensor under a periodic
  shift and differentiates a separate perturbed time-dependent fixture.
- Both receipts replayed byte for byte. Stronger-background persistence,
  the complete evolving-domain estimate and the physical time window
  remain open. Review DEFERRED. physics_pass=false, gate_effect=NONE.
