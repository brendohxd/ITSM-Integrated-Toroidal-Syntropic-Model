# A12.1 ND-GR two-sentinel likelihood comparison — 18 December 2026

Replacing negative cylindrical squared speeds with zero before
evaluating the speed likelihood recovers the reported posterior mean
\(\chi^2/N\) to within 0.01 for CamB and F583-1. Rejecting those draws
yields substantially larger values. The floor gives roughly 97% and
99.9996% posterior weight, respectively, to draws with at least one
negative raw squared speed. Log evidence still differs by more than
two natural-log units. The calculation therefore identifies a
consequential support convention and leaves the published inference
unreproduced. The paper does not establish which convention produced
its results. [Kumar, Enzi and Bacon, v1](https://arxiv.org/pdf/2612.15602v1)

| Galaxy and model | Published \(\chi^2/N\), Fig. 4 / Table 9 | Calculated \(\chi^2/N\) | Published \(\ln Z\), Fig. 4 / Table 10 | Calculated \(\ln Z\) |
|---|---:|---:|---:|---:|
| CamB cylindrical, reject negative | 1.07 / 1.08 | 1.706 | −26.8 / −26.9 | −28.173 |
| CamB cylindrical, floor at zero | 1.07 / 1.08 | 1.078 | −26.8 / −26.9 | −24.664 |
| F583-1 cylindrical, reject negative | 0.57 / 0.58 | 1.567 | −86.4 / −86.6 | −96.474 |
| F583-1 cylindrical, floor at zero | 0.57 / 0.58 | 0.571 | −86.4 / −86.6 | −84.075 |
| CamB isolated MOND | 36.12 | 36.152 | −182.3 | −182.463 |
| F583-1 isolated MOND | 1.94 | 1.943 | −98.2 | −98.201 |

Taking the absolute gas contribution has no effect on CamB's
positive-only gas series. For F583-1 it moves the reject-arm
\(\chi^2/N\) from 1.567 to 1.602, away from the reported central
value. The isolated MOND comparator recovers both figures under the
same observed speeds, errors and Gaussian normalization. That helps
localize the reproduction discrepancy to the cylindrical model or
its statistical treatment. A constant applied to all model
likelihoods for a galaxy cannot reconcile its cylindrical evidence
while preserving the MOND agreement.

All registered QMC variants meet the numerical thresholds.
Independent ODE integration agrees with the F583-1 analytic forward
solver to \(1.42\times 10^{-10}\,(\mathrm{km/s})^2\) on the
registered fixtures. Adaptive and fixed quadrature independently
agree for the MOND integrals. The initial run stopped at the source
pin check due to a transcribed hash. The next run stopped at
serialization on a NumPy Boolean. Those local failure records were
preserved. The successful integration receipt and the literature
reference audit each replayed byte for byte.

The original receipt preserves the initial F583-1 MOND reference,
which transcribed the nearby F568-3 value of 2.60. The separate
reference audit corrects it to 1.94 and records the figure and
appendix figures separately. None of those reference values enters
the priors, forward model, likelihood or integration. The table
above uses the corrected comparison.

Replay with NumPy 2.3.5, SciPy 1.16.3 and one OpenBLAS thread.
Run `python -B control_v1.py NEW_RECEIPT.json` from its source directory
or invoke it by full path. Then run `python -B compare_references_v1.py NEW_RECEIPT.json NEW_REFERENCE_AUDIT.json`.
Original likelihood evaluations or posterior draws would allow a
direct check of the support rule and the remaining evidence
normalization. The 143-galaxy production comparison and the separate
ITSM sampling hold remain open. Rule-9 review is deferred,
`physics_pass=false` and `gate_effect=NONE`.
