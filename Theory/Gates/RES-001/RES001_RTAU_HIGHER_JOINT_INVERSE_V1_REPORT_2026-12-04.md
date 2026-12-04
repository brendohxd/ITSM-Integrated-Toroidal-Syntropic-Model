# A09.2 extra-order inverse of the prepared trace and shape rows

The prepared joint constraint inverse lifts by one spatial order on its
original fixed complement. This is a spatial regularity result at the
prepared root. It does not supply an evaluated inverse norm or strong
radius at the first displaced center.

## Raise the scalar trace and auxiliary solve together

Use the original mean-free auxiliary target and normalized output,
and solve first with the [existing strong inverse](RES001_RTAU_STRONG_PROJECTED_INVERSE_V1_REPORT_2026-11-30.md).
For new data \((r,g)\in H^2\times H^3_0\) the existing solution has
\(f\in H^3,\chi\in H^4\). In the trace equation, isolate its exact
second-derivative coefficient:
\[
 a_2D^2 f=r-a_1Df-a_0 f+b_m P_A\mathcal M(f,\chi)+\alpha D\chi .
\]
Here \(\mathcal M\) is the sign convention in which the eliminated
momentum variation is \(P_A\mathcal M\) and its contribution has
coefficient \(-b_m\) on the left. The derivative compensation is
subtracted on the left. The regularity estimate uses absolute bounds.
At the prepared root \(a_2=-1/\bar a^2\). The remaining prepared
multipliers are smooth. In particular the shift is the already
prepared periodic solution of the regular momentum ODE, with invertible
highest derivative block on the measured branch. Its smoothness follows
locally by bootstrapping that ODE. No high-order numerical cap follows
from that observation alone.

The original momentum expression is a local metric product plus a
normalized periodic primitive acting on \(s_0 f+s_1Df+\pi_\psi D\chi\).
Those inputs are \(H^2\) at the old solution order. The normalized
projector \(P_A\) acts by multiplication and a finite weighted mean,
so the whole momentum term is \(H^2\) and keeps its original mean.
Define \(C_2\) as the norm of the four lower trace terms into \(H^2\)
from the inherited \(H^3\times H^4\) solution norm. Let \(U_2\) be
the \(H^2\) multiplier norm of \(a_2^{-1}\) and \(K_3\) the old
strong sum-norm inverse bound. The periodic Fourier norm gives
\(\|f\|_{H^4}\le 2(\|f\|_{H^3}+\|D^2f\|_{H^2})\). Thus
\[
 \|f\|_{H^4}\le
 2[K_3+U_2(1+C_2 K_3)] (\|r\|_{H^2}+\|g\|_{H^3}).
\]
All coefficient and projection norms are in the same adapted coordinate.

Now use the exact auxiliary flux from the existing inverse:
\[
 B=-P(g+Q_0(H_af))-Q_0(G_af),\quad
 c=-\frac{\langle V^{-1}B\rangle}{\langle V^{-1}\rangle},
 \qquad D\chi=V^{-1}(B+c).
\]
The first product needs \(H_a\in H^3\), while the flux product
needs \(G_a\in H^4\). The normalized weighted constant must be
retained. At the prepared root, smoothness, positive stiffness and the
periodic primitive give \(B,D\chi\in H^4\) and \(\chi\in H^5\)
with the original output normalization. In particular only after
lifting \(f\) does the last product give this gain.

## Keep the same finite complement

Write the derivative blocks \(A,B_s,C,E\) of the
[joint trace and shape solve](RES001_RTAU_JOINT_SHAPE_RADIUS_V1_REPORT_2026-12-01.md).
The original finite shape columns are built from smooth prepared
profiles and the normalized primitives. Applying the old projected
reconstruction to those columns lifts by the argument above. With the
same three-column map \(D_s\), the exact complement solve remains
\[
 y=D_s(g_s-CA^{-1}r),\qquad f=A^{-1}(r-B_s y).
\]
Its finite residual matrix is unchanged. Only the norms of the two
uses of the projected trace inverse and of the original columns
need changing. The original \(I\) charge and its lapse are restored
after solving the three shape rows, with the off-auxiliary term
included. This lifts the prepared joint derivative to
\(H^2\) trace target and the same finite residual space, without
selecting a new complement or changing any of the original charges.

The next quantitative step is to enclose \(C_2\), the higher auxiliary
multipliers and the three fixed columns on the required predictor
neighborhood. The prepared ordinary high-order rates are already
enclosed, but the higher-order clock, regulator and density tangent
must also be controlled to certify that the whole predictor input
fits the lifted domain. A prepared inverse alone does not establish
strong defect, chart renewal, or the \(t=0.05\) benchmark.

Review DEFERRED, physics_pass=false, gate_effect=NONE.
