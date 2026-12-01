# A09.2 weighted potential in the physical tangent norm

1 December 2026. The complete added weighted force-potential term now
has an \(H^1\) bound in the physical incoming tangent norm on the
certified compatible spatial ball. This uses the actual weak Euler,
dust and constraint current rates on a smooth compatible jet. The
other reconstructed ordinary and second-force terms still require
their own numerical operator bounds.

## Spatial reconstruction and untransformed rates

Use the fixed adapted chart and the original weighted finite partners.
Let \(o,\zeta,\xi\) be the ordinary principal vector and the auxiliary
and clock momentum variations, with
\[
 \mathcal N_\delta=\|o\|_2+\|\zeta\|_{H^1}+\|\xi\|_{H^1}
                    +|\mathfrak m_\delta|.
\]
Include the original clock and momentum means, free configuration
means, metric moduli and prescribed shift harmonics in
\(\mathfrak m_\delta\). The free gradient extraction has a fixed
trace section as in the
[ordinary Ward owner](RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_REPORT_2026-12-01.md).
The finite partners use the same original gauge and clocks.
The projected trace and auxiliary solve uses the
[fixed-adapted inverse bounded by 202](RES001_RTAU_PROJECTED_GREEN_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md).
To form its external source integrate the free gradient with its
original mean, fix the known clock mean, and insert the direct
eliminated-momentum response. The canonical normalized lapse
variation and \(w+T_\xi\xi+\alpha D\chi\) supply the weak
trace target. The auxiliary density variation supplies the \(L^2\)
target. Reconstruct the full momentum and \(\delta\Sigma\)
from the solved trace and clock. This gives
\(\delta q\in H^1,\ \chi\in H^2,\ \delta\pi_o,\delta\Sigma\in L^2\),
with the original range and charge residuals imposed on the physical
tangent. In particular the projected inverse does not discard any
compatibility defect on such a tangent.

Use the [untransformed weak rows](RES001_RTAU_ACTUAL_WEAK_RATE_COMPOSITION_V1_REPORT_2026-11-30.md).
The full local inverse gives \(\delta U\in L^2\) and the canonical
clock gives \(\delta p\in H^1\). The original metric-weighted shift
differential gives \(D\delta S\in L^2\) and \(\delta S\in H^1\) with
its prescribed harmonic. The kinematic rows give
\(\delta q_t\in L^2,\ \chi_t\in H^1\); the original clock and ordinary
Euler rows give \(\xi_t,\delta\pi_{o,t}\in H^{-1}\).
The differentiated auxiliary constraint gives \(\zeta_t\in H^{-1}\).
The ordinary Euler bound applies to all canonical slots before
separating their reconstructed contributions. These steps use
the raw equations and the spatially reconstructed state.

For the other-action density rate use the exact
[normal-clock dust current](RES001_R4C1_RTAU_CLOCK_FLUX_V1_REPORT_2026-11-01.md)
on the original compatible tangent. With \(I=M\rho\), \(M=Nv\),
and the full three-metric contraction in \(F^x\), it gives
\[
 \begin{aligned}
 \delta I_t&=D(S^x\delta I+I\delta S^x+\delta(MF^x)),\\
 \delta\rho_t&=M^{-1}
  [\delta I_t-M_t\delta\rho-\rho_t\delta M-\rho\,\delta M_t],\\
 \delta\Sigma_t&=\delta\rho_t+\delta E_t
                    +b_{\rm reg}(Z_t\zeta+Z\zeta_t).
 \end{aligned}
\]
The last line differentiates \(\Sigma=\rho+E+b_{\rm reg}Z^2/2\)
on the original auxiliary constraint. The local Legendre energy
variation is
\[
 \delta E=p(\xi/v-F_p\,\delta v/v)-F_q\delta q-F_sD\chi .
\]
Its time derivative uses the already bounded weak clock rate.
The \(\delta F^x\) current uses both \(D\delta p,D\zeta\) in
\(L^2\), the variation of the full extrinsic-curvature contraction,
and the reconstructed material and lapse coefficients. Thus
\(\delta I_t,\delta\rho_t,\delta\Sigma_t\in H^{-1}\).
Differentiating \(w=\delta\Sigma-T_\xi\xi-\alpha D\chi\)
with the inherited primitive gives \(w_t\in H^{-1}\).
The finite multipliers \(T_{\xi,t},\alpha_t\) are retained, with
the fixed original primitive acting on \(\xi_t\).
Together with the free weak rates and differentiated configuration
extraction this gives \(o_t\in H^{-1}\).

## Weighted momentum and curvature remainders

