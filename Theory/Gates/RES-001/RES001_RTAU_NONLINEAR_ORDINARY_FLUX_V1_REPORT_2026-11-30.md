# A09.2 nonlinear ordinary flux and conditional higher energy

30 November 2026. The full reconstructed ordinary flux has an exact
\(H^3\) remainder before differentiation, on a supplied smooth compatible
branch with balanced fast \(H^3\) data. The moving trace terms enter the
ordinary system at \(H^2\). This completes the conditional nonlinear
ordinary \(H^2\) estimate left open by the
[general planar Ward result](RES001_RTAU_GENERAL_ORDINARY_HIGHER_WARD_V1_REPORT_2026-11-30.md).

R-tau remains unadopted. The full coupled mixed tangent estimate, existence
and uniform physical interval remain open. Review is deferred,
\(\mathrm{physics\_pass}=\mathrm{false}\), and gate effect is none.

## The two spatial primitives from the original equations

Use the fixed adapted periodic chart of the
[material and shift owner](RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md),
with \(D=\partial_z\), \(\mathcal T=\partial_t-S^zD\), metric volume \(v\)
and inverse metric \(H\). Assume \(q_o\in H^3,\pi_o\in H^2\),
\(S\in H^3\), and the positive balanced clock branch. The auxiliary
inversion gives \(s=D\psi\in H^3\). The positive lapse and its
original normalization are retained. For the bounded chart all
constitutive inverses and section denominators have positive margins.

Let \(J\) be the actual coefficient of \(DS\) in the ordinary Lie rate.
The full momentum constraint is
\[
 c=J^\mathsf T\pi_o,\qquad
 Dc=e_z(\pi_o\cdot Dq_o+\pi_\psi D\psi).
\]
The clock scalar supplies no term in \(c\), but supplies momentum on
its right-hand side. That source is \(H^2\) and lies in the original
periodic range. The zero mode of \(c\) is carried by the reconstructed
momenta. The three eliminated metric momenta are recovered using the
invertible block \(h\,\mathrm{diag}(1,1,2)\) of \(J^\mathsf T\).

For the [normalized other-action identity](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md),
write \(\kappa=H^{zz}\), \(P_\perp^{ij}=H^{ij}-H^{iz}H^{zj}/\kappa\),
\(C_h=-M_P^2\kappa P_\perp/2\), and \(b_i=\gamma H^{iz}/v\). The weak
curvature flux is \(-v\kappa P_\perp:Dh\). Expanding the improvement
\(D(\gamma H^{iz}\pi_{V^i}-M_P^2\,\mathrm{curvature\ flux}/2)\)
inside the normalized identity gives
\[
 \Sigma=C_h:D^2h-b\cdot D\pi_V+L_\Sigma(q_o,Dq_o,\pi_o),\qquad
 g=C_h:Dh-b\cdot\pi_V .
\]
Here \(L_\Sigma\) contains the Legendre expression, first-gradient
terms and derivatives of improvement coefficients. All its arguments
are at least \(H^2\) and the actual ordinary Legendre inverse is smooth
on the bounded branch. In particular \(L_\Sigma\in H^2\) and
\[
 Dg=\Sigma-L_\Sigma+(DC_h):Dh-(Db)\cdot\pi_V.
\]
The previous Ward density estimate supplies \(\Sigma\in H^2\) for
compatible \(H^2\) initial density on the stronger supplied branch.
The density is the normalized other-action coordinate. Physical dust
density has its own reconstruction. Both identities therefore give
\(c,g\in H^3\), with bounds controlled by their retained means and the
\(H^2\) norms of the displayed derivatives. The means are already
bounded by the lower canonical data. No extra range projection is used.

## Exact ordinary flux before divergence

Let \(E\) embed the nine retained ordinary slots, \(X=Dq_F\),
\(u=\mathcal T q_F\), and \(w\) be the embedded three spatially
constant metric modulus rates. The weighted periodic metric
reconstruction determines those rates from the material metric
velocity and retains the harmonic shift. Let
\(U=Eu+w+J\nu\), \(\nu=-DS\). The
[actual derivative sectors](RES001_RTAU_NORMAL_FORM_TIME_DRIFT_V1_REPORT_2026-11-14.md)
are quadratic in \((U,EX)\) with field-dependent coefficients. Lapse
and lapse-gradient terms are included in the coefficients and
affine terms. Their coefficients are \(H^3\) on the supplied
branch, since the lapse gradient uses \(s\). The force and
regulator terms have no ordinary velocity or gradient columns.
With material momentum and spatial flux
\[
 \pi_o=A U+BEX+r,\qquad \Phi=B^\mathsf T U+GEX+k ,
\]
set \(K=J^\mathsf T A J\) and \(L=JK^{-1}\). Exact solution of
\(J^\mathsf T\pi_o=c\) gives
\[
 U=Eu-LJ^\mathsf T(AEu+BEX)+U_0,\qquad
 U_0=(I-LJ^\mathsf T A)w+L(c-J^\mathsf T r).
\]
In particular \(U_0\in H^3\). The reduced coefficients and offsets are
\[
 \begin{aligned}
 M_o&=E^\mathsf T(A-ALJ^\mathsf T A)E,&
 C_o&=E^\mathsf T(B-ALJ^\mathsf T B)E,\\
 G_o&=E^\mathsf T(G-B^\mathsf T LJ^\mathsf T B)E,&
 r_P&=E^\mathsf T(AU_0+r),\quad r_\Phi=E^\mathsf T(B^\mathsf T U_0+k).
 \end{aligned}
\]
Then \(P=E^\mathsf T\pi_o=M_ou+C_oX+r_P\) and
\(\Phi_F=E^\mathsf T\Phi=C_o^\mathsf T u+G_oX+r_\Phi\).
These formulas reconstruct the flux at fixed shift in the original
Euler rows. They use the same action and neither vary a gauge-frozen
action nor set the modulus rates to zero.

