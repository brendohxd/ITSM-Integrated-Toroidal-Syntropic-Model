# A09.2 prepared density residual matrix and odd compatible source

27 November 2026. Actual projected trace enclosures and original residual
matrix COMPLETE_SCOPED. The reflection-compatible source formula below is
exact and root-specific. A physical-mode quotient, normalization and
evolving-domain result remain OPEN. R-tau UNADOPTED; G1-G6 INCOMPLETE;
MAT-001 BLOCKED; K_Q NOT_DERIVED; V NOT_COMPUTED.
Review DEFERRED; Rule9_cleared=false; physics_pass=false; gate_effect=NONE.

## Four actual trial fields

The [frozen contract](RES001_RTAU_DENSITY_RESIDUAL_MATRIX_V1_SPEC_2026-11-27.md)
advances the [single trial and source kernel](RES001_RTAU_ACTUAL_TRACE_RECONSTRUCTION_V1_REPORT_2026-11-27.md).
The actual prepared coefficient table is shared across the four frozen
sources. A real periodic Fourier collocation system of degree 10 on 64
cell midpoints supplies trial coefficients, frozen as integer multiples
of 1e-12. The trial solve includes the constant mode and both parities.
The degree-8 reference trials differ from the degree-10 trials by at most
7.36e-10 in H1. This is a
discrete consistency check only.

For the continuum estimate, apply the actual operator with the full
root box and intervals over each whole coordinate cell. Retain the
periodic primitives, flux/clock constants, momentum normalization and
longitudinal weighted mean. Group the reference action on the trial
algebraically before interval evaluation, including the distinct
constant-mode coefficient, and propagate the continuum residual through
the inherited joint inverse. The H1 errors for the true projected traces
are bounded as follows, rounded outward.

| Source | Upper H1 error |
|---|---:|
| cos(3z) | 0.045514 |
| sin(3z) | 0.045511 |
| cos(4z) | 0.035312 |
| sin(4z) | 0.035315 |

The first radius was 0.132911 for the single reference trial by the
interval method and 0.125934 by the separate H^-1 estimate.

## Reflection and original residuals

The [prepared root owner](RES001_R4C1_RTAU_PERIODIC_INVERSE_V1_REPORT_2026-10-31.md)
establishes an actual reflection-invariant initial root. Scalar
profiles and transverse frame/shift entries are even, longitudinal
frame/shift entries odd. This step uses the actual prepared symmetry.
It does not require every element of the covering root box to be
reflection symmetric. The interval calculation encloses that whole box.

For trace parity s=+1 or -1, the auxiliary source v L f has parity s.
Its normalized derivative inverse switches parity; b_aux f has parity
-s. Thus the reconstructed chi' has parity -s and chi parity s.
The longitudinal integrand R f+pi_psi chi'/(2a) has parity -s, so the
normalized longitudinal momentum has parity s. Transverse momenta have
parity -s. The integrated transverse residuals are zero by their exact
periodic divergence identities, independent of parity. In the
corrected trace equation, even a2 and a0, odd a1, odd clock coefficient
and the proper parities of the metric momentum coefficients preserve s.
The full projected problem has a unique solution, so the actual trace
inherits the source parity.

The original current terms have scalar parity s. In an odd solution,
the auxiliary mean vanishes exactly, so the -b R_aux mean(N Z) term
vanishes by that identity, not by omission. Thus the cosine columns
have exact longitudinal zeros, and the sine columns have exact auxiliary
and original-I zeros. The original U1 row is zero for this whole source
family. This gives the following four-column enclosure, before the
separate tightening of the two sine entries.

| Original row | cos(3z) | sin(3z) | cos(4z) | sin(4z) |
|---|---:|---:|---:|---:|
| Auxiliary mean | [-8.7870e-6, 8.8137e-6] | 0 | [-6.7309e-6, 6.7280e-6] | 0 |
| Longitudinal weighted mean | 0 | [-1.7985e-4, 2.0539e-4] | 0 | [-1.4499e-4, 1.4555e-4] |
| Original I | [-0.015214, 0.015176] | 0 | [-0.011753, 0.011758] | 0 |

The even block determinant is in [-2.05983e-7, 2.05978e-7], so the
cosine rank is unresolved. The interval containing zero in a non-exact
slot is not counted as vanishing.

## Exact compatible direction

Let ell_n denote the true longitudinal weighted residual of the projected
trace for sin(nz) at the fixed prepared root. Then

    w_* = sqrt(2) [ell_4 sin(3z) - ell_3 sin(4z)] / sqrt(ell_3^2+ell_4^2)

has unit normalized L2 norm whenever either ell_n is nonzero. It meets
the final longitudinal equation by cancellation, and meets all the
other original rows by the preceding identities. If both ell_n vanish,
use sqrt(2) sin(3z). The formula supplies a constructive functional
witness even when finite enclosures cannot certify either pivot.
It uses true residual functionals, not the nominal collocation rows.
The previous lower bound ||f||H1>0.189 for a unit L2 compatible source
applies. A fixed numerical coefficient vector across the uncertain
root is a separate question.