In the adapted gauge the three constrained metric components are
spatially constant, including their varied moduli. For the metric
Lie-gradient map \(B\), write \(B^\mathsf T\delta\pi_o
= E_m\delta\pi_E+F_m\delta\pi_F\), \(U_m=E_m^{-1}\),
\(A_m=-U_mF_m\), and \(K_m=-(\delta B)^\mathsf T\pi_o\).
The momentum source is
\[
 \varrho=\delta\pi_o\cdot Dq_o+\pi_o\cdot D\delta q_o
               +\xi\,D\psi+\pi_\psi D\chi .
\]
In both \(\varrho\) and \(\varrho_t\) the factor \(Dq_E=0\)
removes the eliminated momentum and its rate from the source.
The terms with free rates are evaluated in \(H^{-1}\).
Let \(P=D^{-1}(1-M_0)\) in the fixed adapted chart,
\(H_\Omega=\langle\Omega U_m\rangle^{-1}\), and
\(J_\Omega g=U_m[g-H_\Omega\langle\Omega U_m g\rangle]\),
with the original transported weight \(\Omega\).
The exact momentum tail \(r_m=\delta\pi_E-A_m\delta\pi_F\) is
\[
 r_m=J_\Omega(K_m+P(e_x\varrho))
        +U_mH_\Omega[\eta-\langle\Omega A_m\delta\pi_F\rangle],
 \qquad \eta=\langle\Omega\delta\pi_E\rangle .
\]
This follows from the
[original momentum rate solve](RES001_RTAU_WEAK_MOMENTUM_REMAINDER_RATE_V1_REPORT_2026-11-30.md)
with the exact adapted gauge. On the physical range the derivative
of the primitive source has zero mean. If represented in the old
coordinate, both its defect profile and finite mean are transported
back together. The weights in this fixed chart have zero time
rate. The Euler equation gives the actual mean rate
\[
 \eta_t=\langle\Omega\,\delta{\cal E}_{q_E}\rangle
               +\langle(D\Omega)\,\delta{\cal E}_{Dq_E}\rangle .
\]
The second term is integration by parts of the full varied Euler
flux. In differentiating \(r_m\), retain
\((H_\Omega)_t=-H_\Omega\langle\Omega(U_m)_t\rangle H_\Omega\)
and the finite pairing
\(\langle\Omega[A_{m,t}\delta\pi_F+A_m\delta\pi_{F,t}]\rangle\).
The \(H^{-1}\) source of the primitive and these pairings give
\((r_m)_t\in L^2\) without an equation for that same rate on the
right. This supplies \(r_p\) in the full ordinary momentum
injection. The spatial source gives \(r_p\in H^1\).

For the gradient use the
[canonical curvature improvement](RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_REPORT_2026-11-30.md).
Write \(g=C_h:Dh-b\cdot\pi_V\) and
\(\Sigma=C_h:D^2h-b\cdot D\pi_V+L_\Sigma(q_o,Dq_o,\pi_o)\).
The local part \(L_\Sigma\) contains the unchanged normalized
ordinary Legendre and improvement terms after extracting the two
highest derivative slots. Thus
\[
 D\,\delta g=\delta\Sigma-\delta L_\Sigma+
       \delta[(D C_h):Dh-(Db)\cdot\pi_V] .
\]
Its time derivative lies in \(H^{-1}\) by the weak rates above.
For example, the \(D\delta q_t,\delta\pi_{o,t}\) columns in
\((\delta L_\Sigma)_t\) use dual \(H^1\) multipliers. Coefficient
rates acting on \(\delta q,D\delta q,\delta\pi_o\) use the \(H^1\)
or \(L^2\) products. The mean of \(\delta g\) is the original mean
of
\(C_h:D\delta h-b\cdot\delta\pi_V+(\delta C_h):Dh-(\delta b)\cdot\pi_V\).
Its derivative contains the \(H^{-1}\) pairings with the full
curvature and frame coefficient rows. Apply \(P\) to the rate of
\(D\delta g\) and add its computed mean. This gives
\((\delta g)_t\in L^2\), while the undifferentiated current
gives \(\delta g\in H^1\).

With the constant trace section \(\tau\) and the curvature row
on the full configuration slots, the gradient tail is
\[
 r_q=\frac{\tau}{C_h:\tau}
       [\delta g-(\delta C_h):Dh+(\delta b)\cdot\pi_V].
\]
The principal gradient injection contains the remaining
\(b\cdot\delta\pi_V\) term along with the freely extracted
\(D\delta q\). This is the same curvature projection as the weak
gradient owner, expressed directly through the curvature current
instead of a differentiated second-order trace scalar equation.
All mixed metric components and the transverse frame
momenta are retained. Differentiating the finite ratio and the
current shows \(r_q\in H^1,\ (r_q)_t\in L^2\).

