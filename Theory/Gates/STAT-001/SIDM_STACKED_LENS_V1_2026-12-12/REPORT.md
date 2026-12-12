# Cosmological dissipative SIDM density and lensing comparison

**12 December 2026 · Methods only · Rule-9 deferred**

I recovered the simulation curves and points from the vector paths in
[Koushal, Banerjee & Adhikari v1](https://arxiv.org/pdf/2612.02780v1).
The mild-dissipation model, d(1,0.2)-600, has the smallest sum of squared
residuals in units of the plotted errors across the eight bins shared by
all four curves. The strong curve is clipped or absent at the four
innermost data radii. Those bins are omitted from the four-way comparison.

| Curve | Eight common bins | All bins visible for this curve | Visible bin count |
| --- | ---: | ---: | ---: |
| CDM | 4.27 | 6.31 | 12 |
| Elastic SIDM | 3.77 | 5.68 | 12 |
| Mild dSIDM | 3.30 | 3.44 | 12 |
| Strong dSIDM | 6.95 | 6.95 | 8 |

These are descriptive graphical residual sums. The figure shows 12 of the
15 bins described in the weak-lensing comparison. The calculation uses
the displayed point centers and the drawn error bars, with interpolation
of the curves in the plotting coordinates. It does not invert the
[Shin et al. survey covariance](https://academic.oup.com/mnras/article/507/4/5758/6366263)
or reapply the survey selection. In the first common bin, at
0.913 comoving Mpc/h, the strong curve is 2.05 displayed error bars above
the point. Formal model exclusion or preference requires the original
data vector, covariance, halo ensemble and survey forward model.

## Density and projected redistribution

In the separately selected Figure 5 simulation stack, the strong case
has a density ratio to CDM of 0.556 at 0.05 Mpc/h and 0.724 at
0.2 Mpc/h. The mild case has ratios 1.279 and 0.983 at those radii.
Figure 5 uses virial masses between 1 and 2 times 10^14 solar masses/h.
Figure 7 selects a sample at a mean M500c of 2.72 times 10^14 solar
masses/h and uses a z≈0.48 snapshot. The extracted 3D and 2D profiles
therefore belong to different selections. The 3D result does not
reconstruct the 2D simulation stack.

The compensated projection test moves one unit of mass from an outer
shell into a compact sphere. At projected radius 0.5 in fixture units,
the surface density decreases by 0.537 while the excess surface density
increases by 1.340. Cylinder volumes agree with numerical integration
of the projected surface density. Both changes vanish outside the perturbation. This
demonstrates the mechanism by which a central concentration can increase
lensing even where the local projected density falls.

## Reproduction

Use `python -B audit.py <versioned-pdf> --output <fresh-directory>`
with PyMuPDF, NumPy and SciPy. The [trace](results/figure7.csv) and
[receipt](results/receipt.json) replayed byte for byte. The PDF hash is
pinned in the executable. No particle-output archive was located in the
checked public preprint links. A matched ITSM comparison needs the
physical redistribution law, an admitted lensing map and common
cosmological initial conditions. Independent Einstein–Boltzmann null
controls can proceed while those remain open.
`physics_pass=false`, `gate_effect=NONE`.
