# A09.2 coupled error bootstrap and a residence criterion

Use the unchanged R-tau comparison and the same fixed compatible chart. The [direct defect derivative](RES001_RTAU_DIRECT_REFERENCE_DEFECT_V1_REPORT_2026-12-04.md) bounds one input on the registered segment. The analysis below identifies which other inputs would close an error estimate. It assumes temporarily that the actual and predictor states are regular and share the chart, as required for a continuation argument. It does not establish that bootstrap hypothesis. `physics_pass=false`, `gate_effect=NONE`. Rule-9 review is deferred.

## Retain separate spatial and time-rate controls

Let \(X\) be the compatible mixed norm including finite partners. Let \(e=x-p\), \(v=e'\), and \(\delta=p'-F(p)\). Use three nonnegative quantities \(E=\|e\|_X\), \(W\) the square root of the transported mixed energy of \(v\), and \(O\) the square root of the higher ordinary error energy including both stationary slots. Let \(C_v\) bound \(\|v\|_X/W\). Then \(E'\le C_v W\) as an upper derivative. The original zero-mode and charge information is kept in the charts and finite partners entering these energies.

The two primitive currents in the [ordinary reconstruction owner](RES001_RTAU_PLANAR_LOCAL_EXISTENCE_V1_REPORT_2026-11-30.md) give the spatial recovery orders. On a common smooth branch with uniform primitive and trace margins, their two-state version needs an intermediate fast \(H^2\) error. Suppose its quantitative bound has the form
\[
 Y_o\le A(O+E+\|e_f\|_{H^2}),\qquad
 Y_o=\|\Delta q_o\|_{H^3}+\|\Delta\pi_o\|_{H^2}.
\]
The [fast source comparison](RES001_RTAU_COUPLED_FAST_SOURCE_DIFFERENCE_V1_REPORT_2026-12-04.md) and [reconstructed sources](RES001_RTAU_RECONSTRUCTED_SOURCE_DIFFERENCE_V1_REPORT_2026-12-04.md) isolate the data needed by the fast elliptic difference. Write its remaining quantitative assembly as
\[
 Y_f\le B(W+\|\delta\|_X+E+Y_o+\|e_f\|_{H^2}),\qquad Y_f=\|e_f\|_{H^3}.
\]
Here \(B\) includes the mixed-to-fast rate cost and the normalized finite bounds. This hypothesis requires the actual projected source, including the finite correction. Let \(C_f\) be the bounded extraction from \(X\) to fast \(H^1\). Substitute the ordinary inequality first. Choose \(\varepsilon=[2B(1+A)]^{-1}\) in
\(\|e_f\|_{H^2}\le\varepsilon Y_f+(4\varepsilon)^{-1}C_f E\).
Then
\[
 Y_f\le 2B\left[W+\|\delta\|_X + A O + (1+A)\left(1+\frac{C_f}{4\varepsilon}\right) E\right].
\]
Substitution into the ordinary inequality also bounds \(Y_o\). The two estimates therefore close spatial recovery together, for any finite \(A,B>0\), with a computable joint coefficient \(K\) such that \(Y_o+Y_f\le K(E+W+O+\|\delta\|_X)\). Estimating the ordinary and fast recoveries separately by a small coupling assumption would be stronger than required. The price is a coefficient quadratic in \(B(1+A)\) in the fast bound on the weak error. This price has to be assessed in the residence budget.

## The coupled forced estimate has two distinct forcing norms

The [full Schur energy owner](RES001_RTAU_FULL_SCHUR_ORDINARY_ENERGY_V1_REPORT_2026-11-30.md) controls homogeneous ordinary principal work including the smoothing Schur term. For the two-state problem, a bound on \(O'\) needs the difference of its ordinary source in \(H^2\), the moving coefficients acting on the predictor, and the predictor's ordinary defect \(\delta_o\) in the higher ordinary work norm. Separately, the differentiated comparison for \(W\) needs \([DF(x)-DF(p)]p'\) and \(\delta'\) in the mixed work norm. The known weak \(\delta'\) estimate supplies only one of these inputs.

If these work estimates take the form \(W'\le a W+b(Y_o+Y_f+E)+F_v\) and \(O'\le c O+d(Y_o+Y_f+E)+F_o\), take nonnegative constants \(a,b,c,d\). Here \(F_v\) includes the transformed \(\delta'\) and \(F_o\) includes the ordinary defect in the higher norm. Define \(k=1+K\) and \(U=(E,W,O)^\mathsf T\). The spatial recovery gives the positive comparison system
\[
 U'\le
 \begin{pmatrix}
 0&C_v&0\\
 bk&a+bk&bk\\
 dk&dk&c+dk
 \end{pmatrix}U
 +\begin{pmatrix}0\\F_v+bK\|\delta\|_X\\F_o+dK\|\delta\|_X\end{pmatrix}.
\]
Use upper derivatives where an energy norm vanishes. Taking the nonnegative matrix exponential gives the corresponding convolution upper bound for componentwise \(U(T)\). This retains one time integration from \(W\) into \(E\), while fast state recovery can depend directly on \(W\). Thus a bound on the integrated differentiated forcing may appear without an additional factor of time in the inferred strong error. In particular a small weak state error alone does not certify the strong overlap.

## Numerical decision still open

The reported \(10^{-34}\) derivative integral is upstream of the mixed forcing transformation and the joint recovery coefficient. The older homogeneous cap \(10^{18566}\) also leaves the resulting exponential budget unusable on the registered segment. To make the criterion numerical, the decisive inputs are a two-state ordinary work estimate with its higher forcing, a bound on the mixed operator secant applied to the actual predictor velocity, and the common-domain reconstruction and recovery constants. A conditional comparison system from the unchanged action locates these requirements. No new residence interval, chart transition or physical window is certified.
