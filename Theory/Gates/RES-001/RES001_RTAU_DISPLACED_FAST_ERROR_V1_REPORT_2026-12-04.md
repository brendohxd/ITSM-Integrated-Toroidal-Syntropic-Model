# A09.2 displaced-predictor fast error recovery

Scope: unchanged R-tau comparison in the fixed compatible kernel chart, on the first prescribed predictor segment. Physical admission remains open. Rule-9 review is deferred. `physics_pass=false`, `gate_effect=NONE`.

## Error equation in compatible coordinates

Write the reduced velocity as \(F\), the reconstruction as \(R\), the predictor as \(p\), and an actual solution as \(x\), where both belong to the same chart. Set \(\delta=p'-F(p)\), \(e=x-p\), and \(w=e'\). For sufficiently regular solutions,
\[
 w'=DF(x)w+[DF(x)-DF(p)]p'-\delta',\qquad e'=w.
\]
Even when the initial states coincide, \(w(0)=-\delta(0)\). It is zero for a tangent-matched predictor. The difference of reconstructed velocities is \(DR(x)w+[DR(x)-DR(p)]p'\), and differentiation of \(DR(x)w\) includes \(D^2R(x)[x',w]\). Neither drift can be removed by fixing the reconstruction at the prepared slice. This is an identity on the compatible graph with the original charge, lapse and means, conditional on that graph remaining valid along the actual solution.

## Fast recovery on a common chart

Use the same projected fast slots and finite correction columns as in the [discrete fast recovery](RES001_RTAU_DISCRETE_FAST_RECOVERY_V1_REPORT_2026-11-30.md). Write \(F_f(y)=A_y J_0 D^2 y_f+B(y)\), with \(A_y=\operatorname{diag}(c_y,d_y)\) and \(J_0=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\). Here \(B\) includes the finite projection and reconstruction terms. Exact subtraction gives
\[
 J_0D^2e_f=A_x^{-1}\left[w_f+\delta_f-(B(x)-B(p))-(A_x-A_p)J_0D^2p_f\right].
\]
For modes \(k=2\pi n/L\) on the registered periodic direction, with \(k_*=2\pi/L\), the \(H^3\) norm of a mean-free field is at most \((1+k_*^{-2})\) times the \(H^1\) norm of its second derivative. Keep the constant component separately. Let \(M\) bound multiplication by \(A_x^{-1}\) in \(H^1\), and set \(C=(1+k_*^{-2})M\). The rate in this inequality only needs \(H^1\), provided the remainders are measured there too.

In particular, if the sum of the two remainder norms on the right is bounded by \(L_f\|e_f\|_{H^2}+L_o E_o\), where \(E_o\) controls the ordinary \(H^3/H^2\) errors and the lower, finite and gauge errors required by the original rows, the following bound holds. For any \(\varepsilon>0\) with \(CL_f\varepsilon\le 1/2\),
\[
 \|e_f\|_{H^3}\le 2\left(\|\langle e_f\rangle\|+C\left[\|w_f+\delta_f\|_{H^1}+L_o E_o+\frac{L_f}{4\varepsilon}\|e_f\|_{H^1}\right]\right).
\]
The mean norm here uses the same volume normalization as the Sobolev norms. The bound follows by interpolation of \(H^2\) between \(H^1\) and \(H^3\) and absorption. It does not require an absolute \(H^3\) fast rate or suppress the finite partners. Its divided-difference hypothesis requires an estimate for the *difference* of the material commutator, reconstructed force current, normalized Ward density source and finite columns, together with coefficient variation against the predictor. The existing absolute lower-remainder estimate does not supply those constants. In particular any estimate for the difference of material rates must retain its actual ordinary \(H^2\) dependence.

## Decision for the current transition budget

This calculation identifies a lower-order alternative to paying the direct strong forcing transfer. To use it, the common compatible chart needs a quantitative lower-remainder difference bound and a coupled forced estimate for \(w\), including the differentiated predictor defect, moving reconstruction, and ordinary Schur work. A bound for the integrated undifferentiated defect alone cannot control this new equation. The existing \(10^{18566}\) conditional energy cap and \(10^{243}\) strong error envelope still cannot certify residence, even over the proposed \(10^{-401}\) segment. The proposed chart transition and the \(0.05\) benchmark remain uncertified. This is a limitation of the estimates and gives no verdict on the existence or stability of the underlying solution.
