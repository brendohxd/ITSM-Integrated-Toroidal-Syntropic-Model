# A09.2 static ordinary Schur flux work from the original canonical rows

The ordinary Schur majorant in the [transition budget](RES001_RTAU_TRANSITION_BUDGET_V2_REPORT_2026-12-04.md) charges the combined spatial and time-rate reconstruction to the entire ordinary source group. This derivation separates the two lower flux tails of that group which can be evaluated from the spatial reconstruction and the original full Legendre row. It retains the actual compatibility conditions and the same action. `physics_pass=false`, `gate_effect=NONE`. Rule-9 review is deferred.

## Subtract the full canonical rows before eliminating the shift

Use the original material slots from the [ordinary flux owner](RES001_RTAU_NONLINEAR_ORDINARY_FLUX_V1_REPORT_2026-11-30.md):
\[
 \pi_o=A U+B X+r,\qquad \Phi=B^{\mathsf T}U+G X+k.
\]
Here \(X=E Dq_F\), and \(U=E u+w-J DS\) includes the reconstructed modulus rates and the metric Lie gradient. Use the full material Legendre inverse on its original branch, before the shift-gradient block is eliminated. Define
\[
 R_P=(\delta A)U+(\delta B)X+\delta r,\qquad
 R_\Phi=(\delta B)^{\mathsf T}U+(\delta G)X+\delta k.
\]
Then \(\delta U=A^{-1}(\delta\pi_o-B\delta X-R_P)\) and
\[
 \delta\Phi=B^{\mathsf T}A^{-1}\delta\pi_o
 +(G-B^{\mathsf T}A^{-1}B)\delta X+R_\Phi-B^{\mathsf T}A^{-1}R_P.
\]
No derivative of the compared velocity in time occurs. All lapse and shift-gradient variables entering the affine coefficients are evaluated from the original reconstruction. In separating the material and coordinate fluxes, the coordinate Lie and lapse-gradient factors still occur in the Euler rows.

Split \(\delta\pi_o=P_{\rm pr}+p_1\), \(\delta X=X_{\rm pr}+x_1\) in the *same* ordinary principal coordinates as the [mixed source owner](RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md). The reconstructed \(p_1,x_1\) retain the original momentum and curvature primitive currents and their finite means. This gives the exact static tails
\[
 U_1=A^{-1}(p_1-Bx_1-R_P),\qquad
 \Phi_1=B^{\mathsf T}U_1+Gx_1+R_\Phi.
\]
Changing the gauge solve would change the identification of the principal slots and tails. In this calculation the identity is applied only after solving the original constraints. Agreement with elimination in the shift block can be checked by inserting \(\delta c=J^\mathsf T\delta\pi_o+(\delta J)^\mathsf T\pi_o\); it is the same differentiated local system at fixed physical input. Discarding the second summand would corrupt the finite current part. The coefficient vectors \(R_P,R_\Phi\) use the original first variations of the fields and affine fluxes. Their \(H^1\) bounds are the ones used in the mixed source owner.

With a common \(H^1\) product constant \(C_1\), these identities give separate bounds
\[
\begin{aligned}
 \|U_1\|_{H^1}&\le C_1\|A^{-1}\|_{H^1}\big[\|p_1\|_{H^1}+C_1\|B\|_{H^1}\|x_1\|_{H^1}+\|R_P\|_{H^1}\big],\\
 \|\Phi_1\|_{H^1}&\le C_1\|B\|_{H^1}\|U_1\|_{H^1}+C_1\|G\|_{H^1}\|x_1\|_{H^1}+\|R_\Phi\|_{H^1}.
\end{aligned}
\]
Multiplication by the actual ordinary coefficient maps and one spatial divergence place these tails in the ordinary work space. They do not require the combined weak time-slot cap \(10^{13800}d_\delta\). Any basis-rate, density-rate and local Euler terms outside the displayed tails need their own estimates.

## What the energy pairing saves

The [full Schur ordinary energy](RES001_RTAU_FULL_SCHUR_ORDINARY_ENERGY_V1_REPORT_2026-11-30.md) gives \(S_\infty=M+\mathcal K\) on the ordinary slots, with the nonlocal symmetric remainder gaining one spatial derivative. For a tail \(D\Phi_1\) in its ordinary momentum output, the local pairing costs \(\|M\|\|o\|_2\|D\Phi_1\|_2\). The smoothing pairing can instead use exact periodic integration by parts
\[
 \langle \mathcal K o,D\Phi_1\rangle=-\langle D\mathcal K o,\Phi_1\rangle.
\]
The latter spends only the \(L^2\) norm of the tail and has a cutoff-independent coefficient. Any fixed finite outputs are kept in their own pairings. This statement concerns the ordinary Schur form and does not assert cancellation against the fast block in the full mixed form.

## Consequence for the numerical rate

This splits off two explicit ordinary flux inputs from the common slot envelope and identifies where the smoothing part avoids a derivative of the tail. A numerical replacement for the dominant source cap still requires evaluating the static coefficients, pairing the remaining coordinate and basis-rate terms, and combining them in the actual transformed energy. The published rate \(10^{18566}\) remains the verified assembled cap. No residence or new overlap follows from this split alone.
