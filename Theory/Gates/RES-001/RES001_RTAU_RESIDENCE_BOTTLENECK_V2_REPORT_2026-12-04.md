# A09.2 independent bottlenecks in the first residence budget

This screening calculation applies to the registered R-tau comparator and its existing sufficient majorants. It evaluates the numerical value of the existing proof after neutralizing one contribution at a time as a diagnostic. The comparator, original equations and energy are unchanged. `physics_pass=false`, `gate_effect=NONE`. Rule-9 review is deferred.

## Threshold and counterfactual

The [V2 transition budget](RES001_RTAU_TRANSITION_BUDGET_V2_REPORT_2026-12-04.md) bounds \(\dot{\mathcal E}\le L\mathcal E\) on the original smooth compatible domain. On \(T=10^{-401}\), an energy-rate envelope \(L\le 10^{401}\) suffices for square-root energy amplification at most \(e^{1/2}<2\). This is a sufficient threshold for that proof, independent of the additional requirement to fit a propagated strong error within the chart overlap.

Use the published unrounded terms in the V2 calculation. Isolate the ordinary Schur source, the transported material potential and its separately paired geometric term, and the finite-partner work. Take the unchanged conversion from the V2 source norm to the extended energy. The resulting bounds fall in these decades:

| V2 contribution | Interval containing the value of its published majorant |
|---|---:|
| Ordinary Schur source work | \([10^{18554},10^{18555})\) |
| Transported material potential work | \([10^{17435},10^{17436})\) |
| Finite-partner work | \([10^{9374},10^{9375})\) |
| Direct geometric potential work | \(10^{1400}\) |
| Local ordinary principal work | \(10^{220}\) |

The large values here are bounds, without any implication that actual work is large or positive. Even an exact cancellation of the ordinary Schur source would leave the existing assembled rate proof above the sufficient threshold. Even discarding every converted source term in this diagnostic would leave the published finite-partner and geometric work bounds above threshold. Thus replacing only the leading source majorant cannot turn this budget into a residence certificate. A direct work estimate needs to cover the ordinary, reciprocal/potential and finite blocks in a common energy or supply separate small upper bounds that fit a common budget.

## Implication for the next direct calculation

Use the [static Schur flux split](RES001_RTAU_STATIC_SCHUR_FLUX_WORK_V1_REPORT_2026-12-04.md) for the ordinary contributions, but evaluate the symmetric work with the same input normalization for all blocks. The prepared anchor is the first useful control. Retain the original weighted means, projected Green correction, lapse and finite partners. At finite mode count, decompose the numerical symmetric work into ordinary, transported potential and finite contributions, compare their sum with the full form, and check that the result is unchanged under an equivalent compatible basis. An anchor calculation can reject proposed cancellations or calibrate size. To certify residence, it needs space-frequency control and coefficient and reconstruction drift bounds on the common moving domain. The strong forced-error conversion remains a separate requirement. No physical or chart-clearance conclusion follows from this screen.

The first arithmetic check used rounded source scales to guess the two decades. It failed the decade check and is preserved. V2 uses the exact inherited rational caps.
