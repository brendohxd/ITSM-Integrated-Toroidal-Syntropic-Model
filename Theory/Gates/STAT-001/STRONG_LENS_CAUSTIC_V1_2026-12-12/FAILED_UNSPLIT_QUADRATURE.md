# Preserved unsplit quadrature failure

The first run stopped at the frozen 0.0001 log marginal convergence gate.
For the first selected-disk, sigma=0.01 group, the 192 versus 384 node
maximum differences were 3.873e-13 for the exact selection integral and
1.343e-4 for the determinant-floor integral. The unsplit integration used
one Gauss–Legendre interval after the transformation
`beta/beta_caustic = u (2-u)`. The final version splits that same integral
where the eigenvalues' absolute magnitudes coincide on the negative-parity
branch. No error threshold, source population or likelihood was changed.
