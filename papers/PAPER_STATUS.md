# ITSM paper status and release requirements

Updated 13 December 2026. This is the index for current versions, release
requirements and research dependencies. The [research routes](../RESEARCH_ROUTES.md)
own the priority and execution order. The [dated release plan](Selective-Publishing-Plan/ITSM_RELEASE_ORDER_AND_COMPLETION_PLAN_2026-10-08.md)
preserves the earlier decisions and packaging history.

The four revised PDFs compiled locally and their version text and SHA-256
digests were checked. Author proofreading, independent review, exact
submission-package validation and authorization for external delivery are
separate. Current external deposit and submission status was unverified in
this checkpoint.

## P1 · Present-epoch scale matching

**Current candidate:** [v0.2.0-rc9 PDF](P1-Scale-Matching-Reconstruction/Boyd_2026_Present-Epoch_Scale_Matching_Cobs_Hygiene_v0.2.0-rc9.pdf).
[Revisions](P1-Scale-Matching-Reconstruction/REVISION_NOTES_v0.2.0-rc9.md) ·
[Submission checklist](P1-Scale-Matching-Reconstruction/SUBMISSION.md).

- **Ready for local review.** The normalization invariant and scoped
  consistency results stand on their own. The new force comparison shows
  why agreeing on a spherical curve leaves angular response open.
- **For release.** Proofread rc9, build and verify a portable rc9 source
  bundle, obtain applicable independent review, reconcile the draft or venue
  state against this exact version, and record the release decision.
- **For a predictive follow-up.** Identify the physical residue and nonlinear
  force normalization and establish the aspherical observation map.
  See [A04 and A13](../RESEARCH_ROUTES.md#main-register).

## P2 · Rectangular three-torus Casimir stress

**Current candidate:** [v0.2.0-rc6 PDF](P2-Rectangular-T3-Casimir/Boyd_2026_Anisotropic_Casimir_Rectangular_T3_Instantaneous-Closure-Control_v0.2.0-rc6.pdf).
[Revisions](P2-Rectangular-T3-Casimir/REVISION_NOTES_v0.2.0-rc6.md) ·
[Submission checklist](P2-Rectangular-T3-Casimir/SUBMISSION.md).

- **Ready for scoped local review.** The paper reports the negative result
  under the declared instantaneous closure. The
  [threshold check](../Theory/Verification/P2_THRESHOLD_V1_2026-12-13/REPORT.md)
  traces the main repeatability discrepancy to peak sampling.
- **For release.** Keep the original 18/19 FAIL and threshold limitations
  explicit. Proofread rc6, verify its portable package, obtain applicable
  review of the closure and numerical scope, and record the release decision.
- **For stronger precision or a new physical paper.** A certified threshold
  needs continuous-peak and numerical-error control. Dynamical or driven
  backreaction needs an independent physical result.
  See [A13 and the Casimir routes](../RESEARCH_ROUTES.md#main-register).

## Thermodynamics · Covariant entropy accounting

**Current draft:** [v0.7.2-conditional-draft PDF](Syntropic-Thermodynamics/Boyd_2026_Covariant_Entropy_Accounting_Interacting_Sectors_v0.7.2-conditional-draft.pdf).
[Revisions](Syntropic-Thermodynamics/REVISION_NOTES_v0.7.2.md) ·
[Submission checklist](Syntropic-Thermodynamics/SUBMISSION.md).

- **Ready for focused standalone review.** The covariant identity, compact
  boundary conditions and matched-equilibrium worked example make a coherent
  methods note. The example shows why local order alone cannot identify a
  driven entropy budget.
- **For release.** Complete an author cold read and independent thermodynamic
  review of the identities, system boundary and worked example. Confirm the
  standalone decision and exact package before external delivery.
- **For a positive cosmological mechanism.** Specify a physical state,
  constitutive exchange, coarse graining, entropy ledger and stability
  conditions. See [A14](../RESEARCH_ROUTES.md#main-register) and
  [A16.3](../RESEARCH_ROUTES.md#a163).

## R4C1 · Covariant finite-density exchange

**Current draft:** [v0.1.3-conditional-draft PDF](R4C1-Covariant-Exchange-Model/Boyd_2026_Covariant_Finite-Density_Exchange_Model_v0.1.3-conditional-draft.pdf).
[Revisions](R4C1-Covariant-Exchange-Model/REVISION_NOTES_v0.1.3.md) ·
[Submission checklist](R4C1-Covariant-Exchange-Model/SUBMISSION.md).

- **Ready for focused conditional review.** The action-level current
  derivation, periodic work and aligned tensor comparison supply a scoped
  contribution with explicit limitations.
- **For release.** Obtain author and independent variation, constraint and
  theorem-scope review. Verify the exact package and public-content
  suitability. Resolve the publication hold at the level of the claims
  proposed for release.
- **For a stronger physical paper.** Establish physical coupled evolution,
  a nonempty validity window, scoped GR compatibility and independent
  matching. See [A08, A09 and A14](../RESEARCH_ROUTES.md#main-register),
  including [A09.2](../RESEARCH_ROUTES.md#a092--moving-maps-and-coupled-energy).

## Other retained manuscripts

| Paper | State and next requirement |
|---|---|
| [P3 · Observational programme](P3-Observational-Program/README.md) | v0.1.1 legacy quarantine. A methods-only rewrite can use completed controls and predeclared falsifiers. A predictive paper needs derived observables and validated common likelihoods. See [A12](../RESEARCH_ROUTES.md#a12--evidence-watch-follow-through). |
| [P4 · SPARC kinematics](P4-SPARC-Kinematics/README.md) | v0.1.1 legacy quarantine. The comparator audits and unresolved diagnostics are methods evidence. A predictive paper requires MAT/DISK/STAT prerequisites, a physical force law, and held-out inference under matched nuisance treatment. See [A04 and A10](../RESEARCH_ROUTES.md#main-register). |
| [Core cosmology](../Manuscript/CoreRecovery/) | Working synthesis with a separately retained authority freeze. Update dependent claims when their owners close the physical prerequisites. See the [master-test index](../RESEARCH_ROUTES.md#master-test-index). |
| [Three-torus optics v0.7.3](T3-Illusion/Boyd_2026_Locally_Flat_Globally_Periodic_Light_Paths_and_Multiple_Imaging_v0.7.3.pdf) | Audience-facing introduction restored in the expanded methods draft with literature, catalogue figure, expanding-background kinematics and observational rejection criteria. [Revision note](T3-Illusion/REVISION_NOTES_v0.7.3.md) · [v0.7.2](T3-Illusion/Boyd_2026_Locally_Flat_Globally_Periodic_Light_Paths_and_Multiple_Imaging_v0.7.2.pdf) · [v0.7.1](T3-Illusion/Boyd_2026_Locally_Flat_Globally_Periodic_Light_Paths_and_Multiple_Imaging_v0.7.1.pdf) · [Historical v0.6.1](T3-Illusion/ITSM_T3_Illusion_v0.6.1.pdf). Independent review, a selection-aware cosmological comparison and a physical photon effect remain open. See [A06 and A12](../RESEARCH_ROUTES.md#main-register). |

## Maintenance

When a paper changes, update its VERSION or canonical version declaration,
versioned PDF, SHA-256 sidecar and dated revision note. Update this index
with the exact candidate and remaining requirements, and link back to the
owning research routes. Preserve older PDFs, their hashes and earlier
review records.
