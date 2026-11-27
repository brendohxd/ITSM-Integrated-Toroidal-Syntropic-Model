# A09.2 actual initial trace and finite density-source compatibility

27 November 2026. The actual initial projected trace enclosure and six-row
diagnostic are COMPLETE_SCOPED for the registered source. Three original
rows vanish exactly. Compatibility of that individual source is
INCONCLUSIVE. In a distinct, frozen four-dimensional source span at
least one nonzero linear compatible direction exists for each fixed
prepared root. Numerical coefficients for such a direction remain OPEN.

R-tau UNADOPTED; G1-G6 INCOMPLETE; MAT-001 BLOCKED; K_Q NOT_DERIVED;
V NOT_COMPUTED. review_status=DEFERRED; Rule9_cleared=false;
physics_pass=false; gate_effect=NONE.

## Actual reconstruction of the second source

The [frozen specification](RES001_RTAU_ACTUAL_TRACE_RECONSTRUCTION_V1_SPEC_2026-11-27.md)
sets w_o=cos(3z) and xi=zeta=0. All other free data, original mean targets
and target charges vanish. The nonzero-mean auxiliary datum from the
[preceding negative control](RES001_RTAU_ACTUAL_AUXILIARY_ORACLE_V1_REPORT_2026-11-27.md)
is preserved. The new source has zero external auxiliary forcing, but
the trace induces v L f in the original range equation.

On the prepared original chart, h=a^2 I, N=exp(-beta psi), and M=N a^3.
The local normalized trace/current row uses the actual
[other action](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md):

    a2 f'' + a1 f' + a0 f + P_e dot delta e - alpha chi' = w_o.

Its trace coefficients contract the full local action arrays with
tau=(a^2,0,0,a^2,0,...), including tau' and tau''. The curvature
coefficient is -1/a^2 and the local clock correction is
alpha=-(p F_ps+F_s). Both the total force momentum in the longitudinal
constraint and the force expression across the positive-Y branch are
retained. The canonical evaluator keeps the same prepared configuration
profiles and inherited full rate/shift root enclosure. Four non-grid
checks compare the principal term with the metric formula and force
momentum with the unsplit action.

For source f, use the zero-external-source
[auxiliary flux reconstruction](RES001_RTAU_WEAK_JOINT_RANGE_V2_REPORT_2026-11-25.md)
with g=v L f and the weighted integration constant. The zero original
clock mean fixes the remaining additive constant of chi. In the
[original momentum convention](RES001_R4C1_RTAU_COUPLED_PERIODIC_INVERSE_V1_REPORT_2026-11-01.md)
the transverse terms are -p_x f and -p_y f plus their individually
normalized multiples of a^-2. With P=p_hxx+p_hyy,

    R = a/2 * (lambda' P - P')
    g_long = R f + pi_psi chi'/(2a)
    delta p_z = P f/2 + (W+C)/a,   W' = g_long - mean(g_long).

The flux primitive constant C preserves the original momentum mean.
The original local longitudinal defect is -2a mean(g_long). Replacing
it with a constant in the original coordinate would change the
equation. The two transverse residuals vanish by the original
periodic-derivative identities. The matter-phase charge U1 has zero
tangent because the matter configuration and free matter momenta
have zero variations for this source family.

## Error enclosure and original rows

Use f_trial=(16/161)cos(3z), the exact response of the retained reference
operator for this source. On 64 equal coordinate cells the original
action coefficients and all integrals entering the trial response are
enclosed over the entire cells. No interpolation or Fourier quadrature
claim is needed for these enclosures. The inherited joint gain,
including the fixed-chart norm transfer, turns the L2 residual bound
<0.050103 into an H1 trace error <0.132911. A separate exact-rational
bound on the H^-1 residual, using the whole-root perturbation estimate
instead of re-evaluating the interval cells, gives H1 error <0.125934.
The reference trial has H1 norm approximately 0.222218. Thus the
unique projected trace is nonzero on this source. The interval
route bounds the trial clock-gradient L2 error by 0.000033959.

Propagate the trace bound through the auxiliary and longitudinal means.
For the original current use the
[density dictionary](RES001_RTAU_DENSITY_CHART_BRIDGE_V1_REPORT_2026-11-25.md)
and the explicit off-range correction -b R_aux mean(N Z).
The original rows have the following outward-rounded enclosures in
the registered normalization:

| Row | Enclosure or identity |
|---|---|
| Auxiliary weighted mean | [-2.307410e-5, 2.310965e-5] |
| Transverse x momentum | Exactly zero |
| Transverse y momentum | Exactly zero |
| Longitudinal weighted momentum mean | [-4.818685e-4, 4.818685e-4] |
| Original I charge | [-0.1403825, 0.1403436] |
| Original U1 charge | Exactly zero |

These bounds neither admit nor reject this particular source. The
large width of the original I interval makes it especially unsuitable
for a rank decision. The quantitative bounds are initial and linear.
They do not supply coupled kinetic signatures or an evolving background.

## Four-source result and its limit

The [second frozen specification](RES001_RTAU_DENSITY_SOURCE_KERNEL_V1_SPEC_2026-11-27.md)
uses cos(3z), sin(3z), cos(4z), sin(4z). Their exact normalized L2 Gram
matrix is I/2. The three exact-zero residual identities above hold
for all four and for any combination in this pure corrected-density
family. At a fixed root, the three remaining original rows define a
linear map from this four-dimensional span into three real numbers.
It includes the full original I residual. The kernel has dimension at
least one, whether or not the map has rank three.

If the trace vanished for a nonzero source, the homogeneous auxiliary
input and fixed zero means would force zero clock and momentum
responses, and the trace equation would then force w_o=0. The
weak projected operator has H1-to-H^-1 norm <1.28 in the original
coordinate, using the reference bound 17/16, the full correction,
the inverse measure, and the clock feedback. On this span,
||w_o||H^-1 >= ||w_o||L2/sqrt(17). Consequently every compatible
direction with unit L2 source norm has ||f||H1>0.189. This existence
statement applies at each fixed root of the inherited enclosure.
Its coefficients may depend on the root. It establishes compatible
initial constraint/charge directions only. A particular compatible
combination, its gauge quotient and its physical normalization are
unresolved.

## Evidence and next step

- [Actual trace executable](../../../Analysis/MasterTests/rtau_actual_trace_reconstruction_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_actual_trace_reconstruction_v1_20261127/receipt.json),
  13/13 checks, 563 pins.
- [Separate analytic and norm audit](../../../Analysis/MasterTests/audit_rtau_actual_trace_reconstruction_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_actual_trace_reconstruction_audit_v1_20261127/receipt.json),
  14/14 checks, 565 pins. This audit does not re-evaluate the interval cells.
- [Finite source kernel executable](../../../Analysis/MasterTests/rtau_density_source_kernel_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_density_source_kernel_v1_20261127/receipt.json),
  12/12 checks, 568 pins.

All three executions replay byte for byte. The most recent receipt
verifies 568 source pins and preserves source and sidecar timestamps.

Inherit the prepared action and root, projected joint solve, original
momentum range, corrected density and off-range current dependencies.
Local auditing does not clear Rule 9. The next calculation is to reuse
the actual background coefficients across all four sources, replace the
single reference trial with a residual-controlled solve, and bound the
actual 3-by-4 residual matrix tightly enough for a named compatible
direction or rank disposition. Full physical admission and cross
pairing remain dependent.
