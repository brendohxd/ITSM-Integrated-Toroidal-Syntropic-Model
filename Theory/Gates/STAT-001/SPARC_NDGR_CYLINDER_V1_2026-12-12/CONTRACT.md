# Cylindrical ND-GR forward solver and CamB sentinel

Reproduce the published cylindrical radial model, Eqs. 39–44 and 74, on the
frozen local CamB curve. Use the signed SPARC component convention and the
published nominal geometry and Table 3 priors. CamB is the first retained
galaxy in Table 9 and has no bulge. The likelihood includes the ordinary
Gaussian velocity normalization. A prior draw with a negative circular speed
squared anywhere on the observed grid has zero likelihood. Preserve the
published data-dependent velocity scale for this in-sample reproduction.

Test the analytic interval integrals against adaptive quadrature and test
the full solution against a separate initial-value integration. Use four
scrambled Sobol integrations with nested resolutions, fixed seeds and a
predeclared numerical gate: finest replicate spread and pooled last-level
change below 0.15 in log evidence and 0.05 in posterior mean chi-square per
point. Report weighted ESS and fitted support. Compare with the rounded
published CamB values within 0.25 in log evidence and 0.10 in chi-square
per point. Retain discrepancies. This sentinel is methods only.

If uniform-prior quadrature misses its numerical gate, retain that receipt.
Use a distinct scrambled Sobol mixture with one eighth uniform coverage and
seven eighths in a box spanning disc M/L [0, 0.5], log-amplitude [−3, 0],
and the full length and mode-ratio ranges. The importance weights divide by
the full mixture density. This changes the integration proposal alone.
