# A09.2 strong predictor defect: derivative audit

The existing weak predictor bound cannot be promoted by changing the
range norm in its Cauchy estimate. The first missing strong slot is
already visible in the original ordinary Euler flux.

## Trace the loss in the actual equations

The [uniform background owner](RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md)
controls both ordinary Euler arrays in \(H^2\) on the supplied compatible
domain. Its momentum rate is \(\pi_{o,t}=\mathcal E_q-D\mathcal E_{Dq}\),
so the proven range is \(H^1\) while the nonlinear chart needs
\(H^2\) canonical momentum. The same owner bounds the material and
shift-reconstructed ordinary configuration rate in \(H^2\); the
strong chart uses \(H^3\) ordinary configuration. The
[predictor defect calculation](RES001_RTAU_PREDICTOR_DEFECT_V1_REPORT_2026-12-01.md)
has root tangency and a Cauchy bound for the rate in a still weaker
physical sum. Root tangency cancels the defect at \(t=0\); it does
not give a higher-norm bound on the rate along the predictor.

The [ordinary Ward owner](RES001_RTAU_ORDINARY_WARD_NEIGHBORHOOD_V1_REPORT_2026-12-01.md)
shows exactly where the first derivative remains after reduction:
\(X_t=D U\), \(P_t=-D(B^{\mathsf T}U+G X)\),
\(U=M^{-1}(P-BX)\). The stationary directions are compensated,
and the complement carries a nonzero characteristic generator.
For a frozen principal symbol and any vector on which its matrix
acts nontrivially, the ratio of the symbol output to input on a
Fourier mode in the same Sobolev order grows linearly with
wavenumber. The norm-compatible bound instead uses one extra
spatial derivative at the input. This is a principal-symbol
counting argument on the frozen complement. It does not show
that the actual trajectory loses derivatives, establish a
counterexample satisfying all nonlinear constraints, or diagnose
an instability. The positive Ward energy is precisely why an
evolution estimate can avoid bounding the full vector field as
a same-norm Lipschitz map.

## Use a predictor estimate on the actual compatible curve

For the fixed splitting in the
[joint chart](RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md),
let \(\Pi\) be projection onto the original kernel along the chosen
complement, so \(\Pi z(k)=k\). If \(V\) is the original flow's
coordinate velocity on the fixed-charge graph, the kernel defect on
the predictor \(k=tv\) is exactly
\[
 r_K(t)=v-\Pi V(z(tv)).
\]
On compatible tangent data the full coordinate defect is
\(Dz(tv)r_K(t)\); the physical reconstruction then applies the
differential including the fixed-charge lapse. This identity
requires the original constraints and charge transport on the
predictor. It does not use off-constraint evolution or discard
the original means.

To bound \(r_K\) in the strong norm via a Cauchy estimate, first
certify an extra-order bound along the particular reconstructed
predictor, for example an \(H^3\) ordinary Euler flux along that
curve, or derive a compensated residual or high-order energy
estimate that controls this slot without estimating its absolute
strong rate. A certified bound for only the ambient chart radius
and its \(H^2\) flux cannot supply either. The direct next task
is to recover the predictor flux one order higher with the exact
spatial currents and finite means, then continue the rate check
for the clock, regulator and density slots. The joint energy work
and strong endpoint enclosure remain separate requirements.

This audit leaves the benchmark \(t=0.05\), chart renewal and
physical admission open. Inherits the deferred reviews of the
predictor and Ward calculations. Review DEFERRED, physics_pass=false,
gate_effect=NONE.
