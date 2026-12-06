# A09.2 prepared local Euler gains after canonical elimination

Use the original prepared mixed action Hessian in its native periodic coordinate. This calculation measures local coefficient gains in part of the ordinary Schur work estimate. The original lapse and its spatial derivative have already been substituted in that Hessian. The shift and its gradient enter as independent coefficient inputs to this local step and must be taken from their original weighted reconstruction before computing compatible work. `physics_pass=false`, `gate_effect=NONE`. Rule-9 review is deferred.

Let \(v\) be the thirteen nonauxiliary velocities, including the scalar clock velocity. Let \(a\) collect the configuration, first spatial derivative, shift and shift-gradient slots. Canonical elimination at fixed reconstructed inputs is
\[
 \delta v=K^{-1}(\delta\pi-H_{va}\delta a),\qquad
 \delta L_b=H_{bv}K^{-1}\delta\pi+(H_{ba}-H_{bv}K^{-1}H_{va})\delta a,
 \quad K=H_{vv},
\]
where \(b=q_o\) or \(Dq_o\) is one of the two twelve-row ordinary Euler outputs. Use the exported interval values and first spatial derivatives of the actual Hessian, including zeros implied by the sparse export. Differentiate the inverse by \(D(K^{-1})=-K^{-1}(DK)K^{-1}\) and the rest by the product rule. This retains the clock slot and all shift columns. It applies at the exact prepared anchor for the registered root uncertainty, without specializing a new matrix.

The receipt gives outward integer caps for the value and spatial derivative of each coefficient block in the Euclidean operator norm. The row/column sum bound \(\|C\|_2\le\sqrt{\|C\|_1\|C\|_\infty}\) is used on interval absolutes. The \(L^2\)-to-\(L^2\) multiplier gain is the value cap. For an input in \(H^1\), the gain into \(H^1\) is at most the sum of value and derivative caps, by the product rule and the triangle inequality on the two Sobolev slots. In particular, the latter yields a bound on the spatial divergence of a flux contribution from a reconstructed \(H^1\) tail. The ordinary Euler row is the local output minus that divergence. It would be inappropriate to spend an \(H^1\) norm on unseparated principal slots that are only controlled in \(L^2\).

The bounds use raw coordinate and canonical slot conventions. The actual adapted-coordinate transform, finite momentum and curvature primitive maps, coordinate basis rates, and energy pairing still need composition. The result replaces the generic local coefficient envelope for these displayed maps at the anchor. It does not replace the full Schur work rate or certify a chart transition.
