# A09.2 exact clock mean reconstruction at fixed charge

1 December 2026. The original clock-charge equation solves explicitly
for the transported scalar clock mean. This gives an exact
parametrization by the remaining fields and three compatibility
equations. The full lapse, original charges and original gauge are
reconstructed from these coordinates. A useful validated time
interval still needs estimates on a wider or moving shape domain.

## Static constraint equations in the original gauge

In the [fixed adapted chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md)
write \(\psi=\psi_*+m+\chi_0\), where \(\chi_0\) has zero
inherited weighted mean. Denote the independent source variables
other than \(m\) by \(y\). For their projected reconstruction,
the following dependence is exact.

- The ordinary normalized canonical trace is \(v^{-1}(R-D\bar B)\)
  with the lapse canceled by the improvement. Its target uses
  \(D(\psi-\psi_*)\), the fixed clock-momentum compensation and the
  ordinary density input. Both sides are independent of \(m\).
- The momentum row depends on the clock through \(\pi_\psi D\psi\).
  Its projected solve retains the original defect profile and the
  weighted eliminated momentum means. These are independent of \(m\).
- The auxiliary divergence uses \(D\psi\), and the original
  phase charge uses the ordinary canonical scalar pair.
- The force Legendre equation \(vF_p=\pi_\psi\) uses \(h\), the
  frame, the proper normal rate \(p\), and \(D\psi\). Its root
  on the selected branch and the force energy \(E=pF_p-F\)
  are independent of \(m\) at fixed \(y\).

Thus the original auxiliary mean defect, longitudinal defect and phase
charge difference form a triple \(G(y)\). The projected trace and
auxiliary solutions are also independent of \(m\) after fixing the
weighted zero-mean convention for \(\chi_0\). This uses their
original inverses on the same local branch.

The original lapse is \(N=e^{-\beta m}\bar N(y)\),
\(\bar N=e^{-\beta(\psi_*+\chi_0)}\), with the same dust gauge
and \(\beta=2/5\). The full
[off-auxiliary charge formula](RES001_RTAU_FINITE_COMPATIBLE_RADIUS_V1_REPORT_2026-11-30.md)
then gives
\[
 I(y,m)=e^{-\beta m}\bar I(y),\qquad
 \bar I(y)=\left\langle\bar N\left[
 v(\Sigma_o-E-b Z^2/2)-b Z R_{\rm aux}\right]\right\rangle_x .
\]
In particular the term proportional to \(R_{\rm aux}\) receives the
same lapse factor. The positive prepared charge follows from
\(I_*=\langle Nv\rho\rangle_x\) on the exact auxiliary equation
and the verified positive dust density. On the positive branch
\(\bar I>0\), the original charge equation \(I=I_*\) has the
unique real solution
\[
 m(y)=\beta^{-1}\log(\bar I(y)/I_*).
\]
Hence the remaining solve is \(G(y)=0\) followed by this
explicit reconstruction. This result uses the spatial projected
solution. It supplies no relativistic time reparametrization or
change in the lapse law.

## Tangent reconstruction and moving mean

On the exact compatible image the original residual differential has
the block form
\[
 D\mathcal R=
 \begin{pmatrix}
 DG & 0\\
 e^{-\beta m}D\bar I & -\beta I_*
 \end{pmatrix}.
\]
Surjectivity of the original four rows is equivalent to surjectivity
of \(DG\). Every allowed \(\delta y\in\ker DG\) determines the
original tangent uniquely via
\[
 \delta m=\frac{D\bar I[\delta y]}{\beta\bar I},\qquad
 D^2m[u,w]=\frac1\beta\left(
 \frac{D^2\bar I[u,w]}{\bar I}-
 \frac{D\bar I[u]D\bar I[w]}{\bar I^2}\right).
\]
The first derivative is required in the reconstructed clock and
lapse tangents. The second derivative is required when transferring
their rates along the moving shape.

Along an exact autonomous compatible evolution, the rate of this
reconstructed mean agrees with the original scalar kinematic
equation by charge conservation:
\[
 \dot m=\frac{D\bar I[\dot y]}{\beta\bar I}
       =\langle\rho_J(Np+S^xD\psi)\rangle_x .
\]
In a shape-only rate equation the zero-mean clock component
therefore evolves by subtracting this weighted mean from the
original right-hand side. Recovering the physical clock adds
the same term back. For approximate projected rates the discrepancy
between the two expressions for \(\dot m\) is a consistency defect
to measure. At fixed \(y\) the charge fixes \(m\). Thus the
[fixed-chart exit result](RES001_RTAU_FIXED_BALL_CLOCK_EXIT_V1_REPORT_2026-12-01.md)
requires actual shape drift in \(\bar I\), even in the new coordinates.

The [rational and symbolic calculation](../../../Analysis/MasterTests/outputs/rtau_clock_mean_elimination_v1_20261201/receipt.json)
and [independent weighted control](../../../Analysis/MasterTests/outputs/rtau_clock_mean_elimination_audit_v1_20261201/receipt.json)
test the charge scaling, kernel, derivative and moving mean. The calculation
passed 5/5 and the audit passed 4/4. Both replayed byte for byte.
The next numerical calculation is to bound the remaining
three-row solve and normalized charge over a wider shape domain,
including the lapse rate and the tangent metric. Residence, the
dynamical coupling error and EFT admission remain open. R-tau
remains unadopted. Review deferred, physics_pass=false,
gate_effect=NONE.
