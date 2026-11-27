# A09.2 actual initial auxiliary coefficient and range test

27 November 2026. The auxiliary coefficient and zero-trace clock-gradient
calculation is COMPLETE_SCOPED. The frozen datum is REJECTED by an
original linear constraint. Full actual-field reconstruction, physical
admission and evolution remain OPEN. R-tau UNADOPTED; G1-G6 INCOMPLETE;
MAT-001 BLOCKED; K_Q NOT_DERIVED; V NOT_COMPUTED.
review_status=DEFERRED; Rule9_cleared=false; physics_pass=false; gate_effect=NONE.

## Frozen question and result

Apply the [frozen contract](RES001_RTAU_ACTUAL_AUXILIARY_ORACLE_V1_SPEC_2026-11-27.md)
and the [projected joint solve](RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_REPORT_2026-11-25.md)
to the prepared nonconstant input zeta = 1/4 + cos(3z), with zero other
independent data as declared. The original auxiliary residual mean
R_aux is in [-0.254259, -0.245741], using outward rounding of the
exact-rational audit. The original local equation has defect -R_aux/v,
so the input is incompatible. This is a negative control on a specified
source on the actual prepared background. Its constant component tests
whether reconstruction improperly discards the original mean restriction.
The datum does not represent an admitted physical mode.

## Coefficients and interval evaluation

In the original coordinate and normalized periodic mean, write the
prepared scale as a = exp(lambda), lambda = cos(z)/13000, the volume
as v = a^3, and psi = (cos(z)/29 + cos(2z)/31)/1000. The actual lapse
is exp(-beta psi), beta = 2/5. The other quantities are

    a_flux = v h^zz = a
    L = Delta_h psi = a^-2 (psi'' + lambda' psi')
    b_aux = a psi'
    Z = -L.

The transverse metric trace variation G -> (1+t f)G multiplies both v
and a_flux by 1+t f at fixed longitudinal metric. Differentiating
v^-1 D(a_flux D psi) therefore gives C f = v^-1 D(b_aux f) - L f.
The executable checks this exact identity and evaluates the formula
against the canonical geometry at four separate non-grid points.
The configuration profiles are fixed by the source chart. Shift and
rate root uncertainty stays in the inherited whole-root feedback and
gain bounds.

At f=0 compute g = -v zeta and its actual mean, then enclose the
origin-based primitive of g-mean(g). Normalize its flux by the
constant k = -mean(a^-1 primitive)/mean(a^-1). For each equal cell,
integrating the entire interval range times the cell length encloses
the integral. A partial cell length is enclosed by [0, 2*pi/n].
This gives enclosures of the continuous zero-trace inhomogeneous clock
gradient from 256 and 512 cells without a spectral tail assumption.
The arbitrary constant in the chosen primitive cancels against k.
The independent additive clock mean is still prescribed; this step
computes the gradient only. A flat periodic sine test needs k=1/3 in
this primitive convention. Dropping it fails its mean condition.

## Why the unknown trace cannot restore compatibility

Set r = 1/13000 and use normalized original-coordinate circle norms.
Then ||zeta||_2 = 3/4, ||r_w||_-1 <= (5/11)||L||_infty||zeta||_2,
and the inherited flux bound gives
||k_external||_2 <= exp(4r)||zeta||_2. The norm factors for the fixed
chart and its inverse are bounded above by 2, including transfer of
the clock gradient. Indeed J, 1/J <= exp(2r) and |D_z log J| <= r.
The weak scalar transport uses the dual test-function Jacobian. The
projected joint gain G and feedback bound B thus give the deliberately
conservative estimate

    ||f||H1 <= 4 G (||r_w||_-1 + B exp(4r)||zeta||_2) < 24.972.
    |mean(v L f)| <= exp(3r) ||L||_infty ||f||H1 < 0.004085.

The enclosing residual is mean(-v zeta) + mean(v L f).
The 512-cell calculation gives [-0.265804, -0.234196], rounded outward.
The exact-rational check uses the explicit mean of zeta, bounds the
weight difference by the geometric-series bound on exp(3r)-1, and
independently obtains the tighter residual enclosure above.

The correction to the original I charge from this auxiliary defect is
-b R_aux mean(N Z). Periodic integration by parts gives

    mean(N Z) = -mean(N a^-2 psi' (beta psi' + 3 lambda')).

The exact-rational audit uses trigonometric orthogonality for the
unweighted product and bounds the effect of N a^-2 in uniform norm.
It encloses the correction in [-5.841e-10, -5.634e-10], rounded outward.
This is one contribution to the original I residual. The total I
residual and the other four uncomputed rows remain open. Nothing in
this result establishes how a rotating laboratory source couples to
matter or to the plenum.

## Reproducibility and next calculation

- [Interval calculation](../../../Analysis/MasterTests/rtau_actual_auxiliary_oracle_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_actual_auxiliary_oracle_v1_20261127/receipt.json)
  record 23/23 checks and 558 source pins.
- [Separate exact-rational audit](../../../Analysis/MasterTests/audit_rtau_actual_auxiliary_oracle_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_actual_auxiliary_oracle_audit_v1_20261127/receipt.json)
  record 9/9 checks and 560 source pins. Both receipts replay byte for
  byte. The local audit inherits the projected-solve operator bounds
  and is not independent scientific review.

Retain the rejected source. For a separate source, use the now-tested
auxiliary evaluator alongside an actual trace/current action evaluator.
Reconstruct the non-symmetry field with controlled integration and
operator-application errors, then evaluate all six original rows. A source
whose free forcing has zero weighted auxiliary mean is a useful next
candidate, but its trace-induced mean and the other rows still determine
compatibility. Carry the projected-solve, weak-range, corrected-density
and prepared canonical-geometry review dependencies forward.
