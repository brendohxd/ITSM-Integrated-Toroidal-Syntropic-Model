# H4 first canonical cell diagnostic · 12 December 2026

The 12 December H4 bound of 3.039 applies to the archived affine interpolants
on [6.19, 8]. This calculation compares their evolution with the
same-action quadratic Hamiltonian on the registered dimensionless FRW
background. The test covers [6.19, 6.20] at nine equally spaced points.
It uses the original fixed comoving mode, all six normalized entrance
coordinates, the same two readouts and no perturbation source.

For the quadratic Lagrangian with volume a^3 and matrices K, P and C,
canonical momentum is a^3(K xdot + P x). If R maps (x, xdot) to the canonical
state, the exact generators obey Rdot + R A = G R. The code evolves with G
and converts the incoming and outgoing state using the corresponding endpoint
maps. A separate symbolic check of this identity on coupled time-dependent
matrices also checked G's Hamiltonian identity and rejected dropping Rdot.

At 6.20 the full transfer discrepancy in operator norm was 18.3302025186.
The norms of the affine and canonical transfers were 18.3881973233 and
1.13659198474. The readout discrepancy was 1.29113672169e-5. Tightening
the numerical settings shifted the endpoint full transfer by 4.47870184e-6
and the readout by 1.24859142e-8. The endpoint background samples differ
from the archive by at most 1.31028521e-11 in the four integrated variables.
Repeating the first-cell comparison in the extended investigation reproduced
all nine records exactly.

At the entrance, a separate instantaneous directional stencil along the FRW
RHS gave an operator discrepancy of 1967.89962499 from the archived
normalized generator. Halving that stencil changed the estimate by
6.72280640e-5. Its largest entry was row 3, column 0 with zero-based indexing.
The endpoint difference is dominated by its first singular direction,
mainly normalized Xi position into Xi velocity. This projection does not
establish that the discrepancy is removable as pure gauge at finite q.
The data localize the discrepancy but leave attribution among the individual
differentiated terms open.

Next, compare the contributions of Kdot, Pdot and the normalization derivative
in this cell, with a same-background check and the appropriate finite-q
constraint and Ward identities. Evaluate the discrepancy on the physical
source-to-readout map before widening the interval. Continuous background
and transfer enclosures and a physical incoming-state amplitude remain open.

The original certificate is inherited within its affine scope. Review
DEFERRED, Rule9_cleared=false, physics_pass=false, gate_effect=NONE,
UVIR-003 IN_PROGRESS and MAT-001 BLOCKED. These files are local evidence;
writes to the repository failed, so the route and register edits are pending.
