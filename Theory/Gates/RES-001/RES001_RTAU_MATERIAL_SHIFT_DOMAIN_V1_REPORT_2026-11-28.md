# A09.2 · Nonlinear material-velocity neighborhood and \(H^2\) shift

28 November 2026. The actual R-tau Legendre map has a certified
pointwise nonlinear neighborhood around the prepared roots.
It supplies \(H^1\) material rates from supplied \(H^2\)
configurations and \(H^1\) momenta. The original periodic gauge
map then supplies an \(H^2\) shift and the material rates
required by the neutral-sector energy estimate. A compatible
transverse-momentum sequence shows why these bounds alone cannot
be integrated as an \(H^2\) metric-rate estimate.

## Nonlinear temporal neighborhood

Let \(w=q_t-\mathcal L_S q\), \(d=Dq\), and let \(p=\mathscr P(q,d,w)\)
denote the original canonical densities on the positive dust-clock
branch. The other-sector action is quadratic in its twelve
independent material rates. The clock force has its own scalar
temporal row, and the spatial \(Z\) regulator has no temporal
momentum. No condition \(Z\in H^2\) is used to recover these rates.
All original off-diagonal metric and frame slots are retained.

For example, with \(p_\psi^{\,n}=w_\psi/N\), \(s=D\psi\),
spatial frame \(V\), \(\gamma^2=1+h(V,V)\) and \(e_z\) the
coordinate covector, define
\[
 G=p_\psi^{\,n}V+s\left(h^{-1}e_z+\frac{V V^z}{\gamma+1}\right),
 \qquad Y=h(G,G).
\]
The rest-vector expression equals the original projected force
norm. It gives the actual clock momentum
\[
 \pi_\psi=\sqrt{\det h}\,
  [K_Q\gamma(\gamma p_\psi^{\,n}+V^z s)-3A_{\rm force}\sqrt Y\,h(G,V)] .
\]
This form avoids subtracting large nearly equal temporal terms
when bounding \(Y\). The separate full-action control checks the
material change of shift, original temporal Hessian and
configuration/gradient clock couplings on a nonconformal fixture.

Use the original coordinate and the exact prepared profile at each
enclosed root. The independent pointwise maximum-norm radii are
\(10^{-8}\) for \(q,d,p\) and \(10^{-5}\) for \(w\), relative to
that exact prepared profile. On the sixteen closed root cells, the
interval calculation gives

| Quantity | Certified bound |
|---|---:|
| Minimum metric eigenvalue | \(>0.99984613\) |
| Minimum lapse | \(>0.99997330\) |
| Minimum \(Y\) | \(>1.91712\times10^{-11}\) |
| Minimum clock temporal derivative | \(>2.99929371\) |
| Preconditioned contraction | \(<0.002211185\) |
| Velocity self-map margin | \(>9.79984\times10^{-6}\) |
| Temporal inverse Euclidean norm | \(<21.683946\) |
| \(\|\mathscr P_q\|\), Frobenius | \(<2.413533\) |
| \(\|\mathscr P_d\|\), Frobenius | \(<0.088228\) |

The cell constant in the iteration is the midpoint inverse of the
enclosed temporal Jacobian, verified by its full interval residual.
The true reference value is the exact prepared velocity. The
self-map estimate uses the uncertainty in all three inputs
\(q,d,p\). The strict margin proves existence and uniqueness of
the local pointwise branch throughout the stated input radii.
Compatible cell branches agree where their root-centred velocity
boxes coincide. These are neighborhood bounds around the prepared
profiles, with time persistence a separate requirement.

Differentiating the actual nonlinear Legendre identity gives
\[
 D w=\mathscr P_w^{-1}(D p-\mathscr P_q D q-\mathscr P_d D^2q),
\]
and hence, in the original normalized coordinate,
\[
 \|Dw\|_2\le21.683946
   \big(\|Dp\|_2+2.413533\|Dq\|_2+0.088228\|D^2q\|_2\big).
\]
The material \(L^2\) norm is bounded by \(3.183153\) in the
pointwise neighborhood. These estimates concern the full rates,
including the lapse-dependent coefficients.

## Periodic reconstruction on the common spatial domain

Use the
[general planar gauge owner](RES001_RTAU_PLANAR_GAUGE_DOMAIN_V3_REPORT_2026-11-19.md)
in a fixed adapted coordinate. For \(q\in H^2\) and free
canonical momentum in \(H^1\), the original longitudinal
source \(j=\sum p_f Dq_f\) and frame term
\(\ell=-V^z p_{\rm frame}\) are in \(H^1\) by its periodic
algebra. At the original range condition, the periodic momentum
inverse therefore gives all reconstructed momenta in \(H^1\).
Its independent mean slots remain present.

