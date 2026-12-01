# A09.2 strong reference velocity of the exact prepared root

30 November 2026. This calculation encloses the action velocity at the
prepared state in the strong reference norm of the planar evolution
proof. It includes the original lapse flux, clock-momentum
mean rate and adapted gauge drift. The enclosure is an input to the
relative Galerkin rate estimate. Uniform constants on a neighborhood
and a certified time of residence still require calculation.

## Canonical and auxiliary action rates

Use the [exact prepared spatial caps](RES001_RTAU_PREPARED_SOBOLEV_CAPS_V1_REPORT_2026-11-30.md)
on the 32 root cells. The original trigonometric data carry the certified
second-derivative correction. The third through fifth shift jets are
enclosed by the symmetric intervals from those caps. This retains the
exact periodic root with its uncertainty in the continuation data.

Write \(L\) with \(N,N_z\) treated as independent slots, and let
\(\bar L\) be its clock-gauge evaluation at \(N=e^{-\beta\psi}\) and
\(N_z=-\beta N\psi_z\). Compute the canonical rate as
\(\dot\pi_i=\bar L_{q_i}-D_z\bar L_{D_z q_i}\). The ordinary slots carry
their full local and divergence terms. The clock derivatives are
\[
 \bar L_\psi=L_\psi-\beta N L_N-\beta N_z L_{N_z},\qquad
 \bar L_{\psi_z}=L_{\psi_z}-\beta N L_{N_z}.
\]
The raw lapse and gradient partials are also needed separately for
\(E_N=L_N-D_z L_{N_z}\). The velocity of the auxiliary field is given
by its exact elliptic relation at the prepared instant,
\[
 Z=-a^{-2}(\psi_{zz}+\lambda_z\psi_z),\qquad
 \dot Z=-2\dot\lambda Z-a^{-2}
   (\dot\psi_{zz}+\lambda_z\dot\psi_z+\dot\lambda_z\psi_z).
\]
Here \(a=e^\lambda\). Using the raw auxiliary velocity slot in the
action derivative would omit this differentiated spatial relation.

## Density rate and both compensation terms

Use \(v=\sqrt h\), \(M=Nv\), \(p=(\dot\psi-S^z\psi_z)/N\), and
\(s=\psi_z\). The [original clock current](RES001_R4C1_RTAU_CLOCK_FLUX_V1_REPORT_2026-11-01.md)
and the [lapse Euler identity](RES001_R4C1_RTAU_CLOCK_IDENTITY_V2_REPORT_2026-11-01.md)
give \(I=M\rho=N E_N\) and \(\dot I=D_z(I S^z+M F^z)\).
At the prepared diagonal metric this flux is
\[
 F^z=bNa^{-2}[Z D_zp+Z K_c s-pD_zZ],\qquad
 K_c=\mathrm{tr}K-2K^z{}_z
   =\frac{\dot\lambda-S^z\lambda_z+D_zS^z}{N}.
\]
The shift-gradient and expansion portions remain in the flux. This
uses the actual raw initial metric and metric rate. It imposes no
conformal restriction on later states or variations.

On the actual auxiliary row the [other-action dictionary](RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md)
is \(\Sigma=\rho+E+bZ^2/2\), where \(E=p F_p-F\) for the specified
clock force function. Compute its rate using the canonical momentum,
\[
 \dot E=\frac{p}{v}(\dot\pi_\psi-\pi_\psi\dot v/v)
          -F_q\dot q-F_s D_z\dot\psi,\qquad
 \dot\Sigma=\dot I/M-\rho\dot M/M+\dot E+bZ\dot Z .
\]
The (F_q) partial holds proper \(p,s\) fixed. At the prepared rate
its contraction uses the conformal scale and all three independent
frame velocities. The force derivatives retain the norm-cubed
term on the positive branch. The expression eliminates the proper
clock acceleration by differentiating the Legendre identity.

The anchored corrected source rate in the adapted coordinate is the
pullback of
\[
 \dot\Sigma^{\rm ad}-cP_z(\xi_z^{\rm ad})-\alpha D_z\dot\psi^{\rm ad},
 \qquad c=K_c s/v,\quad \alpha=-(pF_{ps}+F_s).
\]
Here \(\xi_z^{\rm ad}=J\dot\pi_\psi^{\rm ad}\) expresses the adapted
momentum density rate in the original integration variable before
applying its old-normalized primitive. The primitive has the old
mean zero and derivative \(\xi_z^{\rm ad}-\langle\xi_z^{\rm ad}\rangle_z\).
Its value is bounded using the normalized periodic kernel with
\(L^1\) norm \(\pi/2\). Its derivative and second derivative use the
actual source and its mean interval. The gradient compensation written
with \(D_z\) equals \(J\alpha D_x\dot\psi^{\rm ad}\). Both parts thus
use the frozen normalization of the nonlinear chart at the anchor.

## Adapted rate and the reference norm

