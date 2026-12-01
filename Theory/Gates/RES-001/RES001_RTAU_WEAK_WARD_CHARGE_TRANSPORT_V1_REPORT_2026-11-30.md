# A09.2 weak transport of momentum and fixed charges

30 November 2026. The original momentum constraint has conditional
\(H^{-1}\) transport on the supplied stronger branch. Both original
fixed charge tangents are preserved by the same-action weak
currents. This extends the existing spatial Ward and current results
to the weak norm of the reconstructed mixed perturbations.

## Momentum constraint and its adjoint

The exact original constraint on the planar periodic slice is
\[
 C_i=D(B_i(q)^\mathsf{T}\pi)-\delta_{iz}\,\pi\cdot Dq .
\]
Here \(B_i\) is the full metric and frame shift generator and
\(\pi\) the original canonical density. With the known spatial
Ward identity on the full Euler and auxiliary equations, the
linearized transport law is
\[
 \delta C_t=\mathcal L_S\delta C+\mathcal L_{\delta S}C,\qquad
 \mathcal L_S C=D(S^z C)+e_z\,DS\cdot C .
\]
The last term couples transverse constraint components to the
longitudinal one. A background residual at the finite numerical
centre enters the forcing \(\mathcal L_{\delta S}C\).

On the spatially reconstructed mixed data
\(\delta\pi,D\delta q\in L^2\) and \(\delta q\in H^1\); thus
\(\delta C\in H^{-1}\) from its original formula. The periodic
adjoint on test vectors \(g\in H^1\) is
\[
 (\mathcal L_S)^*g=-S^z Dg+g_z\,DS ,
\]
where \(g_z\) on the right is the longitudinal component, not a
derivative. With normalized periodic norms the transport term
has the \(H^1\) energy bound
\(\tfrac12\|DS^z\|_\infty\|g\|_{H^1}^2\). This follows by
integrating the \(g\) row and its \(Dg\) row separately. Their
terms with \(DS^z\) have opposite signs and are bounded by their
absolute values. The remaining matrix multiplier has norm
at most \(\|DS\|_\infty+\|D^2S\|_\infty\).

Let
\[
 c_S=\tfrac12\|DS^z\|_\infty+\|DS\|_\infty+\|D^2S\|_\infty,\qquad
 F_C=\mathcal L_{\delta S}C.
\]
On a supplied background with \(S\in H^3\) and integrable \(c_S\),
the smooth backward adjoint estimate and duality give
\[
 \|\delta C(t)\|_{H^{-1}}\le
 e^{\int_0^t c_S}\|\delta C(0)\|_{H^{-1}}
 +\int_0^t e^{\int_s^t c_S}\|F_C(s)\|_{H^{-1}}\,ds .
\]
The smooth test argument extends by density. In particular the
forcing is controlled from \(C\in L^2\) and
\(\delta S\in H^1\): the divergence of \(\delta S^z C\) lies
in \(H^{-1}\) and \(D\delta S\cdot C\in L^1\subset H^{-1}\).
One may keep any additional off-Euler residual explicitly as a
source, with its own bound. The displayed \(F_C\) alone is the
tangent Ward forcing on the equations underlying the Ward law.

For an exact constrained background \(C=0\), zero initial
\(\delta C\) therefore stays zero. The original longitudinal
range condition is obtained by pairing \(\delta C_z\) with the
constant test, since the derivative term integrates to zero.
For chart-normalized versions use their actual weights \(\rho\)
as \(H^1\) tests. Differentiation retains
\(\rho_t+(\mathcal L_S)^*\rho\) and the off-background forcing.
This controls the original range conditions through the
constraint residual and does not discard them in a projected solve.

## Two original fixed-charge tangents

The conserved clock density is \(I=Nv\rho_m\) in the original
clock gauge, with the full induced spatial flux on the clock-normal
branch. Use the existing current
\[
 I_t=D(S^z I+\mathcal F^z),\qquad
 (\delta I)_t=D(S^z\delta I+I\delta S^z+\delta\mathcal F^z).
\]
The physical \(\delta I=Nv\,\delta\rho_m+\rho_m\delta(Nv)\)
uses the actual compensated-density map. In particular the
corrected variable \(w\) cannot replace \(\delta I\) in this
mean. The full flux variation includes the terms proportional
to \(D\,\delta p\), the variation of extrinsic curvature and
\(D\zeta\) in the clock-flux owner. These are \(L^2\) from
the \(H^1\) proper clock variation, \(L^2\) material metric rate,
and \(\zeta\in H^1\). The other factors are bounded background
multipliers or spatially reconstructed perturbations. Thus
\((\delta I)_t\in H^{-1}\) and its pairing with the constant
test is zero on the same-action tangent. The bare local
dust flux does not replace the clock current in this argument.

Write the condensate phase density as \(Q=u\pi_{v_c}-v_c\pi_u\),
where \(v_c\) is the second condensate component. Its flux is
\(-v_c L_{Du}+u L_{Dv_c}\) from the full Euler equations.
The phase-charge tangent contains all four canonical variations.
The differentiated flux is \(L^2\) on the same spatial data,
so \((\delta Q)_t\in H^{-1}\) and its original periodic mean
is conserved. In a moving periodic chart both densities carry
their Jacobian and their fluxes include the coordinate velocity.
The integrals agree with the original-coordinate charges.

The prescribed fixed \(I,Q\) tangents are therefore preserved
under these compatibility and regularity hypotheses. The three
eliminated canonical momentum means use their own Euler mean
rates, as in the weak-rate owner. They are not identified with the
two conserved charges.

## Verification and remaining scope

The [symbolic adjoint and charge calculation](../../../Analysis/MasterTests/outputs/rtau_weak_ward_charge_transport_v1_20261130/receipt.json)
and [independent characteristic and periodic audit](../../../Analysis/MasterTests/outputs/rtau_weak_ward_charge_transport_audit_v1_20261130/receipt.json)
each passed 5/5 and replayed byte for byte. The checks retain
transverse shear, finite-centre forcing, the induced clock flux,
and the canonical phase-charge terms.

Together with the auxiliary result this gives the corresponding
conditional constraint and charge transport once a compatible
background and weak evolution are available. The next calculation
must establish the moving spatial inverse and stronger-background
existence or identify the precise obstruction on the same action.
The prepared numerical centre is not assumed on shell.
Review DEFERRED. physics_pass=false, gate_effect=NONE.
