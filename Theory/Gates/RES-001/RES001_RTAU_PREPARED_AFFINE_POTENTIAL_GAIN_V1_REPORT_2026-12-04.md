# A09.2 prepared affine potential gain from the original physical slots

This bounds the spatial potential evaluated at the prepared event, using the original weighted source and output means. The estimate covers held ordinary, auxiliary and finite inputs, including the clock mean. It is a prepared bound. \(\texttt{physics\_pass=false}\), \(\texttt{gate\_effect=NONE}\). Rule-9 review is deferred.

## Prepared coefficients for the potential row

Use native coordinate \(z\), \(D=\partial_z\). In the [original combined potential](RES001_RTAU_FULL_POTENTIAL_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md), write \(m=\delta\log v,\ n=\delta\log V,\ J_h=Vn s,\ F=B_\chi\delta q\), and
\[
 \Phi=G F_*,\qquad
 F_*=[L,eD]\chi+L(c\chi)+L_1\chi+R_*-v^{-1}DJ_* .
\]
The physical input size \(d_p\) is the sum of the native ordinary configuration \(H^1\), canonical momentum \(L^2\), reconstructed clock \(H^2\), independent auxiliary and clock momentum \(H^1\), and finite components when counted separately. The lapse and its gradient vary according to the original action. Use the static original \(J_*,R_*\) in the linked owner, including the \(D d_e-D\theta\) term, and keep \(\delta S^z D Z\) in its separate force row.

Use the multiplier convention in which value plus first derivative sup norms bound multiplication on \(H^1\) and its dual. The following rounded derived caps suffice at the prepared root:

| Quantity | Cap | Input evidence and composition |
|---|---:|---|
| \(L:H^1\to H^{-1}\), \(L:H^2\to L^2\), \(v^{-1}:H^{-1}\to H^{-1}\) | 100 each | \(L=-v^{-1}D(VD)\), the prepared positive geometry and its first spatial derivatives |
| \(e=-NF_{ps}/F_{pp}\), \(c=-\beta Np\), \(D(Np)\) | \(100,\ 1000,\ 1000\) | \(e,c\) in multiplier norm, last quantity in \(L^2\). The [force coefficient bounds](RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_REPORT_2026-12-01.md) and native conversion of the prepared proper rate give these by the product and quotient rules |
| \(B_\chi\delta q\) in \(H^1\) | \(10^4d_p\) | \(B_\chi=-N(F_{p,q}+F_p(\log v)_q)/F_{pp}\). Use the measured \(F_{p,q}\), \(F_p\) in \(H^1\), and the bounded log-volume coefficients and first derivatives. Powers of the fixed Jacobian convert the tensor partials |
| \(m,n,J_h\) in \(H^1\) | \(32d_p,32d_p,10^4d_p\) | Original determinant/cofactor differentials as in the [prepared weak lift](RES001_RTAU_PREPARED_WEAK_LIFT_GAIN_V1_REPORT_2026-12-04.md), and \(V,s\) on the prepared fields |
| \(\theta,\upsilon\) in \(L^\infty\), \(\theta\) in \(L^2\), and \(\dot V_m\) in \(L^\infty\) | \(10^5\) each | Actual material metric rate with the full shift derivative removed, near-identity geometry, and the log-volume/log-stiffness formulas in the [material geometry owner](RES001_RTAU_ORDINARY_GEOMETRY_LIFT_RATE_V1_REPORT_2026-11-30.md) |
| \(\delta\theta,\delta\upsilon\) in \(L^2\) | \(10^7d_p\) each | Material metric differential from the measured canonical gains, followed by the varied determinant and inverse-metric contractions |
| \(d_e\) in \(L^2\), \(TZ\) in \(L^2\) | \(10^3\) each | \(d_e=D(ve)/v\); \(T=\partial_t-(S^z+e)D\) with the [prepared auxiliary rate](RES001_RTAU_PREPARED_EXTRA_RATE_V1_REPORT_2026-12-04.md), original shift, and fixed event coordinate factors |

For the metric rate variations in this table the ordinary material variation can be read in the native coordinates at fixed shift first. The full original Legendre and subtracted Lie-gradient coefficients give gain at most 32 on the physical \(L^2\) input, using the [measured velocity columns](RES001_RTAU_PREPARED_WEIGHTED_SHIFT_GAIN_V1_REPORT_2026-12-04.md). Coefficient variations in \(\delta\theta,\delta\upsilon\) include the prepared metric time-rate products. Three inverse-metric factors, the longitudinal denominator and the background \(H^2\) material rate bound fit \(10^5\) times the sum of the material-rate and configuration variations, even allowing the native conversion. No acceleration of the varied metric is needed.

## Propagate these bounds through the original potential

The weak commutator is \(L(eD\chi)-eD(L\chi)\). Use \(H^1\) and \(H^2\) on \(\chi\) as required, rather than an \(L^2\) bound on the differentiated commutator. For \(L_1\chi\) use \(\theta L\chi\) in \(L^2\) and the \(\dot V_m D\chi\) flux in \(L^2\). In \(J_*\), measure \(Vn D(Np)\) in \(L^2\) using the \(L^\infty\) cap on \(n\); use \(J_h\) in \(L^\infty\) against \(\upsilon-\theta+d_e\). The product \((Dd_e-D\theta)J_h/v\) in \(R_*\) uses the dual \(H^1\) multiplication gain \(16\|J_h/v\|_{H^1}\). In the remaining terms use \(v,V\le2\), \(|Z|\le1\), and \(|s|\le1\). All the source terms in \(F_*\) are retained.

The receipt composes these gains with the original normalized \(G:H^{-1}\to H^1\) cap \(10^5\). For \(Y=0\) use the [prepared weak lift](RES001_RTAU_PREPARED_WEAK_LIFT_GAIN_V1_REPORT_2026-12-04.md) for the held variables. Adding the independent held inputs and original finite partners puts \(d_p\) below \(6\cdot10^{13}\) times the adapted weak source norm. This gives a prepared bound for \(\Phi^P(0,u_\perp)\) below \(10^{33}\) in native \(H^1\) for that input. The homogeneous \(Y\) column still uses its already verified small inverse bound. The new estimate does not use an artificial zero affine term and does not discard a weighted mean. The transformed time work \(G(TF_*)\) requires its own comparison estimate. No chart transition or duration is certified here.
