# A09.2 · Quartic cofactor and a resolved B-column sign

28 November 2026. The phase-fixed prepared-slice entry
\(C_{F_\perp B}=\Omega(F_\perp,KB-\dot B)\) is **strictly positive**
throughout the registered root box. The separate extrema calculation
gives the outward enclosure
\[
  0.00016939049<C_{F_\perp B}<0.347947302
\]
in the original normalized canonical pairing units. The lower
margin is small and the magnitude remains weakly constrained.

## The actual quartic lift

For raw \(d=\cos(nz)\), \(n=3,4\), set
\(\chi=\sin(nz)/n\) in the prepared reflection chart. The compensated
trace equation is \(L_\Sigma f=-S_w(d)\). Its full reconstructed
longitudinal source is \(Rf+k d\), with \(k=\pi_\psi/(2a)\). The
calculation keeps the transverse weighted normalizers, the original
mean and the full longitudinal primitive. It splits the constant
\(3/10\) contribution to that primitive as exactly \(3\chi/10\).

On 128 closed half-circle cells, ten-mode rational sine trials
enclose the actual odd traces with their certified projected
residuals. The trial selection uses numerical midpoints. The
verification uses the full root uncertainty, whole-cell coefficients,
the odd \(L^2\to H^{-1}\) bound and the registered weak inverse.
The original mean is enclosed by a direct flux calculation and
integration by parts before adding the trace error.

| Clock-gradient input | Original longitudinal mean enclosure |
|---|---:|
| \(\cos 3z\) | \([1.4670543,\,2.1584469]\times10^{-5}\) |
| \(\cos 4z\) | \([-3.034808,\,2.898289]\times10^{-6}\) |

The first mean is nonzero across the box. The normalized quartic
cofactor with the frozen orientation is therefore defined without
using its zero-pivot fallback on this event. Its longitudinal ratio
\(\ell_{F,4}/\ell_{F,3}\) is in \([-0.206865,0.197559]\). The resulting
raw trace obeys \(\|f_F\|_{L^2}<0.019019872\) and
\(\|f_F\|_{H^1}<0.063140428\). The previous \(H^1\) upper
bound was \(0.976376\).

## Signed pairing

Use the ordinary ratio \(x=\ell_{A,4}/\ell_{A,3}\) and quartic
ratio \(y=\ell_{F,4}/\ell_{F,3}\). Both denominators are certified
positive. The canonical choices in the two parent lifts give
\[
 \langle\chi_F w_*\rangle
 =\frac{1/4+xy/3}{\sqrt{(1+x^2)(1+y^2)}} .
\]
The independent audit evaluates the corners and all interior or
edge stationary points of this expression on the interval rectangle.
It retains the subtractive ordinary-plane correction to
\(\chi_{F_\perp}\). The resulting overlap is in
\([0.0190655391,0.253968561]\).

The [B action owner](RES001_RTAU_B_ACTION_COLUMN_V1_REPORT_2026-11-27.md)
establishes the common Euler and Ward/Schur pairing and the
affine clock term with coefficient \(1.27499345947190678317730493493\).
The sharper actual trace bounds reduce its canonical pairing
remainder to below \(0.024139047213\) with the changing-frame term
included. Combining the actual overlap and this remainder gives
the positive signed interval above. Its sign uses the registered
orientation and normalization. This is a signed initial projection
of a specified drive, with the other \(B\) entry's sign, the \(A\)
column and evolved physical response still open.

## Evidence and handoff

- [Frozen specification](RES001_RTAU_QUARTIC_COFACTOR_V1_SPEC_2026-11-28.md).
- [Calculation](../../../Analysis/MasterTests/rtau_quartic_cofactor_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_quartic_cofactor_v1_20261128/receipt.json).
  6/6 checks and byte-identical replay.
- [Separate extrema and error-transfer audit](../../../Analysis/MasterTests/audit_rtau_quartic_cofactor_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_quartic_cofactor_audit_v1_20261128/receipt.json).
  9/9 checks and byte-identical replay.

Next contract the corrected \(A\) clock and canonical momentum jets
with the now-certified quartic cofactor and evaluate the \(A\)
action column by both routes. The reverse block, off-plane leakage
and finite-time physical domain remain open. Rule-9 review deferred.
physics_pass=false. gate_effect=NONE.
