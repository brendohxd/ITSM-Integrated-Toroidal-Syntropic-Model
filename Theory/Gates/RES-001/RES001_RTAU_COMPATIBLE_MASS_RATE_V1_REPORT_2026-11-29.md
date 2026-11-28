# R-tau force-mass rate on compatible initial perturbations

29 November 2026. A09.2 component. The second-derivative term in the
[raw mass rate](RES001_RTAU_FAST_MASS_RATE_V1_REPORT_2026-11-29.md)
survives the exact auxiliary and spatial momentum reconstruction on a
family satisfying the six original linear rows and fixed-charge conditions.
Consequently the supplied spatial norms alone cannot bound the mass rate
in \(L^2\), even on the compatible initial linear domain.
The [contract](RES001_RTAU_COMPATIBLE_MASS_RATE_V1_SPEC_2026-11-29.md)
uses the registered action and root throughout.

## Compatible high-frequency clock directions

Use the original prepared chart \(h=a^2 I\), \(a=\exp(\lambda)\),
\(D=\partial_z\), \(s=D\psi\), \(\kappa=a^{-2}\) and \(M=Na^3\).
Choose a nonzero smooth cutoff \(\vartheta\) supported strictly inside the
positive-half-circle cell 2 of the mass-rate enclosure. On that patch
use the clock configurations \(n^{-3}\vartheta\cos(nz)\) and
\(n^{-3}\vartheta\sin(nz)\), each extended by odd reflection to a smooth
periodic profile. Their gradients are even and have zero mean.

For any such clock \(\chi\), use the
[configuration lift](RES001_RTAU_CONSTRAINED_FAST_TEST_LIFT_V2_REPORT_2026-11-27.md)
with \(d_\chi=D\chi\), \(\xi=\delta\Pi_\psi=0\), corrected density input
\(w_o=0\), and zero free ordinary slots and added momentum means.
The prescribed clock supplies the source to the same projected trace
operator \(f=-G_\Sigma S_w(d_\chi)\). The trace \(f\) is odd. The original
auxiliary slot is

\[
 \zeta=-\kappa[D^2\chi+(D\lambda)D\chi+sDf] .
\]

The full local auxiliary equation vanishes with this choice. The even
longitudinal source is \(R f+\Pi_\psi d_\chi/(2a)\), with \(R\) as in the
configuration lift. Denote its actual mean on the two profiles by
\(\ell_c,\ell_s\). Take the coefficients
\((A_n,B_n)=(\ell_s,-\ell_c)/\sqrt{\ell_s^2+\ell_c^2}\) when their norm
is positive and \((1,0)\) otherwise. Linearity makes the original
longitudinal residual exactly zero. This construction uses true root
functionals, including the normalization constants in the reconstructed
momenta. No numerical decision on whether a pivot vanishes is required.

The two transverse rows still vanish by their periodic divergence
identities. The variation of original \(I\), with its regulator term
retained, is odd. The U(1) tangent vanishes because its free matter
variables are fixed. The original clock mean and momentum means are
fixed. This is a linear configuration tangent at the prepared event,
using its original spatial chart and the parent charge/volume witnesses.

## Spatial orders and the actual rate

For the combined \(\chi_n\), \(\|D\chi_n\|_2=O(n^{-2})\),
\(\|D\chi_n\|_{H^1}=O(n^{-1})\), and \(\|\chi_n\|_{H^3}=O(1)\).
The projected trace bound gives \(\|f\|_{H^1}=O(n^{-2})\) since
the clock source uses the gradient and the normalized momentum
primitive of that gradient. The local density equation has principal
trace coefficient \(-a^{-2}\), bounded away from zero. The two transverse
momentum variations are smooth multiples of \(f\) plus normalized
constants. The reconstructed longitudinal momentum is a smooth
multiple of \(f\) plus a normalized primitive of \(Rf+\Pi_\psi
d_\chi/(2a)\). These maps send \(f\in H^1,d_\chi\in L^2\) to
momenta in \(H^1\). The smooth lower coefficients and the local density
equation therefore give \(\|f\|_{H^2}=O(n^{-2})\), then
\(\|f\|_{H^3}=O(n^{-1})\) after one derivative. This yields a uniformly
bounded \(\zeta\) in \(H^1\) and

