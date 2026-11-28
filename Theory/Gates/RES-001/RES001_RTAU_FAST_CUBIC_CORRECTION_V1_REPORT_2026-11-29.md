# R-tau direct cubic correction test on the prepared force branches

29 November 2026. A09.2. A bounded trilinear correction transported
by the registered frozen principal generator cannot absorb the tested
fast graph coefficient-rate term on its own. On compatible high/high/low
tests, the rate matrix element grows quadratically while the correction
transport grows at most linearly. This uses the actual variable prepared
coefficients and the two opposite force branches. A different leading
energy, a correction to a combined forcing with cancellations, and
finite-time evolution remain open.

The [contract](RES001_RTAU_FAST_CUBIC_CORRECTION_V1_SPEC_2026-11-29.md)
continues the
[coupled coefficient-rate test](RES001_RTAU_COUPLED_FORM_DRIFT_V1_REPORT_2026-11-29.md).

## Opposite-frequency packets on the actual compatible slice

Write \(a_\phi\) for the positive inverse clock mass, \(d=bNv\kappa\),
\(\omega=\sqrt{\kappa a_\phi d}>0\), and
\(A_f=\left(\begin{smallmatrix}0&\kappa a_\phi\\-d&0\end{smallmatrix}\right)\).
Let \(\mathcal G\) be the full 20-direction frozen-in-time differential
principal operator of the
[mixed assembly](RES001_RTAU_MIXED_PRINCIPAL_ASSEMBLY_V1_REPORT_2026-11-04.md).
The second-order part is \(-A_fD^2\) in the fast pair and zero in the
ordinary block. Keep the first-order terms, including both cross
directions. All coefficients here are their actual smooth prepared
functions on the original spatial circle.

Choose a smooth nonzero real cutoff \(\vartheta\) supported strictly
inside sign-resolved cell 2. Shrink its support if needed so the clock
part of the fixed compatible momentum probe \(G_0\) has strict sign.
The spatially varying phase is chosen so \(D\theta=\omega^{-1/2}\)
on this patch. Packets extended by zero off the patch are smooth
and periodic, independently of the global increment of \(\theta\).
Start with clock configuration \(n^{-3}\vartheta e^{in\theta}\).
Its auxiliary perturbation from the original constraint has principal
amplitude \(\beta=\kappa (D\theta)^2\vartheta\) at order \(n^{-1}\).
Add a fast canonical momentum with amplitude
\(i\omega\beta/(\kappa a_\phi n)\) times \(e^{in\theta}\).

Use the original projected trace solve at fixed clock configuration
with zero free ordinary configuration and momentum slots. In this
component set the free density input and clock momentum to zero.
From the
[configuration lift](RES001_RTAU_CONSTRAINED_FAST_TEST_LIFT_V2_REPORT_2026-11-27.md)
the bounded projected inverse gives \(\|f\|_{H^1}=O(n^{-2})\), and its
scalar elliptic row and the normalized momentum primitives give
\(\|f\|_{H^2}=O(n^{-2})\), \(\|f\|_{H^3}=O(n^{-1})\) and
\(\|f\|_{H^4}=O(1)\) by differentiation. The source is proportional
to the prescribed clock gradient plus its momentum primitive.
Assign \(\zeta=-\kappa[D^2\chi+(D\lambda)D\chi+(D\psi)Df]\), so the
original auxiliary equation holds exactly.

There is no parity assumption on these localized inputs. The remaining
original residuals of the projected configuration lift are finitely
many linear functionals of \(\chi\). They are bounded on \(H^1\):
the constraint and weighted mean rows use the bounded trace and
momentum lifts, and the integrated regulator terms linear in \(\zeta\)
can be integrated by parts once against smooth coefficients.
The original current and charge rows are retained in the functionals.
Subtract smooth preimages of the residual vector in its finite
dimensional range. A linear right inverse on that range exists by
choosing a basis of residual vectors of smooth inputs. Include the
clock mean among the functionals when taking this projection.
The smooth correction is \(O(n^{-2})\) in every fixed Sobolev norm,
since the trial is \(O(n^{-2})\) in \(H^1\). Reconstruct the trace,
momenta and auxiliary after this correction.

Separately use the pure momentum lift and its own original
longitudinal, charge and mean functionals from the
[graph-form owner](RES001_RTAU_MOVING_FAST_FORM_V1_REPORT_2026-11-29.md).
Its prescribed momentum packet is \(O(n^{-2})\) in \(H^{-1}\) by
one integration by parts against a test in \(H^1\) on the patch.
The smooth correction of these functionals is again \(O(n^{-2})\)
in any fixed Sobolev norm. The longitudinal momentum is given by its
original normalized primitive and affects the corrected density slot
of this piece. It gives \(w=O(n^{-1})\) in \(H^1\), because the momentum
source enters that slot only via normalized primitives with smooth
coefficients. The freely specified ordinary gradient and momentum
slots remain zero. All six original linear rows and the independent
means are satisfied by the sum of the two completed lifts.

Use the sum for \(U_n^+\) and its conjugate for \(U_n^-\). The
opposite branches have fast leading amplitudes
\((1,\pm i\omega/(\kappa a_\phi))\beta e^{\pm in\theta}/n\).
The auxiliary remainder is \(O(n^{-2})\) in \(L^2\) and \(O(n)\)
in \(H^3\). This follows from the derivatives of the cutoff and
phase and the \(H^4\) bound for \(f\). Their eigenfrequencies cancel
because \(\omega(D\theta)^2=1\). Thus in the ambient product \(H^1\)
space of the registered coordinates,

