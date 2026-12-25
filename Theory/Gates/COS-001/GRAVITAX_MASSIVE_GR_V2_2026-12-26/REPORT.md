# A11 · Massive-neutrino response in GRAVITAX and CAMB

26 December 2026

The original flat massless-GR comparison replays on the expanded grid.
Adding massive neutrinos keeps absolute linear power within the frozen
2% tolerance, but both massive cases miss the tighter tolerance on
the change of power relative to the massless case. The two solvers also
give different scale dependence for the cold-plus-baryon to total-matter
ratio. The adapter stays open for massive-neutrino response work.

| Sum of masses | Max. absolute power difference | Max. log mass-response difference | Max. difference in log cold-plus-baryon / total | Max. H(z) difference |
|---:|---:|---:|---:|---:|
| 0 eV | 0.203% | — | Below numerical precision | Below 0.000001% |
| 0.06 eV | 0.756% | 0.00607 | 0.00307 | 0.0579% |
| 0.15 eV | 1.436% | 0.01333 | 0.00768 | 0.1535% |

Power and its ratios are compared at 19 physical wavenumbers from
0.005 to 0.5 per Mpc at each of z = 0, 1 and 2. The thresholds for the
two log-ratio columns are 0.005 and 0.001, respectively. Increasing
CAMB's accuracy settings changes its power by less than 0.00065 in
log units over the grid. At 0.15 eV CAMB's cold-plus-baryon to total
matter ratio differs from unity by up to 0.0229 in log units.
The actual present matter densities of CAMB and GRAVITAX differ by
less than 4 × 10⁻⁸ in physical-density units for these inputs.

The field-definition audit uses the shared adiabatic transfer branch
to infer the neutrino-to-cold transfer ratio from total and cold-plus-baryon
power. At 0.005 per Mpc and z = 0 its 0.06 eV value is approximately
0.42 in CAMB and 0.74 in GRAVITAX. At 0.5 per Mpc both are much closer
to the smooth-neutrino limit. Separating the two matter fields is
necessary even if one only intends to compare the shape of a response.
The audit localizes where the field difference is large without
identifying a cause in the solver.

The five-node follow-up tightens the GRAVITAX solve tolerances to
2 × 10⁻⁵ and increases the matter hierarchy truncation from 25 to 35.
On those nodes this changes log power by at most 0.000278. The difference
from refined CAMB still reaches about 0.0141 at 0.15 eV. The tested
numerical refinements therefore leave the larger discrepancy open.

The independent control uses CAMB 1.6.6. GRAVITAX 1.0.0 uses its
Rodas5P performance preset on an isolated native-Windows CPU runtime.
The two codes use degenerate massive states and the nominal CDM
compensation in the contract. The primary solver receipts and the
field audit replayed byte for byte. The first execution stopped on a
syntax error introduced while building the comparison predicate. The
failed local script and log are preserved at SHA-256
`9300bb5d65ea4e88b487b1ced0cc11a02876d679787c8493a380151a75bfcb33`
and `fca897085a2524c191c46d0ff33f3a0c20db4cce9f1a1195151852eaf17dcd9d`,
respectively.

The dimensionless discrepancies in this control apply to the sampled
flat GR matter spectra. The CMB, a neutrino-mass likelihood and the
ITSM action-derived expansion and matter/Weyl closure remain open.
Rule-9 deferred, `physics_pass=false`, `gate_effect=NONE`.

For replay, use the [pinned wheels](wheel_pins.json) in a local target
and the CPU environment documented in the previous GR comparison. Run
`python -B control_v2.py SOLVER OUTPUT_DIR --mass MASS` for each solver
and mass, using `camb_refined` for its accuracy check, then
`python -B control_v2.py compare OUTPUT_DIR`. Run
`python -B field_audit_v2.py OUTPUT_DIR` and
`python -B refinement_v2.py OUTPUT_DIR MASS` for the follow-ups. The
last script was run for both nonzero masses.

[Published GRAVITAX description](https://arxiv.org/html/2612.06208v1) ·
[CAMB source](https://github.com/cmbant/CAMB) ·
[Comparison](results/comparison.json) · [Field audit](results/field_audit.json)
