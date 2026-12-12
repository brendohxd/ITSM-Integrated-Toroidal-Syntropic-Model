# A04.5 velocity harmonics of the isolated quadrupole comparator

12 December 2026. Use the A04.4 Plummer benchmark and the equatorial
real m=2 component, normalized to cos(2 theta). Treat the disk tracers
as cold, passive and nearly circular. The perturbation is stationary
and aligned with the line of nodes. Select the forced solution and
omit free epicycles. The calculation has no tracer self-gravity,
pressure, pattern speed, measurement model or target galaxies.

For circular frequency Omega^2=g/R and epicycle frequency
kappa^2=g'+3g/R, let P(R) be the quadrupole potential coefficient.
The forced radius coefficient is X=-(P'+2P/R)/(kappa^2-4 Omega^2).
For radial velocity U sin(2 theta), U=-2 Omega X. For azimuthal
velocity relative to the local circular speed, use V cos(2 theta),
V=-P/(R Omega)-kappa^2 X/(2 Omega). This latter coefficient subtracts
the variation of circular speed across the radial displacement.
The line-of-sight residual divided by sin(inclination) contains
cos(theta) with coefficient (U+V)/2 and cos(3 theta) with coefficient
(V-U)/2. The code checks a symbolic forced-orbit solve and an independent
discrete ring projection. On the common grid the minimum detuning
abs(kappa^2-4 Omega^2)/Omega^2 is 0.46384 and kappa^2 is positive.

| Comparison | Maximum h3 difference per unit quadrupole | Shape residual after fitting one amplitude |
| --- | ---: | ---: |
| P0-B vs lambda=1/2 | 2.8234e-4 | 0.3444% |
| lambda=1/2 vs 2 | 4.5393e-4 | 0.5682% |
| lambda=2 vs 8 | 4.9800e-4 | 0.6509% |

Shape residual means the relative L2 norm in log radius after
minimizing over one overall amplitude. It is a percentage of the
third-harmonic template norm, not the galaxy rotation speed. Differences
survive cutoff and solver refinement but the residual shape differences
are small. A different source profile or tracer model could change them.
The result prioritizes an independently constrained quadrupole amplitude
or a quantified nuisance comparison before examining any observed galaxy.

The receipt replayed byte for byte. This is an observable template
for declared static controls. MAT-001 remains BLOCKED, physical matter
residue open, K_Q NOT_DERIVED, V NOT_COMPUTED, review DEFERRED,
Rule9_cleared=false, physics_pass=false, gate_effect=NONE.

[Receipt](receipt.json) · [Isolated model](../MAT001_A04_ISOLATED_QUADRUPOLE_V1_2026-12-12/REPORT.md) ·
[Harmonic velocity method](https://arxiv.org/abs/astro-ph/9707332).
