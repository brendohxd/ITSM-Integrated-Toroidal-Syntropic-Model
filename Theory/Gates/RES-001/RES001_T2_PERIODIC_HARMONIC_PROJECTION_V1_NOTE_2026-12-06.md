# Test 2 periodic benchmark: can the source generate a harmonic mode?

6 December 2026. **Force gradient unchanged at zero harmonic component. A physical velocity or exchange-current harmonic is undetermined.** The existing benchmark evolves a scalar on a fixed aligned frame and solves its contrast on a static snapshot. It supplies no evolving matter velocity one-form and no equation for the harmonic part of the syntropic exchange current.

## Equation and projection

The [T2P1 owning equation](RES001_R4C1_PERIODIC_FORCE_REPORT_2026-09-29.md#1-action-derived-equation-and-zero-mode) uses \(ds^2=-dt^2+a(t)^2\delta_{ij}d\theta^i d\theta^j\), with each \(\theta^i\) identified modulo \(2\pi\), periodic single-valued \(\psi\), and fixed aligned frame. The spatial snapshot takes \(a=1\), retains \(A,b,\beta\), prescribes a zero-mean density contrast and fixes the scalar contrast mean to zero. The contrast equation freezes time derivatives and the metric, frame and dust responses.

Write \(w=d_x\psi\), \(J=|\nabla_\theta\psi|\nabla_\theta\psi\), and \(P_H\) for the slice-wise harmonic projection of a one-form. Constant one-forms span the harmonic sector and the normalized volume mean gives \(P_H\), since the metric coefficients and volume factor are spatially constant. This projection on coordinate components commutes with time derivatives for \(a(t)\) spatially uniform. Differentiating the original scalar equation in space and projecting each term gives

\[
 -K_Q a^{-3}\partial_t(a^3\partial_t P_Hw)
  +3A a^{-3}\underbrace{P_Hd_x(\nabla_\theta\cdot J)}_{0}
  -b a^{-4}\underbrace{P_Hd_x(\Delta_\theta^2\psi)}_{0}
  -\beta\underbrace{P_Hd_x\rho}_{0}=0 .
\]

The time limb itself is identically zero in the periodic exact-gradient space: \(P_H w=P_H\partial_t w=0\) for any admissible \(\psi\) and initial scalar rate. This also holds for the conditional conformal force proportional to \(w\) and the auxiliary periodic Newtonian gradient. Exactness makes this particular one-form curl-free with zero circulation around all closed loops. A general one-form with zero harmonic projection may still have local vorticity or nonzero loop circulation.

The undifferentiated scalar instead has \(K_Q a^{-3}\partial_t(a^3\dot{\bar\psi})=-\beta\bar\rho\). Positive mean dust directly changes the homogeneous scalar momentum even from zero initial momentum. The nonlinear and regulator divergences have zero mean. This scalar mode contributes zero to \(w\). The static benchmark subtracts that homogeneous equation before solving the contrast and therefore does not supply a physical source-off time comparison.

## What the benchmark can check

The [weak-field manuscript](../../../Manuscript/CoreRecovery/sections/05_weak_field.tex#L68) sets the phenomenological exchange projection \(\mathcal S_Q\) to zero in its local-static baseline. The map from \(\delta Q^\mu_{\rm syn}\) remains undetermined. A periodic scalar source enters the projected equation for \(d_x\psi\) through its exact derivative and supplies no harmonic forcing there. It cannot substitute for a vector equation for matter velocity or the exchange current.

The nonlinear constitutive flux \(J\) is a separate field. Its harmonic projection need not vanish even when \(P_Hw=0\). The [original torus addendum](../ITSM_TEST_02_T3_TOPOLOGY_ADDENDUM_2026-09-25.md#registered-calculations) gives \(\left.\partial_\eta\langle|\partial_\theta\phi|\partial_\theta\phi\rangle\right|_{\eta=0}=4/(3\pi)\) for \(\phi=\sin\theta+(\eta/2)\sin2\theta\) in unit snapshot coordinates. This is an indirect algebraic generation of harmonic **flux** by the nonlinear constitutive term. It establishes neither a dynamical harmonic mode nor direct sourcing by \(\mathcal S_Q\). For the registered R4C1 cosine contrast the even source and unique convex minimizer give an even \(\psi\) under inversion, so the nonlinear flux is odd and has zero mean too.

Reusing the original solver at \(N=17,33\) gives relative static residuals below \(3.26\times10^{-8}\). All sampled harmonic components of \(w\), \(J\) and the spatial gradient of each static term are below \(8\times10^{-19}\) in absolute value. This checks the registered static setup. The exact projection result comes from periodicity. No time evolution of a matter velocity was available to run. [Numerical receipt](../../../Analysis/MasterTests/outputs/test_02_periodic_harmonic_projection_v1_20261206/receipt.json).

## Radians, turns and A09.2

With \(u=\theta/(2\pi)\) of period one, \(g_u=(2\pi a)^2 I\), \(dV_u=(2\pi a)^3d^3u\) and \(w^{(u)}_i=2\pi w^{(\theta)}_i\) as covariant components. Thus the physical orthonormal components, their normalized volume averages, and \(|w|_g^2\) agree. The FFT comparison of the same samples in both coordinates agrees within \(6\times10^{-17}\) in the gradient components. This change of coordinates fixes no acceleration coefficient.

The [A09.2 gauge owner](RES001_RTAU_PLANAR_GAUGE_DOMAIN_V3_REPORT_2026-11-19.md#general-planar-metric-and-coordinate-inverse) uses a general planar spatial metric and a shift reconstructed with a prescribed residual coordinate harmonic \(H(t)\). Its spatial gauge equation supplies no evolution law for \(H(t)\). The flat-snapshot mean test does not project a physical one-form on that metric. A separate test needs the metric-dependent projection and the actual constrained evolution of the specified physical field. The [first-overlap decision](RES001_RTAU_DIRECTIONAL_WORK_SPLIT_V1_REPORT_2026-12-06.md) leaves strong error and chart transfer uncertified. Chart exit alone supplies no evidence of blow-up, and a longer coordinate residence would still require physical norm and continuation estimates.

Review DEFERRED, physics_pass=false, gate_effect=NONE.
