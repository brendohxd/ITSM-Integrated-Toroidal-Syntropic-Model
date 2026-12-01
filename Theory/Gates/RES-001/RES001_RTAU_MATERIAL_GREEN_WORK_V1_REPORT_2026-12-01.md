# A09.2 material Green commutator in the second-force energy

1 December 2026. Commuting the physical transport through the
weighted Green equation isolates the geometric and normalization
work in the second force row. This part now has a relative energy
bound \(10^{1400}\) on the original certified domain.
The transported source rate remains in the equations and still
needs an estimate in the coupled pairing.

## Transport the density equation

Let \(D=\partial_x\), \(b=S^x+e\), \(T=\partial_t-bD\) on
scalars, and \(T_d=\partial_t-D(b\,\cdot)\) on densities.
Use the original auxiliary Green equation
\[
 P\Phi=B_v f,\qquad P=-D(VD),\qquad B_v f=v(f-M_vf),
 \qquad f=F_* .
\]
The output has the fixed inherited weighted normalization
\(\ell(\Phi)=0\). The two means \(M_v\) and \(\ell\) serve
different roles.

The identity \(T_dD=DT\) gives
\[
 T_d(P\Phi)=P(T\Phi)-D(WD\Phi),\qquad W=TV+VDb .
\]
Write \(\nu=Tv-vDb\) and \(m=M_v f\). Integrating the
transported density on the periodic circle gives
\[
 \dot m=M_v(Tf)+\frac{\langle\nu(f-m)\rangle}{\langle v\rangle},
 \qquad
 T_d(B_v f)=B_v(Tf)+B_{\nu|v}f,
\]
where \(B_{\nu|v}f=\nu(f-m)-v\langle\nu(f-m)\rangle/\langle v\rangle\).
In particular its ordinary integral is zero. The last source
can be evaluated without independently bounding \(f-m\), since
\[
 B_{\nu|v}f=\left(1-\frac{v}{\langle v\rangle}\langle\cdot\rangle\right)
                 \frac{\nu}{v}P\Phi .
\]
This is a bounded density operation from a potential in \(H^1\),
including the normalized rank-one term.

Let \(P^{-1}_\ell\) denote inversion on ordinary-mean-zero
densities with output condition \(\ell=0\). Then the term
in the normalized second row is exactly
\[
 (T-\eta)\Phi
  =G(Tf)
   + P^{-1}_\ell[ B_{\nu|v}f+D(WD\Phi)]
   -\ell(bD\Phi)-\eta\Phi .
\]
The constant follows from the differentiated output convention.
A zero source mean alone does not imply this constant vanishes.
The expression retains the original mass
\(\eta=T\log a+Db\). It leaves the first-force weighted
source-mean term in its original row.

## Bound the geometric work

Use the [weighted Green owner](RES001_RTAU_PROJECTED_GREEN_ON_ACTUAL_BALL_V1_REPORT_2026-12-01.md)
for the density inverse cap four and the [weighted potential rate owner](RES001_RTAU_WEIGHTED_POTENTIAL_RATE_TRANSFER_V1_REPORT_2026-12-01.md)
for the additional factor three for the inherited output mean.
The [full mixed estimate](RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md)
supplies the shift/advection cap \(\|b\|_{H^2}<10^{147}\).
Use the loose geometry and time caps \(10^4,10^8\) for
\(v,v^{-1},V\) and their needed time rates, respectively,
from the actual metric and fast-rate bounds. These imply sufficient
\(H^1\) bounds \(10^{160}\) for \(\nu/v\) and \(W\).
The weighted potential coefficient cap \(10^{280}\) on
\(a,a^{-1},a_t\) in their indicated norms gives
\(\|\eta\|_{H^1}<10^{712}\). The [term-wise potential bound](RES001_RTAU_AFFINE_FORCING_NORM_V3_REPORT_2026-12-01.md)
and the homogeneous multiplier give \(\|\Phi\|_{H^1}
<10^{126}d_\delta\), where \(d_\delta\) is the physical incoming norm.

Using the periodic algebra, dual multiplier and mean bounds on the
displayed identity, the last three pieces together have \(H^1\)
norm below \(10^{841}d_\delta\).
Apply the two periodic changes to the source in the second slot.
Use the mixed squared-norm bounds \(10^{-8},10^8\) and the
incoming recovery cap \(10^{370}\). In the actual energy
pairing the absolute contribution of these pieces is bounded by
\(10^{1400}\mathcal E\), including the finite-state norm in the
recovery. These caps use \(H^1\) of \(\Phi\). No independent
\(H^2\) bound for \(\Phi\) enters this part.

The term \(G(TF_*)\) survives. Its action on moving perturbation
slots, and its possible cancellation with the other force and
ordinary rows, must be evaluated before replacing the full rate
cap. The next calculation is to group the material derivative of
the original subtracted flux with the actual reciprocal generator.
The present result alone supplies no updated trajectory error
or residence interval.

[Calculation](../../../Analysis/MasterTests/outputs/rtau_material_green_work_v1_20261201/receipt.json)
passed 5/5. The [independent periodic control](../../../Analysis/MasterTests/outputs/rtau_material_green_work_audit_v1_20261201/receipt.json)
passed 4/4, including a nonzero output mean correction and the
sign of the stiffness term. Both replayed byte for byte.
Review DEFERRED, physics_pass=false, gate_effect=NONE.
