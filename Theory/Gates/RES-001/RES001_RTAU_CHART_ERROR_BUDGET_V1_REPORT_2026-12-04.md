# A09.2 moving chart error budget for the t = 0.05 benchmark

The present certificate has two independent numerical losses and a
missing strong recovery step. These are statements about the proof
available for the prepared R-tau problem. They do not decide whether
the same solution exists and stays controlled through \(t=0.05\).

## Even the first overlap needs a tighter error transfer

The [first center](RES001_RTAU_FIRST_MOVING_CENTER_V2_REPORT_2026-12-01.md)
is a translated representation of the original exact constraint graph.
Its shared kernel ball has radius \(5\cdot10^{-311}\). The
[predictor defect integral](RES001_RTAU_PREDICTOR_DEFECT_V1_REPORT_2026-12-01.md)
is bounded by \(10^{-434}\) for the segment ending at \(10^{-401}\).
For the available compatible forced tangent estimate, the
[forward and inverse bounds](RES001_RTAU_AFFINE_FORCING_NORM_V3_REPORT_2026-12-01.md)
cost \(F=10^{307}\) into square-root energy and \(B=10^{370}\)
back into the physical incoming norm. If the forcing and comparison
operator share the certified domain, the zero-initial-error estimate is
\[
  \|e(T)\|_{\rm incoming}
  \le BF\int_0^T e^{L(T-s)/2}\,\|d(s)\|\,ds .
\]
The [revised rate](RES001_RTAU_TRANSITION_BUDGET_V2_REPORT_2026-12-04.md)
still gives \(LT/2=5\cdot 10^{18164}\) at the first endpoint.
Even putting the exponential factor equal to one for a favorable
diagnostic, the published defect-times-transfer envelope is \(10^{243}\).
If the incoming norm were the chart norm, that envelope would be
\(2\cdot10^{553}\) times the available overlap radius. For that
idealized budget, the product \(BF\) would have to fit within
\(5\cdot10^{123}\) at the current defect cap. The route has
\(10^{677}\) as its published product cap. None of these upper
envelopes gives a lower bound on the actual error.

The incoming mixed norm and strong chart norm are distinct. For
example a scalar Fourier mode at wavenumber \(n\) has ratio
\(\|u\|_{H^3}/\|u\|_{H^1}=1+n^2\), so a bound in the
ambient weak norm alone gives no uniform strong recovery. This
control does not assert a high-frequency counterexample in the
physical constrained image. A strong reconstruction or a validated
strong residual estimate is needed at the actual renewal endpoint.

## What a renewed chart must certify

Choose a predictor and an overlap in the original fixed-charge and
gauge equations. Prove that the actual endpoint lies in that overlap
in the chart norm, and certify an inverse and compatible reconstruction
in a neighborhood extending beyond the current graph. Transport the
error with the same physical field, original means and both charges.
If each validated slab gives \(e_i\le a_i e_{i-1}+b_i\), the
cumulative bound requires products of subsequent \(a_i\) on each
earlier defect \(b_i\), along with the transferred initial error.
An exact translation within one graph cannot renew its inverse or
supply a wider compatible domain.

The next A09.2 calculation should evaluate the actual error forcing
directly in the strong reconstruction coordinates, including the
ordinary Schur source on the same compatible jets, and compare its
gain with the separated transfer product above. In parallel within
that calculation, retain the actual paired ordinary Schur work for
the rate budget. A narrower defect bound in the old weak norm or a
smaller rate alone does not close both budgets. A genuine renewal,
propagated trajectory error and the benchmark interval remain open.

[Exact budget receipt](../../../Analysis/MasterTests/outputs/rtau_chart_error_budget_v1_20261204/receipt.json).
Review DEFERRED, physics_pass=false, gate_effect=NONE.
