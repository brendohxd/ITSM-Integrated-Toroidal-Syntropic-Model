# A09.2 weak evolution residual of the recentered predictor

1 December 2026. The first constraint-exact R-tau predictor has
a weak evolution defect below \(10^{368}t\) over the registered
\(0\le t\le10^{-401}\) predictor segment. Its time integral is
below \(10^{-434}\). This is a forcing bound in the equations.
Turning it into a solution-error enclosure requires a stability
estimate valid for the predictor and the actual solution on the
same region, including the higher regularity needed for residence.

## Actual tangent and original weak rate

Write \(z(k)=k+w(k)\) for the joint trace and shape graph, and
\(R(z)\) for its physical reconstruction at the original fixed charges.
At the prepared root the two transverse diagonal metric rates agree.
The free difference has zero rate. The fixed transverse trace
coefficient is obtained by dividing the corresponding transverse
metric rate by the prepared trace section coefficient, or directly
reading the slot for the constant section convention. The metric
factor inverse in the former convention has \(H^3\) norm below two
by the positive prepared metric and the binomial estimates.
With the \(H^3\) product constant 32, the trace rate is bounded by
64 times the ordinary configuration rate. The shape rate is bounded
by twice the prepared reference rate, including the weighted mean
projection. The joint tangent \(v\) therefore has norm below
\(10^3\), using the actual prepared ordinary rate below 3.174 and
reference rate below 16.483. This avoids estimating the actual
rate by the worst-case source-to-trace inverse.

Use the component sum for physical weak rates, counting ordinary
configuration and canonical momentum in \(H^1,L^2\), clock
configuration in \(H^2\), the auxiliary and canonical clock in
\(H^1\), corrected density in \(L^2\), and the retained original
means and moduli. The original lapse and shift enter the rate
operator. The lapse differential is fixed by the clock,
\(N_t=-\beta N\psi_t\). The known weighted shift is reconstructed
at each state. The weak bound includes the full clock flux and
the original corrected-density compensations.

## Separate graph and vector-field derivatives

The supplied-trace lift gives reconstructed field displacement below
\(4(3000000)\|z\|\) at fixed clock mean. On the complex
\(10^{-65}\) joint disk the charge change is below
\((2\cdot10^{61})\|z\|\). The actual anchor is above \(1/6\).
The logarithm and lapse reconstruction therefore use their analytic
branches, including the original off-auxiliary contribution to the
charge. The full reconstructed displacement has envelope one there.
For the corresponding Cauchy estimates, the direct field lift
and the restored constant and lapse fit the loose cost
\(4(3000000)\|z\|+40|\bar I-I_*|/I_*\).
This gives \(\|DR\|\le2\cdot10^{65}\) and
\(\|D^2R\|\le16\cdot10^{130}\) on the inner disk.

Extend the original action rate \(X\) as a function of supplied
trace and shape. For the extension evaluate the same Euler,
Legendre, shift, auxiliary-rate and corrected-density expressions
using the reconstructed fields. Their agreement with the original
rates is required on the compatible graph. No off-constraint
evolution is used. On the smaller complex \(10^{-230}\) disk the
material and proper-rate changes are below one by the inherited
Legendre and composition bounds with the new supplied-trace input
distance. The weighted shift is an analytic matrix inverse and
periodic primitive with the same fixed harmonic. The ordinary
Euler products and full clock flux in the uniform-rate owner
are bounded by absolute algebra and Cauchy estimates; the same
bounds apply on this complex disk with the stated material and
proper-rate caps. The physical sum of weak rates then fits
the loose envelope \(10^{70}\). In particular the ordinary
momentum cap per component remains \(10^{62}\) and the
corrected-density cap remains \(10^{67}\). The resulting bound
on \(D(X\circ R)\) in supplied-trace coordinates is
\(2\cdot10^{300}\). It does not use the inverse of the nonlinear
trace solve.

On the joint graph \(\|Dz\|<2\) and
\(\|D^2 z\|\le 8\cdot10^{291}\) follow by differentiating
the static constraints twice with the same complement.
For the moving predictor \(P(t)=R(z(tv))\), the exact defect is
\(d(t)=P_t-X(P(t))\). At zero it vanishes by the original rate.
The derivative estimate keeps both terms in
\[
 d'(t)=D^2(R\circ z)(tv)[v,v]
       -D(X\circ R)(z(tv))Dz(tv)v .
\]
The rational caps sum to less than \(10^{368}\), and the
registered predictor segment stays within both inner disks.
The integrated defect follows by integrating the resulting
linear-in-time bound. Static compatibility and small forcing
on this segment still leave the solution's strong norm and the
dynamical coupling error open.

[Main calculation](../../../Analysis/MasterTests/outputs/rtau_predictor_defect_v1_20261201/receipt.json)
passed 6/6. The [separate curved-graph control](../../../Analysis/MasterTests/outputs/rtau_predictor_defect_audit_v1_20261201/receipt.json)
passed 4/4. Both replayed byte for byte. Next compare the defect
forcing with the mixed energy forcing norm and higher recovery
requirements before reusing the predictor to certify continuation.
Review DEFERRED, physics_pass=false, gate_effect=NONE.
