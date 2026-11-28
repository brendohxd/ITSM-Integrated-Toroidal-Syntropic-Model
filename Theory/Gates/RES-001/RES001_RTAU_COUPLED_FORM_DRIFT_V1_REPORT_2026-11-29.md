# A09.2 coefficient-rate test of the registered coupled energy

29 November 2026. The action-derived ordinary Ward energy and
the existing periodic cross transformation leave the unbounded
coefficient-rate contribution of the fast graph energy intact.
Their terms are bounded on the same compatible high/low momentum
probes. The projected original-momentum density lift also has
a bounded coefficient-rate contribution in the ordinary spatial
norm. This rejects this particular way of absorbing the rate.
An action-based correction, stronger spatial domain, and actual
finite-time evolution remain open.

The calculation follows the
[frozen criteria](RES001_RTAU_COUPLED_FORM_DRIFT_V1_SPEC_2026-11-29.md)
and keeps the original momentum, periodic means, and prepared test
families from the
[fast graph form result](RES001_RTAU_MOVING_FAST_FORM_V1_REPORT_2026-11-29.md).

## Both action cross directions on the compatible probes

Use \(Y=(w,Q,P_o)\) for the eighteen ordinary slots, \(F=(\zeta,\xi)\)
for the force pair, and \(\mathcal P=D^{-1}(1-\mathrm{mean})\) for the
original normalized periodic primitive. The current energy construction
pulls back the ordinary Ward form and the fast graph form on
\(U=(Y,F)\) by \(\mathcal T=I+i\mathcal P C\). The original \(L^2\)
ordinary norm, including both zero-speed directions, is sufficient for
the comparison. The new fast factor is the graph energy of the last
test. This is a test of that specified candidate, with no assumption
that it already symmetrizes the full operator.

In the
[generic action cross formulas](RES001_RTAU_NORMAL_FORM_TIME_DRIFT_V1_REPORT_2026-11-14.md)
let \(A_f=\left(\begin{smallmatrix}0&\kappa a_\phi\\-d&0\end{smallmatrix}\right)\),
\(d=bNv\kappa\), \(C_{of}=-B_{of}A_f^{-1}\),
\(C_{fo}=A_f^{-1}B_{fo}\). The only nonzero forward column of
\(B_{of}\) is the auxiliary column into ordinary momenta. The second
reverse row and the ordinary density column of \(B_{fo}\) vanish.
After the inverse, the only nonzero forward column is the clock-momentum
column, with

\[
 (C_{of})_{P_j,\xi}
 =-i(D\psi)\left[\partial_{q_j}\log v+
                         \frac{\partial_{q_j}\kappa}{\kappa}\right].
\]

In particular this expression is independent of the force Legendre
mass and canonical clock momentum. The mass-dependent reverse block
and its rate still have zero density column. These are identities
of the chosen action principal blocks, including the generic
geometry derivatives, independent of the magnitude of the rate.

For both compatible momentum probes from the previous calculation
\(\delta q=0\), \(\zeta=0\), and the only independent momentum is
\(\xi\). The reconstructed longitudinal momentum is an eliminated
slot, so \(Q=P_o=0\) and \(Y=(w,0,0)\), with \(w\) retained. Therefore

\[
 (\mathcal T U)_f=F,\quad
 (\delta_{\rm rate}\dot{\mathcal T}U)_f=0,\quad
 (\mathcal T U)_o=Y+i\mathcal P(C_{of}F).
\]

The ordinary drift through the cross map is
\(i\mathcal P((\delta_{\rm rate}\dot C_{of})F)\). The coefficient
variation is bounded in \(L^2\) from the \(H^1\) configuration rate
and the \(L^2\) clock-gradient rate. Multiplication by \(F\in H^1\)
preserves \(L^2\) on the circle, and the left primitive maps \(L^2\)
to \(H^1\) with norm at most \(\sqrt 2\), preserving every output
mean in the change of variables. The nonzero ordinary correction
and its rate are both included.

The
[ordinary action energy](RES001_RTAU_ENERGY_TIME_DRIFT_V2_REPORT_2026-11-14.md)
is obtained from the material ordinary kinetic/gradient blocks,
their shift Schur complement, and the stationary-coordinate map.
Their selected principal coefficients depend on the configurations
after material conversion. The ordinary force and regulator are absent
from these Hessian blocks. On the certified inverse branch, the
ordinary matrix rate variation is bounded in \(L^\infty\) by smooth
finite-dimensional inverse and product differentiation using the
bounded \(H^1\) configuration rates. This accounts for the ordinary
weight and both zero-speed coordinates.

## Projected original-momentum density input

