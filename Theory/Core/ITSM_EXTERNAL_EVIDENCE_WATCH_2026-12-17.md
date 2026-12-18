# ITSM evidence watch · 17 December 2026

Recorded 18 December 2026, Australia/Perth, after checking the five
primary records. These additions set comparison targets and controls.
ITSM predictions and observational fits remain open. The
[R4C1 entry disposition](ITSM_R4C1_GATE1_ENTRY_V1_2026-12-14.md)
continues to govern dependent tests.

## High priority within the observational programme

### Weyl potential from CMB lensing and galaxy tomography · A11 / A12

Grimm, Harscouet and Alonso combine CMB lensing with tomographic galaxy
samples at (z<3). Under the adopted Planck background, the global
amplitude is (A_J=0.936pm0.041), compatible with the GR reference
at approximately (1.6sigma). The first DESI Legacy Survey luminous
red galaxy bin at (z_{m eff}=0.47) is a local (2.5sigma)
discrepancy. This is a research preprint. [Primary source](https://arxiv.org/abs/2612.26464v1)

A future comparison must derive the cosmological Weyl potential
((Phi+Psi)/2) and evolve the full physical perturbations from
the selected action. Propagate the predicted redshift dependence
through the galaxy selections, survey window, bias treatment, scale
cuts and joint covariance. Use the same pipeline for GR, then vary
the background prior consistently. The single fitted amplitude cannot
stand in for the cross-spectra or determine an ITSM coupling. The
existing [local Euclid shear control](../Gates/MAT-001/MAT001_EW_EUCLID_METRIC_V1_2026-12-12/REPORT.md)
addresses a different observable and domain.

### Quadratic GR ringdown · A12.7

Crescimbeni and Carullo add the dominant ((2,2,0)	imes(2,2,0))
quadratic mode to the ((4,4)) harmonic of a TEOBResumS post-merger
model. Their numerical-relativity comparison for nonprecessing,
quasi-circular systems improves the mean mismatch by more than an
order of magnitude. The preprint studies waveform modelling and
includes no new observational detection. [Primary source](https://arxiv.org/abs/2612.25303v1)

Treat this as a GR null for a future torsional-residue test. Confirm
the exact model and numerical-relativity inputs before benchmarking
false positives on blind GR-only injections. Vary start time and
waveform uncertainty. Signal-recovery injections require a separately
derived and frozen ITSM detector-domain waveform, including frequency,
damping, polarization and relative amplitude. Use the same extraction
and residual statistic in both arms. This tests generated waveform
structure. GW170817 tensor speed and dark-siren propagation retain their
own controls.

## Additional comparison targets

### BAO phase diagram without supernovae · A11 / A12.5

Lin reports a roughly (2.4sigma) late-time slope discrepancy against
a nearly invariant LambdaCDM trajectory using DESI measurements,
including Ly-alpha full-shape information. The construction still uses
the recombination angular sound scale and the relation of the
recombination and drag-epoch sound horizons. The published article
treats the result as a null-test diagnostic. [ApJ article](https://doi.org/10.3847/1538-4357/aec1d2)

Use the common-covariance transverse and radial observables
(	heta_d=r_d/D_M(z)) and (Delta z/z=H(z)r_d/(cz)).
Recompute early-time ruler calibration if a selected action changes
it. Compare LambdaCDM, CPL and ITSM only after the action supplies
expansion, distances and both sound horizons. A reproduction of
the published GR control remains a distinct methods task.

### Gravity-selected O19 and O28 · A12.6

Tang et al. report two disturbed weak-lensing-selected systems whose
X-ray emission is offset from their galaxies. Both are relatively
X-ray faint. O19 is particularly cool for its weak-lensing mass, and
O28 is underluminous relative to its measured integrated Compton
signal. Two targets motivate tests of morphology and selection.
[Accepted A&A study](https://arxiv.org/abs/2612.27103v1)

Carry gravity selection and conventional merger controls into the
comparison. Jointly predict lensing, temperature, X-ray brightness,
SZ and cluster offsets using one metric and gas solution. Use shared
parameters across the merger suite and propagate projection and
selection. The observed offsets alone do not identify an ITSM mechanism.

### Full-shape and BAO cross-covariance · A11 / A12.5

Gambardella et al. validate an anisotropic cross-covariance treatment
for pre-reconstruction full-shape and post-reconstruction BAO on
simulation ensembles. In their tested configurations, omitting the
cross-block understates marginalized uncertainty by up to about
10% for (h) in LambdaCDM and 8% for (h,w_0) in wCDM.
The percentages depend on the analysis configuration.
[Primary methods preprint](https://arxiv.org/abs/2612.27132v1)

Trace sample, volume and reconstruction overlap in any proposed
joint likelihood. Identify the covariance blocks before combining
data. Validate any analytical cross-block against mocks for the actual
survey, statistics and physical response before inferring parameters
or model evidence. A mock-based or released GR covariance can serve
as a baseline without assigning its percentages to ITSM.

## Execution status

Source and route intake complete. All five routes are queued with the
Weyl and ringdown items first within this batch. Dependent tests remain
held pending their physical inputs. The native Evidence Watch goal remains
paused. Rule-9 review deferred, physics_pass=false, gate_effect=NONE.