\[
 D^2\zeta=-\kappa D^4\chi_n+O_{L^2}(1).
\]

The full positive-branch Legendre map bounds material rate variations in
\(H^1\) from \(q\) in \(H^2\) and momenta in \(H^1\). The normalized
periodic shift formula, with the physical modulus rates and fixed
harmonic data, gives \(H^2\) shift variation. Pullback by the fixed
positive chart Jacobian preserves those orders. The coordinate-rate
variations of \(q\) and \(D\psi\) are consequently bounded in \(L^2\).

In the [exact clock current](RES001_RTAU_ACTUAL_FORCE_PAIR_V1_SPEC_2026-11-05.md)
the divergence \(D(bM\kappa D Z)\) is the only source of \(D^2\zeta\).
Its other variation \(D(\delta(bM\kappa)D Z)\) is bounded. The remaining
regulator terms involve at most \(D\zeta\). The force-gradient flux
involves \(D^2\chi\) and the first spatial derivatives of the reconstructed
metric, frame and lapse. The shift current retains both
\(D(\Pi_\psi\delta S)\) and \(D(S\xi)\). The compensated local source
has \(\delta\Sigma=\alpha D\chi\) because the free density input and
clock momentum variation are zero. This gives, in the original chart at
the prepared event,

\[
 \delta(\partial_t\Pi_\psi)= bM\kappa D^2\zeta + O_{L^2}(1),\qquad
 \delta(\partial_t a_\phi)=\mathcal C D^2\zeta+O_{L^2}(1) .
\]

The second identity uses the exact rate chain of
\(a_\phi(q,D\psi,\Pi_\psi)\). The coefficient variations multiplying
smooth background rates are lower order. Changing to a material rate
subtracts bounded advection terms on this family. No restriction is
imposed on the future corrected-density rate.

On the support in cell 2 the leading coefficient
\(\mathcal C\kappa\) is bounded away from zero. On that patch,
\(D^4\chi_n=n\vartheta(A_n\cos(nz)+B_n\sin(nz))+O_{L^2}(1)\).
The Gram matrix of the two oscillations weighted by
\((\mathcal C\kappa\vartheta)^2\) tends to half its weight integral times
the identity. This gives a uniform positive lower bound over all unit
pairs \((A_n,B_n)\). It follows that the \(L^2\) norm of the compatible
mass-rate variation grows at least linearly with \(n\) up to a bounded
remainder, even though the spatial input norms stay bounded.

## Consequence and controls

The compatible mass-rate loss rules out controlling the moving graph
energy by an \(L^2\) or stronger rate estimate inferred from the supplied
spatial norms. A weaker quadratic-form estimate or a further coupled
energy cancellation remains possible. This result concerns the prepared
linearized action rate, with no finite-time flow or nonlinear domain
admission asserted. The high-frequency sequence tests a functional
estimate and does not define a physically accessible ultraviolet range.

The action-current and auxiliary differentiation checks and the separate
Fourier/parity controls pass 8/8 and 8/8. The continuum order and
compatibility argument above uses the exact trace inverse and original
residuals. The Fourier control uses a constant-coefficient comparison
for derivative orders only. Review DEFERRED. R-tau UNADOPTED.
physics_pass=false. gate_effect=NONE.

- [Calculation receipt](../../../Analysis/MasterTests/outputs/rtau_compatible_mass_rate_v1_20261129/receipt.json)
- [Separate control receipt](../../../Analysis/MasterTests/outputs/rtau_compatible_mass_rate_audit_v1_20261129/receipt.json)
