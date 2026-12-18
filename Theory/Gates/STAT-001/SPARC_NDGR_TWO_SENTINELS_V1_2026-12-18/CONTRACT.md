# A12.1 ND-GR two-sentinel likelihood check

Retain CamB and add F583-1, a bulgeless opposite-control case with 25
radial measurements, negative gas entries, and a separately reported
cylindrical fit in Fig. 4. Reuse the existing checked forward solver
and full 175-galaxy coverage ledger. Inputs are pinned before running.

Use the full listed point set, the published cylindrical priors and
Eq. (79) with normalized independent Gaussian errors in speed.
The baseline uses signed SPARC baryonic contributions and rejects
negative predicted squared speeds. Evaluate two specific alternate
conventions, unsigned gas with rejection and signed gas with predicted
squared speed floored at zero. Also report the same-data isolated MOND
control of Eqs. (18)–(23), with the figure's RAR scale
1.2e-10 m/s², a uniform disc mass-to-light ratio from zero to ten,
and reject negative baryonic squared speeds.

For each galaxy, model and convention report the evidence and the
posterior mean chi-square divided by the number of data points.
Use four independent Sobol scrambles with 2^14, 2^16 and 2^18 points,
with a 1/8 full-support component and a 7/8 rectangular pilot proposal.
Obtain the rectangle from the union of the coordinatewise weighted
0.001 and 0.999 quantiles of the three model conventions from an
independent 2^15 Sobol pilot, padded by 0.02 unit-prior widths.
Renormalize by the exact mixture density. Compare the final estimate
to its previous resolution and the final replicate spread. Require
both changes and spread to be below 0.15 in log evidence and 0.05
in chi-square per point. Compare to publication arithmetic within
0.10 in chi-square per point, and for the previously pinned CamB
cylindrical reference within 0.25 in log evidence. Reuse the previous
solver's independent ODE/quadrature checks at F583-1. Verify MOND by
adaptive quadrature and a separate fixed Gauss-Legendre integral.

The alternative conventions are diagnostics, even if a numerical
coincidence brings one close to a published number. Full production
inference on 143 objects remains held until the baseline sentinel gap
is accounted for. The separate 18-object ITSM hold, Rule-9 deferral,
physics_pass false and gate_effect NONE remain in force.

Source: [Kumar, Enzi and Bacon, v1](https://arxiv.org/html/2612.15602v1),
Eqs. (18)–(23), (39)–(46), and (79)–(82), Tables 3–4 and Fig. 4.