Choose a local moving frame \(L_F\) for the kernel of \(C_h\) on the
gradient slots and a trace section \(\tau_\star\) with
\(C_h:\tau_\star=1\). Use the corresponding left projection
\(\mathcal R L_F=I,\ \mathcal R\tau_\star=0\). The exact gradient
reconstruction is \(X=L_F F+\tau_\star(b\cdot P_V+g)\), \(F=\mathcal R X\).
With \(Y=(F,P)\), the parts of \(u,\Phi_F\) that are linear in \(Y\)
are the previous Ward principal operator's fluxes. The remaining terms are
\[
 r_u=-M_o^{-1}(C_o\tau_\star g+r_P),\qquad
 r_{\Phi,1}=C_o^\mathsf T r_u+G_o\tau_\star g+r_\Phi .
\]
They are genuinely \(H^3\) by the two primitive identities and
the \(H^3\) coefficient algebra. Substituting only a pointwise lower
bound for the original constraint currents would lose this derivative.

## Conditional ordinary estimate

The exact projected gradient and momentum equations are
\[
 \mathcal T F=\mathcal R D u+(DS^z)F+(\mathcal T\mathcal R)X,\qquad
 \mathcal T P=-D\Phi_F+E^\mathsf T L_{q_o}+(DS^z)P .
\]
The Euler source is at fixed \(q_{o,t},Dq_o,S,DS\) in the canonical
formulation. The force and regulator contributions are included,
with the actual auxiliary gradient appearing locally as
\(-(\partial_{q_o}d)s\,DZ\). No derivative of \(DZ\) enters the ordinary
flux. The solved material and gauge rates give \(q_{o,t}\in H^2\),
so \(\mathcal T\mathcal R\in H^2\). The projected local Euler source,
coefficient derivatives and derivatives of the two \(H^3\) flux
remainders are in \(H^2\). The pointwise stationary-complement
change of basis contributes its spatial and material derivatives
at the same order. It leaves the stationary coordinate in the system.

Thus on the positive Ward neighborhood the represented system is
\(Y_t=A_oDY+R_o\) after the stationary-complement compensation, with
\(R_o\in H^2\). For its positive symmetrizer \(H_o\) set
\(E_{o,2}=\sum_{j=0}^2\langle D^jY,H_oD^jY\rangle\).
With a lower eigenvalue margin \(m>0\), periodic integration by parts
and the one-dimensional Sobolev commutator give
\[
 \dot E_{o,2}\le C_o^{\rm en} E_{o,2}
      +2\|H_o\|_\infty m^{-1/2}\sqrt{E_{o,2}}\|R_o\|_{H^2}.
\]
The coefficient \(C_o^{\rm en}\) is controlled by \(m^{-1}\), the
supplied \(H^2\) flux coefficients, \(H^2\) symmetrizer rates and the
supremum bounds on \(H_o\) and \(D(H_oA_o)\). The weighted and harmonic
zero modes keep their inherited equations. This is an a priori estimate
on smooth compatible supplied evolution. No evolution interval or
numeric residence margin follows from this estimate alone.

## Verification and continuation

The [frozen contract](RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_SPEC_2026-11-30.md)
pins the two reconstructions. The exact direct Legendre/constraint solve
and Schur comparison passed 7/7 with 835 pinned inputs. The separate
nonconstant periodic control passed 5/5 with 837 inputs, including rejection
of omitted trace or shift drift and explicit clock-source and mean checks.
Both receipts replayed byte for byte. These controls check the
reconstruction algebra and derivative identities. The Sobolev estimate
uses the analytic argument above.

Next differentiate the two exact currents and their normalized means
on the mixed time tangent. Test whether the resulting ordinary
flux remainder has \(H^1\) regularity and the complete ordinary forcing
fits the reciprocal mixed-core \(L^2_o\oplus H^1_f\) energy. Retain
both original range conditions and differentiated
gauge reconstruction. Joint bootstrap and physical-domain residence
remain open.
