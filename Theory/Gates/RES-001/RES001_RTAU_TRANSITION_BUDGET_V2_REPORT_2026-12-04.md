# A09.2 coupled work and first chart transition budget

4 December 2026. The reassembled conditional energy inequality has relative
rate cap \(10^{18566}\) on the original smooth compatible domain. The
previous assembled cap was \(10^{19557}\). The change moves the largest
remaining source majorant to the ordinary Schur flux. Neither cap yields
useful control of the first predictor segment.

## Work in a common pairing

Let \(z=(o,X,\widehat Y,\mathfrak m_\delta)\), let \(Q\) act by the two
periodic changes on the field slots and the identity on the finite slots,
and let \(S\) represent the transformed energy as a quadratic form.
For a source \(R\), its work is
\[
  2\operatorname{Re}\langle SQz,QR\rangle
  =2\operatorname{Re}\langle Q^*SQz,R\rangle .
\]
This groups the ordinary and force sources before applying norm estimates.
At a fixed background the homogeneous source map \(L\) includes recovery
of the physical incoming tangent. If \(J\) is the compatible lift from
independent input slots to \(z\) and \(W=Q^*SQ\), it is the symmetric
form \(J^*(WL+L^*W)J\) that determines cancellation. In particular the
opposite cross blocks must cancel as adjoints in that form. The bare
reciprocal cancellation establishes no such identity for the reconstructed
ordinary and potential work. The separate finite control distinguishes the
two identities and retains finite inputs.

## Recomposition on the original domain

Use the [physical reconstruction and original currents](RES001_RTAU_PHYSICAL_TANGENT_RATE_LIFT_V1_REPORT_2026-12-01.md).
Let \(C=10^{300}\). The inherited static state gain is \(C^{20}\)
relative to the physical incoming norm \(d_\delta\). The momentum
tail comes from the weighted primitive of the momentum source and the
finite mean in the normalized reconstruction. With static inputs that
source is in \(L^2\), so the primitive yields \(H^1\). Its projection
and weight factors fit the inherited \(128C^4\) normalizer and
\(128C^3\) current factors. For the curvature tail, use the original
identity for \(D\delta g\): the density, first-jet local variation and
coefficient-gradient terms are all \(L^2\). Integrate with the original
mean, then apply the constant trace section and its curvature ratio.
The same \(128C^6\) factor allocated to this current bounds its static
assembly. With both tails and the unchanged clock and ordinary slots,
the spatial slot sum fits \(C^{30}d_\delta\). The time and combined
slot bound remains \(10^{13800} d_\delta\).

Use the [potential transfer](RES001_RTAU_WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_REPORT_2026-12-01.md)
with \(C_F=10^{3080}\) for the static source, fixed-slot coefficient
derivative and weak slot evaluation. In the
[material Green identity](RES001_RTAU_MATERIAL_GREEN_WORK_V1_REPORT_2026-12-01.md)
the full added force term splits into \(G(TF_*)\) and the geometric and
normalization work. The spatial potential costs at most
\(3\cdot2000 C_F C^{30} d_\delta\) in \(H^2\). For material
transport use \(\partial_t F_*\) in \(H^{-1}\) via the combined
slot bound and \(bDF_*\) in \(H^{-1}\) from the static \(L^2\)
source and dual product bound. Thus
\[
 \|G(TF_*)\|_{H^1}
 \le 3\cdot160\,C_F
   (10^{13800}+16\cdot10^{147} C^{30}) d_\delta .
\]
The factor three retains the inherited output normalization. The
weighted density projection remains inside \(G\). The geometry,
stiffness drift, source and output means and mass term remain in the
separately paired \(10^{1400}\mathcal E\) work budget. The material
estimate covers the complete differentiated input, including the
ordinary, finite, and reciprocal slots. The isolated reciprocal bounds
therefore are not added a second time.

Keep the published ordinary Schur, corrected-density, first-force
mean and shift, and local second-force row majorants. Use the
separate spatial \(H^2\) cap in the second-force reaction.
Their sum with the material potential source is below
\(10^{18003}d_\delta\), led by the ordinary Schur term
\(128 C^{14}10^{13800}d_\delta\). Apply both periodic changes,
the affine recovery \(10^{370}\), energy norm equivalence,
and add the geometric, principal, diagonal, and finite-partner work.
This gives the safe rounded cap
\(\dot{\mathcal E}\le 10^{18566}\mathcal E\).
The leading term is a majorant from the proof, not a measured large
flux or a lower bound on instability.

## Transition decision

The resulting cap times \(10^{-401}\) is \(10^{18165}\).
The old forward defect estimate remains below \(10^{-127}\) before
amplification. Neither number supplies a propagated trajectory error.
Less than twofold amplification in square-root energy over the first
segment would follow from a uniform rate at most \(10^{401}\).
Refining the geometric Green work or the already bounded reciprocal
terms alone leaves the ordinary Schur majorant above that sufficient
scale. A direct constrained Schur symmetric-form estimate requires
controlled full coefficients and source maps on the same moving
neighborhood. The fixed-domain owner does not supply that estimate.

The original chart radius is \(10^{-310}\). The first center
displacement is bounded by \(10^{-311}\) with an overlap radius
\(5\cdot10^{-311}\). It uses the same reconstruction
\(z(k_c+\zeta)\); the coordinate change is an identity differential on
the overlap. Another translation of that same graph cannot certify any
state outside it. A genuine transition still requires a common-domain
forced trajectory error and a renewed compatible reconstruction with
verified overlap, constraint preservation and strong recovery. This
checkpoint holds A09.2 chart continuation until one of those deciding
inputs advances. It supports proceeding with independent eligible work.

## Evidence

[Failed V1](../../../Analysis/MasterTests/outputs/rtau_transition_budget_v1_20261204/receipt.json)
used the combined slot cap for the spatial potential and underestimated
the resulting reaction contribution. [V2](../../../Analysis/MasterTests/outputs/rtau_transition_budget_v2_20261204/receipt.json)
and the [separate exact pairing control](../../../Analysis/MasterTests/outputs/rtau_transition_budget_audit_v2_20261204/receipt.json)
each passed 5/5 and replayed byte for byte.
Review DEFERRED, physics_pass=false, gate_effect=NONE.
