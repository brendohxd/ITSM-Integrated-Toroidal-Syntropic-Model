# A09.2 simultaneous trace and shape constraint radius

1 December 2026. The original scalar trace and three finite shape equations
can be solved together on a static joint tangent ball of radius
\(10^{-310}\). This bound uses the combined strong trace and source norm.
The old \(10^{-441}\) bound used source-only coordinates, so the two
radii do not certify a corresponding ratio in physical extent or time.
Fixed charge and the original lapse are restored by the exact clock formula
on the positive normalized charge branch.

## Why the simultaneous solve helps

Write \(F(f,y)=(S(f,y),G(f,y))\), where \(f\) is the strong trace
unknown and \(y\) is the remaining zero-clock-mean source. All quantities
are deviations from the prepared root. The three rows include the original
auxiliary defect, longitudinal defect and phase charge. The fourth charge
is solved after the shape, with its off-auxiliary term retained.
Use the original componentwise norms with the strong trace norm added
to the source norm. The trace output norm is its original \(H^1\) norm.

Let \(A=S_f\), \(B=S_y\), \(C=G_f\), \(E=G_y\) at the root.
First form the three columns \(D\) by applying the old right inverse
to residuals \((g,0)\), then removing their free scalar mean. Dropping
that component changes neither the trace nor any of the three rows.
Hence \((E-CA^{-1}B)D=\mathbf{1}_3\), with
\(\|D\|\le 2\cdot10^5\cdot450000\). Here the factor two allows for
the mean projection. For residuals \((r,g)\), the correction in the
trace space and the span of these columns is
\[
 y=D(g-CA^{-1}r),\qquad f=A^{-1}(r-By).
\]
This inverts the full derivative on that complement. Freezing the
trace generally leaves the residual \(By\).

The scalar trace majorant is already valid on its larger complex disk.
On the \(10^{-57}\) combined disk, the supplied-trace reconstruction
and momentum bounds put the clock Legendre inputs inside their inherited
\(10^{-48}\) disk. The unreduced finite rows and normalized charge
therefore have the inherited algebraic envelope \(10^4\) without
differentiating a nonlinear trace solution. The Cauchy bounds and the
inverse formula give \(\|L^{-1}\|<10^{170}\) on the fixed complement,
where \(L=DF(0)\) restricted to that complement. The combined second
derivative bound is \(10^{121}\) on the half disk. The calculation
uses the inherited source and trace normalization throughout.

## Graph and normalized charge

For \(k\in\ker DF(0)\) and \(\|k\|\le r=10^{-310}\), solve for the
complement correction \(w\) by iterating
\(w-L^{-1}F(k+w)\). The step at \(w=0\) has norm at most
\(\|L^{-1}\|\sup\|D^2F\|r^2/2\), since the linear residual vanishes.
On \(\|w\|\le r\) the contraction rate is at most
\(2\cdot10^{170}\cdot10^{121}r=2\cdot10^{-19}\).
This yields a unique local correction on the registered complement.

The off-auxiliary normalized charge varies by less than \(10^{-248}\)
on this graph. If \(I_* > 2\cdot10^{-248}\), its value exceeds half the
anchor value throughout. More generally the known positive anchor gives
the same relative margin by taking
\(r < I_*/(4\cdot2\cdot10^{61})\) as well. On that branch the exact
clock and lapse formulas apply and \(\|Dm\|\le
2(2\cdot10^{61})/(\beta I_*)\) in the ambient combined norm. The result
records the positivity threshold without assigning a new numerical value
to the anchor charge.

[Main receipt](../../../Analysis/MasterTests/outputs/rtau_joint_shape_radius_v1_20261201/receipt.json)
passed 6/6. [Separate block and contraction control](../../../Analysis/MasterTests/outputs/rtau_joint_shape_radius_audit_v1_20261201/receipt.json)
passed 5/5. Both replayed byte for byte. Next test the actual coupled rate
in these coordinates and transfer the energy and charge-drift estimates
to the joint graph. Useful residence, dynamical coupling error and
physical admission remain open. Review deferred, physics_pass=false,
gate_effect=NONE.
