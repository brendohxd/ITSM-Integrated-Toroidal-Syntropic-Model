# A09.2 higher inverse coefficients at the prepared root

The original trace and auxiliary coefficients have outward bounds at
the extra spatial order. The run uses the same 32 prepared cells,
root uncertainty and shift jets. It confirms the negative leading
trace coefficient and the positive force branch in every cell.

| Trace multiplier | Value cap | First derivative cap | Second derivative cap |
| --- | ---: | ---: | ---: |
| \(a_0\) | 0.609054 | 0.031135 | 0.388104 |
| \(a_1\) | 0.002309 | 0.003754 | 0.007260 |
| \(b_m\), row sum | 1.738461 | 0.012135 | 0.098697 |
| \(\alpha\) | 0.000027955 | 0.000028015 | 0.000035227 |

The auxiliary inputs satisfy
\(\|H_a\|_{H^3}<0.001148\),
\(\|G_a\|_{H^4}<0.001286\) and
\(\|V^{-1}\|_{H^4}<1.000020\). All derivative and integral
norms use the adapted spatial coordinate. The original
trace action differential retains the lapse improvement and the
normalization derivative. The auxiliary coefficients use the
prepared diagonal identities and the same clock spatial derivative.

## Remaining inverse budget

Let \(M_2\) bound the full normalized momentum variation
\(P_A\mathcal M\) from the old solution norm into \(H^2\). Using
a factor eight for the \(H^2\) multiplier norm of the tabulated
value and derivative bounds gives \(C_2<10+16M_2\) for the lower
trace terms in the [higher inverse formula](RES001_RTAU_HIGHER_JOINT_INVERSE_V1_REPORT_2026-12-04.md).
With \(U_2<2\) at the prepared constant leading coefficient,
the trace gain is bounded by \((42+64M_2)K_3+4\), where \(K_3\)
is the old strong inverse norm. This formula identifies which missing
operator norm enters the estimate and does not assign it a value.

The auxiliary primitive gives
\(\|B\|_{H^4}\le 2\|g\|_{H^3}+0.14\|f\|_{H^4}\).
Here the contributions to the trace gain are
\(2\cdot32\cdot0.001148\) and \(50\cdot0.001286\).
Keeping the weighted constant with \(|c|\le2\|B\|_{H^4}\),
the \(H^4\) product bound 50 and a factor two for dividing by the
derivative give \(\|\chi\|_{H^5}\le301\|B\|_{H^4}\).
These are prepared coefficient estimates.

The normalized momentum map still requires its \(H^2\) enclosure.
The fixed correction columns then need their higher source norms
and a common-domain perturbation estimate at the displaced predictor.
The ordinary coefficients above alone do not bound that neighborhood
or support chart renewal. The benchmark \(t=0.05\) remains open.

V1 failed during setup: changing the Taylor order after construction
left short constant jets. V2 constructs an isolated order-four
environment before binding the unchanged geometry, shift and lifting
operators. [Outward interval receipt](../../../Analysis/MasterTests/outputs/rtau_higher_inverse_coefficients_v2_20261204/receipt.json).
Review DEFERRED, physics_pass=false, gate_effect=NONE.