Use the [original adapted gauge](RES001_R4C1_RTAU_SPATIAL_GAUGE_V1_REPORT_2026-10-31.md)
with \(J=a/\bar a\) and \(w=\partial_t x/J\). The exact weighted
average \(R_2=\langle a\cos 2z\rangle_z/\bar a\) sets
\(m=\dot{\bar a}/\bar a=H+R_2/31000\). The drift satisfies
\(w_z=\dot\lambda-m-\lambda_z w\) with the registered origin and
periodicity. The integral of the weighted forcing from zero bounds
its value over the circle, and its positive-order jets follow by
the displayed equation. The uniform \(H\) cancels in that forcing.

For a configuration slot with factor \(J^r\) and its paired canonical
momentum density, the adapted rates are
\[
 \dot q^{\rm ad}=J^r(\dot q-wD_zq+r w_z q),\qquad
 \dot\pi^{\rm ad}=J^{-1-r}(\dot\pi-wD_z\pi-(1+r)w_z\pi).
\]
Scalar material, clock and auxiliary fields have \(r=0\). The frame
longitudinal slot has \(r=1\) and the metric slots with one or two
longitudinal indices have \(r=-1,-2\). Use
\(\dot h_{xx}^{\rm ad}=\dot h_{yy}^{\rm ad}\) and
\(\dot h_{xy}^{\rm ad}=0\) at this preparation, so the two free
transverse metric gradients have zero rate at the anchor. The actual
longitudinal modulus rate is \(2\bar a^2 m\). Other independent slots
and all original mean partners are included.

Use the componentwise normalized Sobolev norms in the fixed adapted
coordinate and Euclidean norms for finite partners. Denote the bounds
for the ordinary configuration and momentum groups by \(C_q,C_\pi\).
For the ordinary source, the gradient rate is bounded by \(C_q\),
and the free momentum rate by \(C_\pi\). The finite configuration
means and moduli contribute at most one extra \(C_q\). The fixed
original normalized weights for the eliminated momentum means have
operator sup norm less than two, so those rates contribute at most
\(2C_\pi\). The ordinary zero modes are retained inside their Sobolev
norms or as orthogonally split finite means. The clock mean is bounded
by the clock configuration norm, and the low fast modes by the
unpartitioned fast \(H^3\) norms. In the nonlinear reference chart
the finite repair has \(Dg(0)=0\), since the original rates satisfy
the linearized residual and two charge constraints. Thus the sum
of the field group bounds plus \(C_q+2C_\pi\) bounds \(\|F(0)\|_\mathcal Y\).

## Numerical bounds and remaining duration calculation

All group caps are rounded upward from exact dyadic bounds on the
32-cell integration. The finite partners are included in the last row.

| Prepared instantaneous rate | Norm | Upper cap |
|---|---|---:|
| Ordinary configuration | \(H^3_x\) | 3.173880 |
| Ordinary canonical momentum | \(H^2_x\) | 2.793076 |
| Clock configuration | \(H^4_x\) | 0.200013 |
| Clock canonical momentum | \(H^3_x\) | 0.406186 |
| Auxiliary field | \(H^3_x\) | 0.005659 |
| Anchored corrected density | \(H^2_x\) | 1.143789 |
| Full strong reference velocity | \(\mathcal Y\) | 16.482631 |

The exact final cap is \(276532657/16777216\). The clock-momentum
mean-rate magnitude is bounded above by 0.083195 and the coordinate
drift magnitude by 0.000229. These use the exact prepared root and its
uncertainty. They are instantaneous bounds in the declared control
units.

The [frozen specification](RES001_RTAU_PREPARED_STRONG_RATE_V1_SPEC_2026-11-30.md),
[outward calculation](../../../Analysis/MasterTests/outputs/rtau_prepared_strong_rate_v1_20261130/receipt.json)
and [separate symbolic audit](../../../Analysis/MasterTests/outputs/rtau_prepared_strong_rate_audit_v3_20261130/receipt.json)
give 4/4 and 7/7 checks with 941 and 943 inputs. Both replayed exactly.
The first two audit attempts had stale references to the slope symbol
in the lapse fixture. Their sources and private logs are preserved.
The corrected fixture checks both lapse chain terms, the differentiated
auxiliary equation, tensor and density transport, the Legendre density
identity and the original primitive mean.

To use this result in the [residence proof](RES001_RTAU_PLANAR_LOCAL_EXISTENCE_V1_REPORT_2026-11-30.md),
evaluate the uniform strong bound for the prepared Galerkin projection
and a positive-radius compatible chart. The chart task requires its
projected trace/auxiliary inverse and four original residual pivots
over the same neighborhood. The spatial caps and force-input margin
are available from the prepared-data owner. The quantitative evolution
and signed-response error constants, finite-time interval, uniqueness
and physical EFT validity remain open. Review DEFERRED,
`physics_pass=false`, `gate_effect=NONE`.