## Quantitative assembly and weighted force-potential result

Use a common intentionally coarse coefficient cap \(C=10^{300}\).
The primitive, spectral-weight and local action coefficients above
are bounded by \(C\) in their stated \(H^2\) spatial or \(H^1\)
time norms before taking the explicit divergences. In particular
the lower part of the curvature improvement comes from the
canonical first-jet variation. The material Hessian and other
ordinary Euler coefficient partials fit the pointwise envelope
\(10^{45}\) on the \(10^{-61}\) disc of the
[potential transfer owner](RES001_RTAU_WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_REPORT_2026-12-01.md).
The ordinary partials follow from the quadratic normalized action
with its affine frame term. The clock force partials have their
positive-branch Cauchy bounds. With \(H^2\) input sum below \(10^4\)
and \(H^1\) time input sum below \(10^{100}\), two spatial or one
spatial and one time derivative fit the cap. For the weighted
finite mean inverse use the actual positive metric and fixed weight
factors, differentiating the inverse as above.

The rational calculation uses the \(H^1\) and dual product
constant 16, \(L^1\subset H^{-1}\) constant two, and
\(P:H^{-1}\to L^2\) norm below two. A factor 128 covers the
finite sums and product constants within each assembly stage.
The normalized momentum operator and its rate cost at most
\(128 C^4\) from the weights, mean, metric multiplier and inverse.
Its external source together with the weak canonical trace
fits \(C^{10}\mathcal N_\delta\). Applying the projected
inverse and reinserting the original momentum response gives
the full spatial reconstruction cap \(C^{20}\mathcal N_\delta\).
The untransformed Euler and Ward estimates then use the following
ordered gains, as implemented in the calculation:

| Stage | Inputs beyond the spatial reconstruction | Coefficient factors |
|---|---|---:|
| Material and proper clock variations | Canonical and gradient variation | \(128C^2\) |
| Shift variation | Material variation | \(128C^2\) |
| Ordinary and clock kinematics | Material, clock and shift variations | \(128C\) |
| Weak canonical Euler rows and weighted mean | Material, clock and shift variations | \(128C^2\) |
| Weak auxiliary row | Kinematic rates | \(128C^2\) |
| Conserved dust current | Material, clock and shift variations | \(128C^3\) |
| Compensated density rate | Dust current, kinematic, canonical and auxiliary rates | \(128C^3\) |
| Ordinary principal rate | Kinematic, canonical and compensated density rates | \(128C^2\) |

The normalized momentum tail and its rate cost another
\(128C^3\) times the normalized momentum operator bound on this
input list. In the curvature stage the current identity, primitive,
original finite mean and trace-ratio multipliers together cost at
most \(128C^6\). These bounds use \(H^{-1}\) for the differentiated
current sources and \(L^2\) for the recovered rates. They give
\(|\boldsymbol r|_s+|\boldsymbol r_t|_w\le10^{13800}\mathcal N_\delta\)
for the two slot norms of the potential transfer owner.

Insert this into the existing weighted-potential transfer,
including its coefficient rate and original weighted projection.
It gives the concrete physical-norm result
\[
 \|\Phi\|_{H^2}+\|\Phi_t\|_{H^1}\le10^{17160}\mathcal N_\delta,\qquad
 \|\Phi_t-(S^x+e)D\Phi-\eta_a\Phi\|_{H^1}
       \le 10^{18840}\mathcal N_\delta .
\]
The sum is bounded directly by the sum of the separate slot
norm contributions with the headroom in the transfer majorants.
The potential's original normalization and the weighted source
mean remain in their respective rows. The bound controls the
full added potential term on actual compatible jets, with
the original finite partners included. Its magnitude is a
proof bound with no useful implication for a time interval.

## Evidence and remaining scope

The [rational composition](../../../Analysis/MasterTests/outputs/rtau_physical_tangent_rate_lift_v1_20261201/receipt.json)
and [separate exact audit](../../../Analysis/MasterTests/outputs/rtau_physical_tangent_rate_lift_audit_v1_20261201/receipt.json)
check the weighted momentum rate with a direct coordinate solve,
the differentiated curvature current and the conserved density
quotient. The calculation passed 6/6 and the separate audit passed
5/5. Both replayed byte for byte. Next evaluate the remaining ordinary and canonical
second-force source rows in the same norm and combine them with
the existing principal and potential estimates. No numerical
residence interval or dynamical coupling error is established.
R-tau remains unadopted. Review deferred, physics_pass=false,
gate_effect=NONE.