Let \(b=(w_{xz},w_{yz},w_{zz})\), \(W=\operatorname{diag}(1,1,2)\),
\(R=W^{-1}\) and \(K=h^{-1}\). In the adapted planar gauge
the three metric slots are constant in space, with physical
rate constants obtained from
\[
 d_*=\langle K\rangle^{-1}\langle K R b\rangle,\qquad
 DS=K(d_*-R b),\qquad
 S=D^{-1}(DS)+S_{\rm harm}(t).
\]
This uses \(W h\) in the metric Lie rate. The weighted constant
is necessary for periodicity, and the harmonic velocity stays
independent. With \(h\ge\kappa I\) and \(L_h=\|Dh\|_\infty\),
the mean-free shifted part satisfies
\[
 \|S-S_{\rm harm}\|_{H^2}
 \le(\sqrt3/\kappa+L_h/\kappa^2)\|R b\|_2
       +\kappa^{-1}\|R Db\|_2 .
\]
Passing between the original and fixed adapted coordinates
retains the Jacobian \(J\) and the original tensor factors
\(T_q\) and \(T_p=(J T_q)^{-1}\).
Spatial derivatives use \(D_{\rm adapted}=J^{-1}D\).
the second derivative is \(J^{-2}D^2-J^{-3}(D J)D\)
on the transformed components. Their smooth bounded fixed
coefficients preserve the stated Sobolev orders.

With \({\cal D}_t=\partial_t-S^zD\), the clock satisfies
\({\cal D}_t\psi=w_\psi\), and the metric satisfies
\[
 {\cal D}_t h_{ij}=w_{ij}+\delta_{iz}h_{jk}DS^k+
                               \delta_{jz}h_{ik}DS^k .
\]
These rates are \(H^1\) under the common supplied-state bounds,
which furnishes the material log rates in the
[neutral-energy estimate](RES001_RTAU_H2_COEFFICIENT_ENERGY_V1_REPORT_2026-11-28.md).

## Actual obstruction to a direct metric-rate bootstrap

The prepared original profiles have \(h_{xy}=Dh_{xy}=w_{xy}=0\)
on every cell. A pure \(p_{xy}\) tangent leaves the local momentum
constraint unchanged, since its planar metric Lie coefficient
and \(Dh_{xy}\) vanish. The original \(I\) variation at fixed
configuration is \(-w_{xy}\delta p_{xy}=0\); its spatial improvement
depends on frame momenta, which stay fixed. The auxiliary row,
U(1) charge, original means and charge-frame witnesses are
unchanged. Thus \(\delta p_{xy}=\epsilon\sin(nz)/n\) is an
allowed initial linear tangent with uniformly bounded \(H^1\)
norm. It is not a nonlinear perturbed background.

The actual full temporal inverse has
\((\mathscr P_w^{-1})_{xy,xy}\in[1.98544611,2.01454750]\)
on the prepared root box. Use the weaker lower bound \(1/2\)
for the following obstruction.
The shift contributes no transverse \(xy\) rate for this tangent
at the event. The \(n\)-th sine coefficient of the material
velocity therefore gives the lower bound
\[
 \|\delta w_{xy}\|_{H^2}
    \ge \frac{\epsilon(1+n^2)}{2\sqrt2\,n}.
\]
There is no bounded \(H^1_p\)-to-\(H^2_{\dot h}\) kinematic map
even on these compatible tangents. The metric momentum and
configuration equations must be estimated together. This
derivative-order obstruction establishes no growing time mode.

## Evidence and remaining work

- [Frozen specification](RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_SPEC_2026-11-28.md).
- [Calculation](../../../Analysis/MasterTests/rtau_material_shift_domain_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_material_shift_domain_v1_20261128/receipt.json).
  11/11 checks, 657 source pins and byte-identical replay.
- [Original-action and high-mode audit](../../../Analysis/MasterTests/audit_rtau_material_shift_domain_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_material_shift_domain_audit_v1_20261128/receipt.json).
  9/9 checks, 659 source pins and byte-identical replay.

Next derive the coupled highest-order energy using actual metric,
frame, condensate and force evolution on the reconstructed domain.
The pointwise branch and spatial regularity estimates do not
certify that all variables remain bounded within this neighborhood
on any positive time interval. Review DEFERRED. physics_pass=false.
gate_effect=NONE.