For a pure clock momentum probe, let \(e\) be the normalized
reconstructed longitudinal metric momentum in the original chart.
The generic
[other-action canonical current](RES001_RTAU_OTHER_PLANAR_OPERATOR_V2_REPORT_2026-11-25.md)
has improvement \(F_0=N\gamma h^{iz}p_{V_i}-N M_P^2\,{\rm
curvature\_flux}/2\). It is independent of the metric momenta.
At fixed configurations the momentum variation of the compensated
density thus contracts \(e\) with the other-action material velocity
divided by \(Nv\). No derivative of \(e\) enters. The compensated
normal form on these probes is

\[
 w=-(RV_e/(Nv))\cdot e-c\,\mathcal P\xi,\qquad
 c=\frac{(\kappa\,{\rm tr}K-2K^{zz})D\psi}{v\kappa}.
\]

The clock-configuration term \(-\alpha D\chi\) is zero because
the original probe has \(\chi=0\). For fixed \(\xi\), differentiate
the projected normalized primitive defining \(e\). Its coefficient
rates involve \(h_t,D\psi_t\), the weight and its normalizing
constant. The variation of the primitive input remains in \(L^2\);
the normalizers differentiate by the finite-dimensional inverse
identity. Thus the rate variation of \(e\) is bounded at least in
\(L^2\) on these \(H^1\) probes. The compatibility conditions hold
at the prepared slice; the projected lift's derivative need not itself
be a homogeneous compatible tangent.

The other-action material velocities are smooth functions of the
ordinary canonical momenta, \(q,Dq\), and the lapse. Their rate
variations are bounded in \(L^2\) if the ordinary Euler rate is.
For the prepared high-frequency *background variation* the original
ordinary Euler rows give this bound: the other-action flux has only
first derivatives of the fields and rates in the weak action, and
its divergence uses the bounded \(H^2\) configurations, \(H^1\)
material velocities and \(H^2\) shift variations. The only
additional contributions come from the force and regulator.
The force has no ordinary spatial gradient input. In the regulator
\(bNvZ^2/2-d(D\psi)DZ+\beta dZ(D\psi)^2\), the ordinary fields
occur algebraically through \(Nv,\kappa\). Thus its ordinary Euler
variation contains at most \(D\zeta\), bounded in \(L^2\).
Its clock Euler row is different and contains \(D^2\zeta\).
There is no transfer of that rate through the ordinary temporal
Legendre block. These facts give the \(L^2\) bound for the variation
of the rate of \(RV_e/(Nv)\). The \(c\) rate is bounded in \(L^2\)
by the same material rate and \(D\psi_t\) bounds. In terms of the
extrinsic curvature, its material-velocity formula is the one
where the shift-gradient time variation cancels. This keeps the
same fixed-original-chart coefficient \(c\).

In differentiating \(w\), the bounded \(e\) and
\(\mathcal P\xi\) multiply these \(L^2\) coefficient rates.
The rate variation of \(w\) is consequently bounded in ordinary
\(L^2\). Both the primitive means and the time variation of the
weight used in the longitudinal primitive are included in the
estimate. This step tests the given original-momentum input map.
Transporting the fixed-I/U1 domain and the other independent
free slots through an evolution remains a separate requirement.

## Comparison and next calculation

The full pulled-back form's coefficient derivative has a weight
variation and two cross-map variations. On the selected probes
the fast output and its map-rate contribution are as above.
The ordinary terms, including the projected density input rate,
have bounded matrix elements, while the fast coefficient-rate
form is unbounded by the previous actual-background construction.
Therefore the registered ordinary Ward factors and left-primitive
cross transformation cannot provide the required cancellation
in this coefficient-rate contribution.

This calculation does not evaluate all terms from the full
linearized evolution, its moving constraint/charge domain, or the
derivative of a different energy. A next deciding calculation is
to test a correction that uses the force momentum equation
directly, including its fast spectrum and its interactions with
the ordinary sector, or to obtain a propagating stronger
regularity domain. The known coefficient bounds are initial-slice
bounds, with no finite-time estimate inferred.

The block/current checks pass 10/10. Audit V1 is retained with
two symbolic fixture failures. V2 fixes the inequality parametrization
and uses expanded differences for the equivalent expressions. The
separate controls pass 8/8. Review DEFERRED. R-tau UNADOPTED.
physics_pass=false. gate_effect=NONE.

- [Calculation receipt](../../../Analysis/MasterTests/outputs/rtau_coupled_form_drift_v1_20261129/receipt.json)
- [Separate control receipt](../../../Analysis/MasterTests/outputs/rtau_coupled_form_drift_audit_v2_20261129/receipt.json)
