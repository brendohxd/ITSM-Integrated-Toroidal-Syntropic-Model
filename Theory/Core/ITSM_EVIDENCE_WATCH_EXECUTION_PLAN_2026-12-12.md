# ITSM Evidence Watch execution plan — 12 December 2026

## Objective

Turn the 29 November and 3, 5, 7 and 11 December evidence-watch results,
plus the relevant VENUS and CMB controls from 25–27 November, into
reproducible ITSM calculations and validation tests. The native goal executes
the work in the order below. Independently executable control work may
continue while a dependent physics route is held. A paper, schedule report
or numerical comparator provides a test or control at its declared scope.

## Priority 1 — Pressure and observable metric

1. **Virial and pressure closure.** Start with Avelino–Pinto
   [2612.04127](https://arxiv.org/abs/2612.04127). Reproduce the tensor
   virial identity, then derive the corresponding balance for the current
   action's stress, energy exchange, and boundary conditions. Distinguish
   fixed physical regions, expanding comoving regions and the entire
   periodic cell. Separate total conserved stress from sector pressure.
   Check localization, self-gravity, boundedness and the dominant energy
   condition individually. Apply the result first to the existing
   confined/no-exchange control, then any admitted plenum/reservoir sector.
   Deliver a derived balance and a scoped decision on whether circulation
   or another explicit term can sustain negative average pressure.
2. **Euclid directional weak lensing.** Start from the A04.4–A04.5
   quadrupole and the same-action metric constraints. Derive both Bardeen
   potentials, their slip, and the Weyl potential for the shared matter
   geometry. Use an independent ray/projection control and verify the GR
   limit, spherical result, shear signs, and quadrupole orientation.
   If the comparator's static action supplies only a force potential,
   identify the missing metric equation before any fit. When supported,
   predict the isotropic and anisotropic shear for the [Euclid
   selections](https://arxiv.org/abs/2612.06413), including early/late type,
   light alignment, line of sight, PSF leakage, estimator calibration,
   redshift, covariance and selection. Use the measured shear statistics
   with a matched elliptical-NFW control.
3. **Tensor propagation.** Reuse the same-action quadratic equations.
   Derive the directional characteristics and delay for the GW170817
   line of sight with emission-delay uncertainty. Use the [Palatini
   vector-vacuum paper](https://arxiv.org/abs/2612.02501) as a derivation
   comparator. Treat pre-existing speed and arrival-delay measurements as
   external constraints. Scope parity, polarization and environmental
   ringdown comparisons separately.

## Priority 2 — Independent observations and reproducible controls

4. **ND-GR SPARC control.** Reproduce the [143-object
   analysis](https://arxiv.org/abs/2612.15602), including masks, priors,
   model statistics, and the full 175-galaxy coverage ledger. Compare the
   same cohort and nuisance treatment against the registered controls.
   Until matching supplies an ITSM prediction, any empirical ITSM-shaped
   curve remains methods only. Retain the existing 18-object sampling hold.
5. **Strong lensing and clusters.** Reproduce the [contrast-likelihood
   control](https://arxiv.org/abs/2612.02902) on matched mocks before a
   [VENUS](https://arxiv.org/abs/2611.33142) held-out image-plane fit. Audit
   source selection, mass sheets, magnification and, where supported,
   time-delay H0 with common likelihood conventions. Derive one common
   metric solution for lensing, dynamics and gravitational redshift and
   check [GRAGAS](https://arxiv.org/abs/2612.15641) on equilibrium mocks.
   Keep merger dynamics separate. Add observed [SZ gas
   profiles](https://arxiv.org/abs/2611.34405), mass/redshift scaling,
   scatter, selection and feedback, and compare [dissipative SIDM
   profiles](https://arxiv.org/abs/2612.02780) and [cooling
   curves](https://arxiv.org/abs/2612.15647) under matched conditions.
   Derive a loss or redistribution law before collapse-fraction comparisons.

## Priority 3 — Cosmological and early-structure likelihoods

6. **Einstein–Boltzmann closure and GRAVITAX.** Derive mu(k,z), Sigma(k,z)
   and the extra state and exchange equations from the action. Test
   whether a two-function closure is sufficient across independent initial
   data. Validate any [GRAVITAX](https://arxiv.org/abs/2612.06208) adapter
   against an independent solver before a likelihood run. Reproduce the
   external GR/null control while theory inputs are pending. Carry both
   [CMB acoustic versus late-time lensing controls](https://arxiv.org/abs/2611.33334)
   and [model-dependent neutrino mass](https://arxiv.org/abs/2612.04453)
   into common-prior fits. Compare ITSM, its Q=0 limit, LambdaCDM, CPL and
   emergent energy using identical data. Include [SN selection
   amplitudes/offsets](https://arxiv.org/abs/2612.06929), report joint
   shifts and evidence, and retain uncorrected SN fits as diagnostics.
7. **Ly-alpha.** Derive the scale- and redshift-dependent matter and
   flux-power response. Reproduce [DESI shape-sensitivity
   controls](https://arxiv.org/abs/2612.02564) and [PRIYA/eBOSS
   controls](https://arxiv.org/abs/2612.15935). Validate the ITSM
   mapping with hydrodynamic anchors before using a likelihood. Vary IGM
   and observational nuisances. Legacy response-amplitude bounds apply
   only to the corresponding shapes.
8. **JWST and little red dots.** Add [ZENITH-z13](https://arxiv.org/abs/2612.06395)
   to the spectroscopic branch and model the joint luminosity, size and
   selection-conditioned count with cosmic variance. Reproduce
   [merger compaction](https://arxiv.org/abs/2612.04417) and SIDM controls.
   Compare virial and scattering interpretations of broad lines and
   preregister a distinguishing observable across size, abundance and
   inferred mass. Action-derived growth and an astrophysical forward
   model are prerequisites for an ITSM interpretation.

## Execution, delivery and stopping conditions

- Prioritize an admissible MAT-001 identifying input when one becomes
  available. Preserve the distinct residue and nonlinear normalization
  requirements. Prior results, the standalone context optimizer, the
  core integrity documents, and the live gate owners govern execution.
- Freeze assumptions, source versions, controls and acceptance before each
  calculation. Keep original artifacts, failed attempts, sidecars and
  unrelated work. Log every supported result and substantive obstruction
  on the owning route. Rule-9 is deferred for bounded provisional work.
  Do not promote claims or change a parent action without authorization.
- Work through supported milestones automatically. Use Medium for routine
  preparation and reporting; use the operator's confirmed High setting for
  hard derivations, requesting a switch only when required. No independent
  model dispatch, new paid runtime, deployment or publication is authorized.
- **At each substantive checkpoint, including a reproducible negative
  decision**, update the owning reports, RESEARCH_ROUTES.md, handoff,
  review register and CHANGELOG.md. Update the README when its summary
  changes. Hash all changed files. Verify the exact staged tree using a
  new manifest, create an SSH-signed scoped commit, push the recovery
  branch, and verify the exact remote commit, tree and GitHub signature.
  Use the established noreply author identity. Carry work forward from
  the verified checkpoint. Preserve unrelated manuscripts and edits.
- A formal plan or blocked-input report cannot complete a dependent
  calculation. Pursue other supported work and keep remaining milestones
  open. Ask for decisions only when an action change, new identifying
  input, or genuinely required authorization is needed. Use native
  blocked status only under its three-turn rule.
