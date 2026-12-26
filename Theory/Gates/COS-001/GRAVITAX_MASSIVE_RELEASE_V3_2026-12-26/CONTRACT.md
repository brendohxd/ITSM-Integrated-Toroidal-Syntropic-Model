# A11 · Massive-neutrino response across public solver releases

Reuse the V2 input grid, three cosmologies, field definitions, tolerances,
and executable. Compare GRAVITAX 1.1.0 and CAMB 2.0.5, the reference
generation used in the GRAVITAX paper, with the earlier GRAVITAX 1.0.0
and CAMB 1.6.6 outputs. Use separate workspace-only overlays so that the
original solver inputs and prior releases remain reproducible. Preserve the
prior CAMB accuracy refinement and GRAVITAX performance preset. This
isolates the release bundle effect, which can include changed defaults.

Calculate the cross-solver residual for all four version pairs. For each
case and field, decompose the change in log massive-to-massless response
into the two individual release shifts. Retain maximally discrepant
wavenumbers and redshifts, the background check, and the cold-plus-baryon
versus total-matter comparison. Report the ordering and size of residuals
without selecting a version by proximity to the intended result.

Check the installed release artifacts against pinned public wheels
and replay all new inputs. Public code changes may help localize a
discrepancy but are not evidence that a numerical issue was fixed.
Keep the action-derived ITSM matter and Weyl response, CMB spectra and
likelihood work open.

[Previous comparison](../GRAVITAX_MASSIVE_GR_V2_2026-12-26/REPORT.md) ·
[GRAVITAX 1.1.0](https://pypi.org/project/gravitax/1.1.0/) ·
[CAMB 2.0.5](https://pypi.org/project/camb/2.0.5/)
