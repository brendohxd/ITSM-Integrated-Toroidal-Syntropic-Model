# A09.2 one extra spatial order at the prepared ordinary anchor

The exact prepared root admits quantitative ordinary rate bounds one
order above the chart inputs. The new bounds are at the prepared state,
including its registered root uncertainty. They are not uniform along
the displaced predictor.

| Quantity | Order | Upper cap |
| --- | --- | ---: |
| Adapted ordinary configuration rate | \(H^4_x\) | 3.173880 |
| Adapted ordinary canonical momentum rate | \(H^3_x\) | 2.983651 |
| Original ordinary Euler flux components, with derivatives and measure in \(x\) | \(H^3_x\) | 0.196099 |

The exact dyadic numerators are 53248864, 50057342 and 3289995 over
\(2^{24}\). The flux row in the table is the original action flux
evaluated in the adapted spatial coordinate, with no transformation of
its component weights claimed by that row.

## Actual action and gauge

Use the 32 registered interval cells and the already enclosed first
through fifth shift derivatives of the exact periodic root. Compute
the ordinary local and flux arrays from the first action differential,
then obtain the canonical rate by the original flux divergence in
\(z\). The action evaluation keeps both the lapse and its derivative.
For the rate in \(x\), use the original tensor and canonical-density
weights and the differentiated coordinate drift. The longitudinal
modulus rate is the prepared weighted mean, not the unprojected
longitudinal component. The two transverse diagonal rate jets agree
and the transverse mixed rate vanishes in this prepared section.

With jet order four, the configuration rate can use all four
derivatives and the canonical rate uses at most three after the
Euler flux divergence consumes one. The gradient of the shift
requires the enclosed fifth derivative of the shift. The rate
calculation does not use a padded fifth jet of the action flux.
Use the inherited repeated \(D_x=J^{-1}D_z\) norm calculation with
the positive Jacobian and the same normalized spatial integral.

## What this supplies for continuation

The [range audit](RES001_RTAU_STRONG_CHART_RATE_GAP_V1_REPORT_2026-12-04.md)
located the missing ordinary derivative in the flux and configuration
rates. This calculation supplies that derivative at the anchor.
For the exact displaced predictor, the trace and shape complement
still need a spatially stronger reconstruction on a common domain.
The scalar trace principal coefficient is already separated from zero
at the anchor. The next step is to bound its extra-order inverse
with the actual differentiated curvature and momentum terms,
including the finite repair columns. Then check the higher clock,
regulator and corrected-density rates before composing a full
strong predictor defect. Useful duration and a new chart remain open.

[Outward interval receipt](../../../Analysis/MasterTests/outputs/rtau_prepared_ordinary_extra_order_v1_20261204/receipt.json).
Review DEFERRED, physics_pass=false, gate_effect=NONE.