\[
 \|U_n^\pm\|_{H^1}=O(1),\qquad
 \|\mathcal G U_n^\pm\mp in^2 U_n^\pm\|_{H^1}=O(n).
\]

The first-order coupled rows acting on the fast packets are \(O(n)\)
in this norm, and the subtracted frequency times the ordinary
density input is also at most \(O(n)\). No pair or mean is deleted.
The low test \(G_0\) is fixed, smooth and compatible. Its
\(\mathcal G\) image is bounded in this norm.

## The force current gives a quadratically growing matrix element

In the original clock Euler row, along the compatible variation
\(U_n^+\), the term \(d D^2\zeta\) supplies the only order-\(n\)
contribution in \(L^2\) to \(\delta(\partial_t\Pi_\psi)\).
As in the
[compatible rate](RES001_RTAU_COMPATIBLE_MASS_RATE_V1_REPORT_2026-11-29.md),
all other force-current terms use bounded \(D\zeta\), first derivatives
of the canonical momenta, and the reconstructed geometry and shift
rates. The additional \(\xi\) packet does not change those orders.
For \(m=(\partial_{\Pi_\psi}a_\phi)/a_\phi\), the induced relative rate
is

\[
 \varphi_n=-n\,m d(D\theta)^2\beta e^{in\theta}+O_{L^2}(1),
 \qquad \|\varphi_n\|_{H^{-1}}=O(1).
\]

For the normalized momentum \(y=\sqrt{a_\phi}\,\xi\) use \(T=(I+B^*B)^{1/2}\)
from the fast graph energy. The spectrum of \(T\) is at least one.
The squared operator has principal coefficient
\(r^2 a_\phi (v\kappa)^2=\omega^2\) at derivative order four.
On \(y_n^-\) from \(U_n^-\) this gives
\(\|(T^2-n^4)y_n^-\|_2=O(n^2)\): the leading term cancels by the
phase equation, and the smooth projection corrections obey the same
bound. The spectral inequality
\(\|(T-n^2)y_n^-\|_2\le n^{-2}\|(T^2-n^4)y_n^-\|_2\)
gives an \(O(1)\) error on \(Ty_n^-\).

Take \(g_0\) to be the normalized clock momentum of \(G_0\).
In the complex bilinear extension of the real energy form, the
momentum rate contribution is
\(\langle Ty_n^-,\varphi_n g_0\rangle+
\langle y_n^-,\mathcal R(\varphi_n)g_0\rangle\), with no conjugation
in these brackets. The second term is bounded by the previous
\(H^{-1}\) integral bound. The leading waves of the first have
opposite spatial phases, so the result is \(n^2 c_0+O(n)\), with

\[
 c_0=i\left\langle
   \frac{\sqrt{a_\phi}\,\omega}{\kappa a_\phi}
   m d (D\theta)^2 \beta^2 g_0
 \right\rangle \ne 0 .
\]

The inequality follows from the strict sign enclosure for
\(a_\phi m d\) on cell 2, together with the nonzero cutoff and
the choice of \(g_0\) there. The auxiliary energy derivative has
zero matrix element with the fixed low test, whose auxiliary
slot vanishes. In the fixed registered coordinates the cross
correction acts into the ordinary part on these inputs, as in the
coupled coefficient-rate test. This is an estimate for the
specified coefficient-rate contribution. It does not identify
its sum with all rate terms of the evolving constraint chart.

## What the phase comparison excludes

Suppose a continuous real trilinear correction is bounded on the
ambient \(H^1\) norm, with complex multilinear extension
\(C(U;V,W)\). Use its frozen transport differential

\[
 C(\mathcal G U;V,W)+C(U;\mathcal G V,W)+C(U;V,\mathcal G W).
\]

On these three inputs the two \(in^2\) terms cancel exactly, so this
differential is \(O(n)\), by the generator error bounds and
boundedness of \(C\). Bounded lower-order changes to the frozen
generator on the tested packets do not alter the comparison.
Hence no correction in that class cancels the tested rate on its
own. A bound on the usual mixed \(L^2\)-ordinary and \(H^1\)-fast
product would in particular give the ambient \(H^1\) bound used here.

This argument still allows cancellation in a combined cubic source
from other full evolution or domain terms, a change of the principal
energy, or an independently propagated stronger domain. It neither
divides by a proposed discrete frequency gap nor assumes that
the approximate eigenvectors are global eigenmodes. It uses initial
linear compatibility of the inputs, with no assertion about a
nonlinear solution or the transport of that domain by \(\mathcal G\).
These wavenumbers test a Sobolev inequality. The calculation
does not supply an EFT frequency window.

The symbolic tests pass 9/9. The separate periodic tests pass 8/8
in audit V2. Audit V1 is preserved with its incorrect test-fixture
right inverse. The variable-coefficient numerical controls are
manufactured periodic cases. The actual prepared conclusion uses
the analytic bounds and the inherited physical coefficients above.
R-tau UNADOPTED. Review DEFERRED. physics_pass=false. gate_effect=NONE.

- [Calculation receipt](../../../Analysis/MasterTests/outputs/rtau_fast_cubic_correction_v1_20261129/receipt.json)
- [Separate audit receipt](../../../Analysis/MasterTests/outputs/rtau_fast_cubic_correction_audit_v2_20261129/receipt.json)
