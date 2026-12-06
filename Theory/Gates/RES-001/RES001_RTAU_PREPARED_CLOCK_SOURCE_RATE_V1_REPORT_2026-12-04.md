# A09.2 time derivative of the prepared clock part of the material source

4 December 2026. Separate the clock-linear operator
\[
 \mathcal C_{\rm cl}\chi=[L,eD]\chi+L(c\chi)+L_1\chi
\]
inside the [original subtracted source](RES001_RTAU_WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_REPORT_2026-12-01.md).
Evaluate its full partial time derivative at the registered prepared
event. The complementary local and flux rates
\(\partial_t(R_1-v^{-1}DJ_1)\) are retained as requirements.
Use the unchanged constrained state and fixed adapted chart. The
clock mean and original harmonic shift data are kept.

## Bound the clock variation rate

Use the original clock Legendre equation \(\pi_\psi=vF_p\)
and the original kinematics. Their differentials give
\[
\delta p=\frac{\xi/v-F_p\,\delta\log v-F_{p,q}\delta q-F_{ps}D\chi}{F_{pp}},
\qquad
\chi_t=N\delta p-\beta Np\chi+S^xD\chi+\delta S^xD\psi .
\]
The [prepared force coefficient bounds](RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_REPORT_2026-12-01.md)
put \(F_{pp}\) above 2.99 and bound its first spatial derivative
by 0.01. The other force partials have the stated unit first-jet
bounds, with the component sums and fixed coordinate factors allowed
in the norm below. Including \(\delta\log v\) from the metric,
allow \(10^4\mathcal D\) for \(\|\delta p\|_{H^1}\), where
\(\mathcal D\) is the augmented physical norm of the
[prepared source-advection calculation](RES001_RTAU_PREPARED_SOURCE_ADVECTION_WORK_V2_REPORT_2026-12-04.md).

Use the exact prepared weighted shift bound
\(\|\delta S\|_{H^1}\le|\delta H|+3B\) from the
[finite-work assembly](RES001_RTAU_PREPARED_FINITE_WORK_V1_REPORT_2026-12-04.md).
Its already bounded gauge input is below \(10^6\mathcal D\),
so \(\|\delta S\|_{H^1}<10^7\mathcal D\).
The four kinematic terms, including the lapse variation
\(-\beta Np\chi\), then fit
\(\|\chi_t\|_{H^1}<10^{10}\mathcal D\).
None of these steps differentiates the shift in time. The actual
clock rate is used, including its weighted mean.

## Differentiate the clock operator in the weak space

Use \(\kappa=V/v,\ \ell=DV/v\), so \(L=-\kappa D^2-\ell D\).
Keep the expanded commutator, which cancels the cubic derivative,
\[
[L,eD]\chi=(eD\kappa-\kappa De)D^2\chi
    +D(-\kappa De D\chi)
    +[(D\kappa-\ell)De+eD\ell]D\chi .
\]
In the coefficient derivative of this expression at fixed
\(\chi\in H^2\), keep the divergence in \(H^{-1}\).
In particular \((De_t)D^2\chi\) is an \(L^1\) product, and
\((De_t)D\chi\) uses \(D\chi\in L^\infty\).
For the evaluation on \(\chi_t\in H^1\), the undifferentiated
multiplier of \(D^2\chi_t\) is \(H^1\) and acts by duality.
The last coefficient, containing \(D\ell\), may be estimated in
\(L^2\) against \(D\chi_t\in L^2\).

Use the [prepared background rates](RES001_RTAU_PREPARED_EXTRA_RATE_V1_REPORT_2026-12-04.md)
and \(p_t\) bound from the graph calculation. The sum of inputs
to the force coefficients and their time derivatives fits \(10^4\)
in \(H^2\) and \(10^8\) in \(H^1\), respectively. A mixed
space/time derivative of \(e=-NF_{ps}/F_{pp}\) uses at most
four force derivatives. The same \(100(8/10^{-13})^4\)
directional allowance as in the spatial calculation, times
\(2\cdot10^8(1+10^4)\) for the input chains, fits \(10^{71}\).
Allow \(10^3\) on that result for the prepared quotient,
lapse and fixed chart products. This bounds \(e_t,c_t\)
in \(H^1\) by \(10^{75}\).

For \(L_1=-\theta L-v^{-1}D(\dot V_mD)\), use the
[material acceleration identity and bound](RES001_RTAU_WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_REPORT_2026-12-01.md),
\(\|U_t\|_{H^1}<10^{96}\). Differentiate
\(\theta=\operatorname{tr}(h^{-1}U_h)/2\) and
\(\dot V_m=v[\theta\kappa-(h^{-1}U_hh^{-1})^{xx}]\),
including both inverse-metric terms and the volume rate.
The undifferentiated geometric factors have \(H^1\) caps ten
per slot and the prepared metric and volume rates fit \(10^8\).
Using the \(H^1\) product constant four in component sums,
an allowance \(10^{12}(1+10^{96})\) covers both resulting
\(H^1\) norms. Use \(10^{109}\) for each. In
\((L_1)_t\chi\), the resulting stiffness rate is inside the
divergence. The derivatives of \(L(c\chi)\) include both
\(L_t(c\chi)\) and \(L(c_t\chi)\).

For the spatial operator, use the tighter \(10^{71}\) bound on
\(e\) from the Green geometry and its quotient estimate, and the
same allowance on \(c\) from \(c=-\beta Np\). The prepared metric
jets give \(10^8\) for the required spatial norms of \(\kappa,\ell\)
including \(D\ell\) in \(L^2\). The material background bounds on
\(U_h\) and the metric give \(10^{10}\) for \(\theta,\dot V_m\) in
\(H^1\), by the same two contractions before differentiation.
Use \(10^{14}\) for the required time norms of \(\kappa,\ell\)
from the \(10^4,10^8\) geometric spatial/time factors, and
\(10^{14}\) on \(L_t:H^1\to H^{-1}\) from its weighted
divergence formula. The prepared \(L\) and \(v^{-1}\) multiplier
factors on the \(10^{109}\) material rates cost at most 100 each
by the prepared affine estimate. These products yield
\[
\|\mathcal C_{\rm cl}\|_{H^1\to H^{-1}}<10^{86},
\qquad
\|(\mathcal C_{\rm cl})_t\|_{H^2\to H^{-1}}<10^{114}.
\]
The \(H^2\) input to the second estimate spends one spatial
derivative on each differentiated flux as above.
Combining with the actual clock rate and physical norm gives
\[
\|\partial_t(\mathcal C_{\rm cl}\chi)\|_{H^{-1}}
<10^{115}\mathcal D<10^{278}Z_T .
\]
Apply the unchanged weighted \(480\) Green transfer, the two
periodic changes and the same mixed-energy test. The isolated
clock time-derivative contribution is below \(10^{392}\mathcal E\).

The remaining partial time contribution is exactly
\((R_1)_t-(v^{-1})_tDJ_1-v^{-1}D(J_1)_t\). It includes
the reconstructed momentum and curvature tail rates, the material
variation rate and the coefficient rate of the reverse subtraction.
The geometry, normalization and source advection already have
separate prepared budgets. First transition, common-domain work,
propagated strong error and the \(t=0.05\) benchmark remain open.
Review is deferred, \(\texttt{physics\_pass=false}\),
\(\texttt{gate\_effect=NONE}\).
