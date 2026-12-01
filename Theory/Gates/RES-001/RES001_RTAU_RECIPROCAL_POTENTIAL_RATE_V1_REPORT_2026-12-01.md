# A09.2 reciprocal generator in the differentiated potential

1 December 2026. Substituting the actual reciprocal rows into the
rate of the weighted potential removes an apparent implicit rate
solve. The surviving reciprocal momentum column has a relative
energy work cap \(10^{880}\) on the original certified domain.
The other reciprocal column and full source work remain open.

## Substitute before estimating

Use the [original mixed rows](RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md),
\(T=\partial_t-bD\), \(P=-D(VD)\), \(A=jv^{-1}P\),
\(B=aP\), \(X=j\zeta\), and \(\widehat Y=Y+\Phi\).
With \(R_X,R_Y\) denoting the other original rows,
\[
 TX=A\widehat Y+R_X,\qquad
 T\widehat Y=-BX+R_Y+T\Phi-\eta\Phi .
\]
Here the non-reciprocal ordinary couplings are retained in the
remainders, and \(R_Y\) includes the term \(\eta\widehat Y\)
of its existing definition. At fixed background the full
potential has the linear decomposition
\[
 \Phi=K_X X+\mathcal C Y+K_h h ,
\]
where \(h\) consists of the ordinary and finite input partners,
and \(\mathcal C\) is the original projected momentum-to-potential
correction. For the vector of input rates \(T\) acts with the
same material derivative on spatial entries and with its ordinary
time derivative on finite entries. The commutator
\(H=[T,K](X,Y,h)+K_h Th\) includes the differentiation of the
reconstructed maps, the material commutators and the finite
partners. In particular its definition preserves the Green
mean terms derived in the
[material Green owner](RES001_RTAU_MATERIAL_GREEN_WORK_V1_REPORT_2026-12-01.md).

Naively replacing \(TY\) by \(T\widehat Y-T\Phi\) produces
\((I+\mathcal C)T\Phi=K_X TX+\mathcal C T\widehat Y+H\).
After the actual equation for \(T\widehat Y\) is inserted,
the \(\mathcal C T\Phi\) terms are equal. Thus
\[
 T\Phi=K_X A\widehat Y-\mathcal C BX
      +K_XR_X+\mathcal C(R_Y-\eta\Phi)+H .
\]
No new resolvent is needed for this derivative substitution.
In the untransformed reciprocal graph pairing the second term
pairs \(X\) with \(\widehat Y\). It is off-diagonal work.
The usual skew cancellation of the original pair \((A,-B)\)
does not by itself address this extra coefficient. The finite
control establishes this algebraic distinction. It does not
assert nonzero net work for the actual constrained pair.

## Weak bound for the actual momentum leg

The original \(Y\) leg holds \(X,h\) fixed and injects
\(\xi=Y/a\). For \(Y\in H^{-1}\), multiplication by
\(a^{-1}\) is bounded by duality using the \(H^1\) multiplier
bound \(10^{60}\). The raw longitudinal source with
\(\xi D\psi\) uses the original periodic primitive, which
maps \(H^{-1}\) to \(L^2\), followed by the fixed normalized
momentum reconstruction. Its projector estimate is 111.
The old mean and transported defect projection remain prescribed.
The direct \(\xi\) column in the normalized trace input is
the compensated primitive \(T_\xi\xi\) and the eliminated
momentum injection already described in the
[original momentum-potential owner](RES001_RTAU_COMBINED_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md).
There is no direct \(\xi\) in the auxiliary density target.
The projected block therefore retains its \(H^{-1}\times L^2_0\)
target and inverse 51. This is an operator extension with
the background fixed. Its use on physical inputs retains
their original homogeneous means and charges.

In unit \(\xi\) norm the direct momentum gain fits
\(111\cdot2\cdot32\cdot10^4\); the source bound is
\(10^4(10^{18}\text{ momentum gain}+10^{31}+10^{16})\).
The original trace/clock reconstruction, material gains,
full weak flux and normalized Green map fit the constituent
bounds of the [affine forcing owner](RES001_RTAU_AFFINE_FORCING_NORM_V3_REPORT_2026-12-01.md).
The resulting weak operator has
\(\|\mathcal C\|_{H^{-1}\to H^1}<10^{190}\), with both
raw/adapted factors retained. Because \(P:H^1\to H^{-1}\)
and \(X=j\zeta\), the term \(-\mathcal C BX\) has
a source cap \(10^{320}d_\delta\) in \(H^1\).
Both periodic changes, the actual graph energy equivalence
and the incoming recovery give the tighter isolated work cap
\(10^{880}\mathcal E\) from the same unrounded product.

The remaining term \(K_X A\widehat Y\) puts a weak auxiliary
input into the projected block. The momentum primitive argument
does not apply to that density input. Evaluate its lower-order
projected inverse and its work, together with the remaining
ordinary and finite material derivatives, before revising the
whole rate. No useful residence or physical coupling error
has been certified here.

[Calculation](../../../Analysis/MasterTests/outputs/rtau_reciprocal_potential_rate_v1_20261201/receipt.json)
passed 5/5. The [separate noncommuting-block control](../../../Analysis/MasterTests/outputs/rtau_reciprocal_potential_rate_audit_v1_20261201/receipt.json)
passed 4/4. Both replayed byte for byte.
Review DEFERRED, physics_pass=false, gate_effect=NONE.
