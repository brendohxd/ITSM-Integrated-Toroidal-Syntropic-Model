# A09.2 · Signed ordinary trace-rate enclosure

27 November 2026 · Prepared \(R_\tau\) event · Before longitudinal repair

For the prepared ordinary seed \(A\), the actual trace-rate norm is bounded
above by \(3.66421\) in the inherited \(H^1\) normalization. The prior
operator bound was \(11.572\). The enclosure includes zero. The original
longitudinal mean rate satisfies \(|\dot\ell_A^{\,0}|<0.01374334\), down
from \(0.046846\). The resulting upper bound on the required correction
coefficient is \(5416.249\). Its size reflects the small certified pivot
denominator and does not establish a small correction.

## Equation and certification

The calculation keeps the fixed corrected-density source at the prepared
event. Let \(L\) be the projected trace operator with auxiliary clock and
normalized longitudinal momentum eliminated. With other free slots held
fixed for \(A\), the uncorrected first jet obeys
\(L\dot f_A^{\,0}=-\dot L f_A\). This uses the positive force branch,
original coordinate and normalized measure of the
[clock and joint trace calculation](RES001_RTAU_CLOCK_JOINT_TRACE_RATE_V1_REPORT_2026-11-27.md).

The reconstruction retains the derivatives of both weighted primitive
normalizations, the longitudinal mean and the clock feedback. Seven-mode
rational sine trials for \(\dot f_A^{\,0}\) were selected from midpoint
data. The bounds use the continuum residual over all sixteen registered
root cells and the projected inverse. The odd residual allows
\(\|R\|_{H^{-1}}\leq\|R\|_{L^2}/\sqrt{2}\). The inherited trace error is
propagated through the certified norm of \(\dot L\).

| Corrected-density source | Trial defect \(L^2\) upper bound | Rate error \(H^1\) upper bound | Original longitudinal mean-rate enclosure |
|---|---:|---:|---:|
| \(\sin 3z\) | 0.877109 | 1.671732 | \([-0.00783336,\,0.00783732]\) |
| \(\sin 4z\) | 0.666938 | 1.268420 | \([-0.00574170,\,0.00574597]\) |

The combined enclosure uses the exact compatible seed amplitudes
\(c_3^2+c_4^2=2\) and a Gram bound for the two trials. The mean-rate
estimate uses the same amplitudes and retains the signed mean intervals.
The repair coefficient in the registered \(\sin 3z\) pivot is
\(-\dot\ell_A^{\,0}/\ell(u)\). The source column and correction refer to
this particular fixed-slot first jet, before any rescaling of the pair.

## Verification and remaining work

The [frozen specification](RES001_RTAU_SIGNED_TRACE_RATE_V1_SPEC_2026-11-27.md)
and [calculation receipt](../../../Analysis/MasterTests/outputs/rtau_signed_trace_rate_v1_20261127/receipt.json)
record 6/6 checks and 624 input pins. The
[separate audit](../../../Analysis/MasterTests/outputs/rtau_signed_trace_rate_audit_v1_20261127/receipt.json)
records 8/8 checks and independently verifies the signed residual split,
defect transfer and exact Fourier norms. Both receipts replay byte for
byte. These checks certify the stated enclosure on the prepared slice.

The complete moving lift, the remaining ordinary momentum and quartic
source terms, the \(2\times2\) action versus Ward/Schur comparison, and
evolving-domain control remain open. Next apply and bound the original
mean correction and reconstruct the distinct free-source derivatives of
the other registered lifts.

Rule-9 review deferred. `physics_pass=false`, `gate_effect=NONE`.
