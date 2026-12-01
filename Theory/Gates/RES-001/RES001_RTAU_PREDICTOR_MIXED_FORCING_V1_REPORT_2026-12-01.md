# A09.2 mixed energy check for the recentered predictor residual

1 December 2026. The predictor residual has the spatial regularity
needed for a compatible tangent forcing. On the existing certified
energy domain, a forward estimate retains the weighted potential,
both periodic changes, and the original finite coordinates.
The resulting forced linear estimate is far too loose to validate
the full predictor segment.

## Forward forcing and compatibility

The difference between the velocity of the reconstructed predictor
and the original vector field is tangent at the predictor wherever
the original smooth compatible flow is defined. The predictor obeys
the original static spatial rows and both charges, and the original
vector field obeys their differentiated equations. Thus this
difference has zero linearized residual at that point. To use it
at a different background, one must first transport it in compatible
coordinates and bound that transport. The estimates below apply to
a forcing with the stated physical norm bound at the same certified
background as the tangent operator.

Extract the fixed free configuration gradients from the \(H^1\)
configuration component, the free momenta from \(L^2\), and the
already anchored corrected density from \(L^2\). The auxiliary and
canonical clock slots already have \(H^1\) control. Use the original
weighted momentum and clock means, moduli and free finite means.
The derivative is bounded by one in these Sobolev orders. The fixed
transverse difference, the normalized mean functionals with
multiplier bound two, and inclusion of all finite components give
a sufficient component-sum extraction bound 32. The harmonic
forcing is zero for the specified autonomous harmonic history.

For a compatible forcing in the incoming norm of the mixed owner,
form the two weighted fast slots and retain the full affine
potential. With the inherited coefficient envelope \(C=10^{300}\),
the weights each cost at most \(C\), the linear potential plus
identity costs at most five in transported norms, and its
inhomogeneous part costs \(C^{28}\). Thus the untransformed
mixed slot norm is bounded by \((1+10C+C^{28}+C)\) times the
incoming norm. The two periodic changes cost at most
\((3/2)10^{174}\), and the square-root energy upper multiplier
is \(10^4\). With the finite term and the initial extraction,
the forward forcing cost fits \(10^{8600}\).
This uses the forward potential estimate. The inverse energy
recovery bound does not supply a forward forcing bound.

## Linear estimate and numerical decision

Let \(e\) satisfy the forced compatible tangent equation on a
supplied smooth exact background in the old certified energy
domain, with zero initial data. Let \(L=10^{28202}\) be its
homogeneous energy-rate cap, \(g=\sqrt{\mathcal E(e)}\), and
\(b(t)\) the same-background forcing norm in square-root energy.
The energy derivative acquires the term
\(2\mathcal E(e,f)\), with \(\mathcal E(\cdot,\cdot)\) denoting
the associated bilinear form and \(f\) the forcing.
Regularizing the square root and taking the limit gives
\[
 g(t)\le\int_0^t e^{L(t-s)/2} b(s)\,ds .
\]
If the compatible forcing in the physical slots is bounded by
\(10^{368}t\) there, the mixed bound permits
\(b(t)\le10^{8968}t\). For \(t\le10^{-28203}\) the conditional
linear norm is then below \(10^{-47438}\). This time example
evaluates the transfer formula on any already supplied background
within its hypotheses. It does not establish a numerical residence
time or compare the predictor with an actual trajectory.

The two losses at the full predictor segment are distinct.
At \(t=10^{-401}\), \(Lt=10^{27801}\). A sufficient bound for
less than twofold amplification would be \(L\le10^{401}\)
on that segment. Even discarding amplification, the crude forward
factor times the integrated physical forcing bound is
\(10^{8166}\). A useful result needs both a much sharper norm
transfer and a much sharper estimate of the energy's rate, or
a different controlled comparison. These are upper estimates.
They do not diagnose growth or instability in the model.

The old homogeneous energy is proved on a smaller starting
neighborhood than the full recentered graph. To turn this into
a trajectory-error certificate, align the coefficient domains,
derive nonlinear comparison or a validated solution homotopy,
and control higher norm recovery. The immediate numerical target
is the actual forward forcing and symmetric energy work on the
prepared and displaced compatible jets. The published loss can be
traced to the affine reconstructed potential and the product of
source and inverse caps in the homogeneous energy. Repeating the
same coarse estimate with further decimal rounding cannot address
the reported losses.

[Main calculation](../../../Analysis/MasterTests/outputs/rtau_predictor_mixed_forcing_v1_20261201/receipt.json)
passed 5/5. The [separate forced-response control](../../../Analysis/MasterTests/outputs/rtau_predictor_mixed_forcing_audit_v1_20261201/receipt.json)
passed 4/4. Both replayed byte for byte. Strong recovery for
predictor error, dynamical coupling error and a useful physical
interval remain OPEN. Review DEFERRED, physics_pass=false, gate_effect=NONE.
