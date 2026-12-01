# A09.2 mixed energy with the original finite partners

1 December 2026. The conditional coupled energy now includes the rates
of the actual free means, eliminated momentum means, clock mean and
constant metric moduli in the fixed adapted gauge. This closes the
finite source term in the smooth compatible tangent inequality. The
remaining step for time existence is higher spatial recovery and
consistency at cutoff.

## Original coordinate partners and exact rates

Use the [fixed compatible chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md),
where the three mixed and longitudinal metric slots are spatially
constant, the original weighted eliminated momentum means are independent
projected coordinates and the clock mean uses the fixed original
inverse-Jacobian weight. Take the autonomous harmonic prescription.
The prescribed harmonic variation stays fixed. The fixed physical clock
and phase charges and the original auxiliary and momentum ranges are
requirements on the background and tangent throughout this estimate.

Let \(\mathfrak m_\delta\) be the vector of finite partners in the
[full mixed estimate](RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md),
with a Euclidean norm. For any free configuration mean use its actual
fixed extraction and inherited weight. Its derivative is the same
pairing applied to
\[
 \delta q_t=\delta U+\mathcal L_{\delta S}q+\mathcal L_S\delta q .
\]
No derivative of the prescribed weight appears. The complete planar
Lie derivatives include their metric and frame index terms. The
clock rate uses
\(\chi_t=\delta(Np)+S^x D\chi+\sigma D\psi\), including the actual
lapse perturbation. In particular its inherited mean rate is
\[
 (\mathfrak m_\psi)_t
   =\langle\rho_J(\delta(Np)+S^x D\chi+\sigma D\psi)\rangle_x .
\]
Neither expression assumes its partner remains zero.

For the three eliminated momentum means
\(\eta=\langle\Omega\delta\pi_E\rangle_x\), the exact weak Euler
rate gives
\[
 \eta_t=\langle\Omega\,\delta{\cal E}_{q_E}\rangle_x
          +\langle(D\Omega)\,\delta{\cal E}_{Dq_E}\rangle_x .
\]
The second term remains because the inherited weight need not be
spatially constant. The local and flux variations have \(L^2\)
bound from the original ordinary material and Euler rows, so this
pairing needs no stronger momentum derivative. A canonical momentum
mean already contained in the field energy does not acquire a new
independent equation.

The [actual weighted shift reconstruction](RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md)
uses \(K=h^{-1}\), \(W=\operatorname{diag}(1,1,2)\),
\(R=W^{-1}\), \(b_m=U_E\) and
\[
 d_*=\langle K\rangle^{-1}\langle K R b_m\rangle,\quad
 DS=K(d_*-Rb_m),\quad (q_E)_t=b_m+W h\,DS=W d_* .
\]
The full differential is
\[
 \begin{aligned}
 \delta d_*&=\langle K\rangle^{-1}
       \langle KR\,\delta b_m+K(\delta h)DS\rangle,\\
 D\delta S&=K(\delta d_*-R\,\delta b_m)-K(\delta h)DS,\\
 (\delta q_E)_t&=\delta b_m+W[(\delta h)DS+hD\delta S]
                      =W\delta d_* .
 \end{aligned}
\]
Thus the terms with the varied metric cancel in the final expression
only after retaining them in the shift rate and its finite constant.
This keeps the original longitudinal factor two. The prescribed
autonomous harmonic is unchanged. A separate time-dependent gauge
driver would enter as data with its own rate in these equations.

## Quantitative joint inequality

Use the physical incoming norm
\(d_\delta=\|o\|_2+\|\zeta\|_{H^1}+\|\xi\|_{H^1}+|\mathfrak m_\delta|\).
The [physical tangent reconstruction](RES001_RTAU_PHYSICAL_TANGENT_RATE_LIFT_V1_REPORT_2026-12-01.md)
gives the spatial cap \(C^{20}d_\delta\) with \(C=10^{300}\).
Use its material, shift, configuration, clock and canonical-flux
majorants for the exact means above. The original weights and
their first derivatives have bounded \(H^1\) multipliers.
For the modulus include the bounded mean inverse \(\langle K\rangle^{-1}\)
and both original products in \(\delta d_*\), giving the sufficient
factor \(128 C^3\) on the spatial and material variation sum.
Multiplication by \(W\) costs at most two. The rates of all finite
partners together obey
\[
 |(\mathfrak m_\delta)_t|\le10^{9000}d_\delta
          \le10^{18000}(\|\widehat u\|_{\mathcal X}+|\mathfrak m_\delta|).
\]
The last inequality uses the full incoming physical inverse
with the affine and weighted parts intact.

Define \(\mathcal E=E+|\mathfrak m_\delta|^2\), where \(E\) is the
positive transformed ordinary and fast graph energy. The exact
finite rate and \(\|\widehat u\|_{\mathcal X}\le10^4\sqrt E\)
give
\[
 \frac{d}{dt}|\mathfrak m_\delta|^2
 \le2\cdot10^{18000}|\mathfrak m_\delta|
                (10^4\sqrt E+|\mathfrak m_\delta|).
\]
Adding the mixed inequality and using
\(2\sqrt E|\mathfrak m_\delta|\le E+|\mathfrak m_\delta|^2\)
gives \(\dot{\mathcal E}\le10^{28202}\mathcal E\).
This is a homogeneous a priori inequality for the original autonomous
compatible tangent, including all finite data in its norm. Its constant
is too coarse for the \(t=0.05\) target.

The [calculation](../../../Analysis/MasterTests/outputs/rtau_mixed_finite_partner_energy_v1_20261201/receipt.json)
and [independent exact controls](../../../Analysis/MasterTests/outputs/rtau_mixed_finite_partner_energy_audit_v1_20261201/receipt.json)
check the nonconformal modulus row, the nonzero Euler-flux contribution
to the weighted mean and the distinction between original and adapted
clock means. Both passed 5/5 and replayed byte for byte. Next
address high-order recovery from the actual projected
rate of the finite scheme and control its consistency defect. Numerical
residence and coupling error remain open. R-tau remains unadopted.
Review deferred, physics_pass=false, gate_effect=NONE.
