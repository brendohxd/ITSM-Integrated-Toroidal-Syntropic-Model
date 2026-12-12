# A04.4 isolated quadrupole benchmark
Use unit Plummer monopole g_N=r/(1+r^2)^(3/2), a0=1 and a small l=2
source with radial coefficient r^2(1-r^2/4)^3 inside r=2. Same static
comparator operators as A04.3. Solve continuous interior and exterior
radial flux with regular central and decaying exterior asymptotic
conditions approximated by Robin rows. Compare cutoff radii
[0.001,100] and [0.0001,1000] and refine solver tolerance separately.
Use radial and angular test-particle acceleration on [0.2,8].
Require all component differences to exceed ten times the summed
boundary/solver discrepancy. No measured fit, covariant matching,
physical residue or global torus boundary claim.
