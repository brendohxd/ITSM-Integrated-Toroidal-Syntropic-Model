# A09.2 · Original longitudinal reconstruction and prepared first jet

27 November 2026. The original longitudinal momentum row and its
normalization now have a common differentiated expression for the
four named tests. The background-coefficient part is bounded for
both configuration tests, and exact as an amplitude functional for
both momentum partners. The solved trace rate and the complete
moving lift remain OPEN.

## Original longitudinal row and its mean

Use \(D=\partial_z\) and the normalized original-coordinate mean.
Let \(P_0=p_{hxx}+p_{hyy}\) be the background transverse trace
momentum, \(P=\delta p_{hxx}+\delta p_{hyy}\) its free variation,
\(f\) the transverse trace configuration, \(d=D\chi\) and
\(\xi=\delta\pi_\psi\). On the registered conformal slice and in
these free slots the original momentum equation can be written
\[
 \begin{aligned}
 \delta p_{hzz}&=P_0 f/2+W/a,\\
 DW&=j_L=R f+k d+j\,\xi+a_z P,\\
 R&=\tfrac12(a_zP_0-aDP_0),\qquad
 k=\pi_\psi/(2a),\qquad j=\psi_z/(2a).
 \end{aligned}
\]
This follows by direct variation and collecting terms in the
unprojected original longitudinal row. The exact condition for
periodic inversion is \(\ell=\langle j_L\rangle=0\). In a projected
diagnostic \(W\) may be constructed from the mean-free source, with
\(\ell\) retained as the original compatibility defect.

Let \({\cal P}=D^{-1}(I-\langle\cdot\rangle)\) be the fixed-coordinate
periodic primitive, \(u_a=1/a\), and \(\eta\) the designated
original mean of \(\delta p_{hzz}\). A normalized reconstruction is
\[
 W={\cal P}j_L+c,\qquad
 c=\frac{\eta-\langle P_0 f/2+u_a{\cal P}j_L\rangle}{\langle u_a\rangle}.
\]
Differentiating gives
\[
 \dot c=
 \frac{\dot\eta-
 \langle (\dot P_0 f+P_0\dot f)/2+
   \dot u_a({\cal P}j_L+c)+u_a{\cal P}\dot j_L\rangle}{\langle u_a\rangle}.
\]
In particular the rate of the weight multiplies the retained
primitive and its additive constant. The code checks the exact
normalizer identity and an omission control with changing mean data.
The dot denotes the original fixed-coordinate time derivative on the
actual conformal first jet. A chart change has its own chain rule.

## First-jet contributions on the four prepared tests

At the registered event, \(a_t=a\Lambda\) with
\(\Lambda=H+\cos(2z)/31000\). Separate the coefficient contribution
to \(\dot j_L\):
\[
 \dot j_{L,\mathrm{coeff}}=
  \dot R f+\frac{\pi_{\psi,t}-\Lambda\pi_\psi}{2a}d+
  \frac{D\psi_t-\Lambda D\psi}{2a}\xi+D(a\Lambda)P .
\]
The remaining reconstruction terms are
\(R\dot f+k\dot d+j\dot\xi+a_z\dot P\) in this chart.
The coefficient formula uses the registered conformal metric
first jet and the named test subspace. It assumes no future
conformality, and other free directions require their own terms.

The \(\pi_{\psi,t}\) term was evaluated from the full canonical
Euler expression \(\mathscr L_\psi-D\mathscr L_{D\psi}\)
on all sixteen inherited cells with the prepared root and spatial
jet uncertainties. The verified
[trace momentum drift](RES001_RTAU_TRACE_MOMENTUM_DRIFT_V2_REPORT_2026-11-09.md)
supplies \(\|\dot R\|_\infty<0.019589\). The whole-cell upper bound
for \(|\dot k|\) is \(0.304702941\). Removing a common constant
only in the global mean gives \(\|\dot k-\mathrm{const}\|_\infty
\le 0.0047055766\), since \(\langle d\rangle=0\).
No constant is removed from the pointwise flux or primitive.

| Configuration test | Upper bound on \(\|\dot j_{L,\mathrm{coeff}}\|_{L^2}\) | Upper bound on \(|\langle\dot j_{L,\mathrm{coeff}}\rangle|\) |
|---|---:|---:|
| Ordinary \(A\) | 0.002306389 | 0.002297150 |
| Raw quartic \(F\) | 0.421055611 | 0.121058246 |

Adding the previously verified
[fixed-trace clock term](RES001_RTAU_AUXILIARY_LIFT_DRIFT_V1_REPORT_2026-11-27.md)
to the ordinary test gives upper bound \(0.002297151\) on that
partial mean. These are outward upper bounds in the stated
normalization. They do not resolve the sign of either full mean
rate or imply an interval of continued admissibility.

The [ordinary momentum partner](RES001_RTAU_DENSITY_SYMPLECTIC_PAIR_V2_REPORT_2026-11-27.md)
has \(P=w_*/a\), \(w_*=\sum_{n=3,4}c_n\sin(nz)\) at the event.
The [quartic momentum partner](RES001_RTAU_CONSTRAINED_FAST_TEST_LIFT_V2_REPORT_2026-11-27.md)
has \(\xi=a\chi\), \(\chi=\sum_{n=3,4}d_n\sin(nz)/n\).
Hold these original canonical free inputs fixed for the coefficient
test. Both original initial residuals vanish, while their
coefficient-only first derivatives are exactly
\[
 \dot\ell_B|_{\rm coeff}=-c_3/1612000000,\qquad
 \dot\ell_G|_{\rm coeff}=-5393953d_3/1014072000000+d_4/15376000000 .
\]
The common squared amplitude normalization is 2. The absolute
functionals are bounded by \(10^{-9}\) and \(7.53\times10^{-6}\),
respectively. The exact expressions can vanish on particular
amplitude choices. If instead these inputs are rescaled with
\(a(t)\), the extra free-slot rate changes the decomposition.
It gives zero for the displayed \(B\) component and
\(-d_3/188000\) for \(G\), with \(w_*,\chi\) frozen. Any such
change belongs in the comparison as a documented moving input map.

The longitudinal correction uses the already certified odd density
pivot after the complete \(\dot\ell\) is assembled. The present
bounds alone cannot check its smallness. The derivative of the
symplectic complement and the remaining original constraints are
separate from this longitudinal component.

## Verification and next calculation

- [Frozen specification](RES001_RTAU_LONGITUDINAL_LIFT_DRIFT_V1_SPEC_2026-11-27.md).
- [Executable](../../../Analysis/MasterTests/rtau_longitudinal_lift_drift_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_longitudinal_lift_drift_v1_20261127/receipt.json).
  13/13 checks, 607 pins, byte-identical replay.
- [Separate Fourier and normalization audit](../../../Analysis/MasterTests/audit_rtau_longitudinal_lift_drift_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/rtau_longitudinal_lift_drift_audit_v1_20261127/receipt.json).
  9/9 checks, 609 pins, byte-identical replay.

Next differentiate the actual compensated trace/current equation and
solve its projected first-jet correction in the same chart. Include
the weighted primitive, full free-slot sources and the corrected
clock feedback. This will supply the missing field-rate terms before
the full two-by-two comparison. R-tau UNADOPTED. Review DEFERRED.
physics_pass=false. gate_effect=NONE. MAT-001 remains BLOCKED.