## Positive odd pivot and bounded compatible field

Reuse the same exact Fourier trials and whole root enclosure in the
[64-cell half-circle pass](RES001_RTAU_ODD_DENSITY_PIVOT_V1_SPEC_2026-11-27.md).
Odd trace parity fixes the longitudinal momentum primitive constant.
The normalized half-circle integral equals the normalized full
circle mean for the even longitudinal integrand. Subtract a constant
from pi_psi/(2a) in the mean, since chi' has exact zero mean. Keep that
constant in the pointwise source. An alternative exact mean follows
from integrating R f by parts:

    mean(R f) = mean(a' P f + (a P - P_ref) f'/2).

Here P_ref is a constant and the trace vanishes at both endpoints.
Intersect the two interval estimates and propagate the field residual
through the original functional. Since the error trace is odd, its L2
norm is at most its H1 norm divided by sqrt(2).

The first pass narrowed both odd entries but left both signs
unresolved. The [128-cell half-circle refinement](RES001_RTAU_ODD_DENSITY_PIVOT_V2_SPEC_2026-11-27.md)
preserved the same root and trials and gave the following outward
enclosures:

| Source | Original longitudinal mean | H1 trace error |
|---|---:|---:|
| sin(3z) | [2.537e-6, 2.3423e-5] | <0.000743 |
| sin(4z) | [-6.958e-6, 7.078e-6] | <0.000490 |

The odd block is rank one at the prepared root. A pure sin(3z) input
violates the original longitudinal row. Put r=ell_4/ell_3, so that
r lies in [-2.742, 2.789]. The compatible source has a nonvanishing
sin(4z) coefficient and takes the form

    w_* = sqrt(2) [r sin(3z) - sin(4z)] / sqrt(1+r^2).

Combining the two verified trace trials with these same correlated
source coefficients gives H1 error <0.00126. The coefficient r is
the actual root-specific ratio, with an outward enclosure. The
result is a certified trace family, and no fixed rounded r is
certified to solve the exact constraints. The cosine rank stays open.

## Residual planar gauge exclusion

The [gauge specification](RES001_RTAU_DENSITY_GAUGE_EXCLUSION_V1_SPEC_2026-11-27.md)
checks periodic planar spatial diffeomorphisms and constant global
U1 rotations against the witness's zero mixed and longitudinal
metric perturbations and zero matter configuration perturbations.
For h=a^2 I the mixed rows make xi^x, xi^y constants. The longitudinal
row gives D(a xi^z)=0, keeping the integration constant. At z=0
the first derivatives of both background charged scalars vanish,
while u is nonzero. The zero variation of v there forces the phase
rotation parameter to vanish. At z=pi/2 the nonzero u' and the
vanishing variation of u then force the longitudinal constant to
vanish. The remaining transverse translations produce zero trace.
The compatible nonzero trace is therefore outside these residual
spatial and constant phase directions. Its full time-gauge and
symplectic pairing assessment remain open.

## Evidence

- [Full matrix executable](../../../Analysis/MasterTests/rtau_density_residual_matrix_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_density_residual_matrix_v1_20261127/receipt.json),
  13/13 checks, 572 pins, byte-identical replay.
- [Reflection and witness audit](../../../Analysis/MasterTests/audit_rtau_density_residual_matrix_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_density_residual_matrix_audit_v1_20261127/receipt.json),
  19/19 checks, 574 pins, byte-identical replay. This is a separate local
  analytic audit of the reduction and interval decisions.
- [First half-circle pivot enclosure](../../../Analysis/MasterTests/outputs/rtau_odd_density_pivot_v1_20261127/receipt.json),
  7/7 checks, 577 pins.
- [Refined pivot enclosure](../../../Analysis/MasterTests/outputs/rtau_odd_density_pivot_v2_20261127/receipt.json),
  7/7 checks, 580 pins.
- [Spatial and phase gauge exclusion](../../../Analysis/MasterTests/outputs/rtau_density_gauge_exclusion_v1_20261127/receipt.json),
  7/7 checks, 577 pins.
- [Exact rational pivot and correlated-trace audit](../../../Analysis/MasterTests/outputs/rtau_odd_density_pivot_audit_v2_20261127/receipt.json),
  9/9 checks, 583 pins.

All six receipts replayed byte for byte with their original source
and sidecar bytes and timestamps preserved.

The result retains the prepared root, action, projected inverse, full
momentum lift and original charge dependencies. Physical admission,
symplectic normalization, coupled evolution and Rule 9 remain separate.
Next apply the initial presymplectic form to this root-specific tangent
and construct an independently constrained partner. Verify the charge
and gauge quotient before using it in the ordinary-to-quartic pairing.
