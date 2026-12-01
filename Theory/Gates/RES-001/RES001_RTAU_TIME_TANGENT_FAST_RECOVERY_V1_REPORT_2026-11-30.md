# A09.2 actual time tangent and balanced fast recovery

30 November 2026. The two original fast equations recover balanced
\(H^3\) fast state bounds from \(H^1\) time rates at the lower spatial
baseline. This gives a conditional a priori route through the same-action
time tangent in the original periodic coordinate. It keeps the actual
clock and metric terms without treating the flattened coordinate's
advection and clock-mass rates as independent \(H^3\) forcing.

## Lower spatial baseline

Let \(q\) denote the ordinary fields and physical clock \(\psi\),
with the auxiliary \(Z\) tracked separately. On a smooth compatible
background take \(q\in H^3\), canonical momenta in \(H^2\),
\(Z\in H^2\), and the reconstructed shift in \(H^3\) with its
harmonic data. Maintain the positive metric and force Legendre
branch and bounded inverse constants. The original mean, charge
and compatibility conditions are part of the state.

Put \(v=\sqrt{\det h}\), \(V=vh^{zz}\), \(M=Nv\),
\(u=Np\) with \(p\) the proper clock velocity, \(s=D\psi\),
and \(d=b_{\rm reg}NV\). The original relation
\(D(Vs)=-vZ\) improves the slope to \(s\in H^3\) on this
baseline. The normalized flux primitive has one derivative
of gain and its integration constant is fixed by the original
periodic condition \(\langle s\rangle=0\). The clock mean
remains independent. The force Legendre inverse gives
\(p,u\in H^2\) from \(\pi_\psi\in H^2\). Ordinary material
rates are \(H^2\). At these lower orders the compensated
other-action \(\Sigma\) is at least \(H^1\), including its
curvature and canonical lapse improvement.

## Two original elliptic recoveries

Write \(L=-v^{-1}D(VD)\), \(\mathfrak M=\partial_t-S^zD\)
on scalar fields, and \(\mathfrak M_w=\mathfrak M-w DS^z\)
on a planar density of weight \(w\). The original auxiliary
equation gives
\[
 Lu=Z_t-S^z DZ-L_1\psi,\qquad
 L_1\psi=-\theta Z-v^{-1}D(\dot V_m D\psi),\qquad
 \theta=\mathfrak M_1 v/v,\quad \dot V_m=\mathfrak M_{-1}V .
\]
Both \(\theta\) and \(\dot V_m\) are \(H^2\) from the actual
material metric rate. Thus \(S^z DZ,L_1\psi\in H^1\) using
only the lower spatial baseline above. If \(Z_t\in H^1\),
the periodic equation determines the derivative of \(u\)
in \(H^2\):
\[
 V D u=P[-v(Z_t-S^z DZ-L_1\psi)]+c_u .
\]
Here \(P\) is the original zero-mean primitive, the source
has zero original mean by the differentiated auxiliary identity,
and \(c_u\) fixes \(\langle Du\rangle=0\) using \(V^{-1}\).
The ordinary \(u\) mean, bounded from the lower Legendre
state, completes the \(H^3\) estimate. Smooth Legendre
composition then gives \(\pi_\psi=vF_p(p,s,q)\in H^3\).
In estimating the third derivative the term linear in
\(D^3p\) has bounded coefficients, and the remaining products
use the \(H^2\) bounds on \(p\) and the \(H^3\) geometry and
slope.

Independently, the full canonical current gives
\[
 \begin{aligned}
 D(d DZ)={}&\pi_{\psi,t}
  -D(S^z\pi_\psi-MF_s-2\beta dZs)\\
  &-\beta M(E-\Sigma)+\beta L_{\rm reg},
 \qquad E=pF_p-F .
 \end{aligned}
\]
The other flux uses \(H^2\) factors and the local regulator
and density terms are \(H^1\) on the lower baseline. Thus
\(\pi_{\psi,t}\in H^1\) makes the whole right side \(H^1\).
This estimate does not need the improved \(H^3\) clock
momentum from the first recovery. The original canonical
equation supplies the zero mean of the full right side.
Normalize the flux constant using \(\langle DZ\rangle=0\)
and the positive \(d^{-1}\). The physical auxiliary mean
\(\langle vZ\rangle=0\), or equivalently its known lower
norm, controls the last constant of integration. This gives
\(Z\in H^3\).

In particular, with constants depending on a bounded lower
baseline, positive branches and the normalized inverses,
\[
 \|Z\|_{H^3}+\|\pi_\psi\|_{H^3}
 \le C_{\rm lo}\bigl(1+\|Z_t\|_{H^1}+\|\pi_{\psi,t}\|_{H^1}\bigr).
\]
The converse rate bound follows directly from the same rows:
\(Lu\in H^1\) and \(D(d DZ)\in H^1\) on the balanced higher
spatial state. The means embedded in these two inequalities
are the original ones, rather than extra assumptions of
zero unweighted \(u,Z\) mean.

## Actual same-action time tangent

In the original clock coordinate the action and its constraints
are autonomous on the fixed clock-shift branch, with no explicit
time in the couplings. The constant internal shift of the
clock compensates a time translation of the gauge `tau=t`.
On a smooth exact solution the time
translation derivative is therefore the differential of the
same equations. In its physical tangent use
\(\chi=\psi_t,\ \zeta=Z_t,\ \xi=\pi_{\psi,t}\), with the
actual ordinary rates and reconstructed \(\delta S^z=S^z_t\).
In particular the corrected density coordinate of this tangent is
\[
 w^{[t]}=\Sigma_t-T_\xi\pi_{\psi,t}-\alpha D\psi_t .
\]
It is the tangent map at the actual state, with its moving
coefficients, rather than an assumed derivative of an unspecified
nonlinear \(w\). The original auxiliary relation differentiates
with its measure, and exact momentum and fixed-\(I,Q\) conditions
differentiate to their zero residuals and zero charge tangents.
Eliminated means use their actual Euler rates. If a spatial
gauge or harmonic datum is supplied as an explicit function
of time, its derivative is a known gauge partner or an explicit
source after fixing the gauge representation. It is not set
to zero by time translation.

This gives a possible nonlinear a priori fast estimate once
the full mixed tangent energy is established on the compatible
branch. Applying that energy to the actual time tangent controls
both \(H^1\) time rates through the combined inverse. The
elliptic recovery then bounds the higher spatial fast norm
by the resulting energy and the lower baseline, without an
independent \(H^3\) source estimate for the flattened clock
coefficients. On a maintained inverse neighborhood, any
coefficient bound that depends on the higher fast norm can
be estimated in terms of the time-tangent energy by this
recovery. These are conditional a priori implications for
smooth compatible solutions. The ordinary higher energy,
full nonlinear mixed composition and the existence of a
solution that stays in the neighborhood still require proof.

## Verification and remaining coupled calculation

The [symbolic original-row calculation](../../../Analysis/MasterTests/outputs/rtau_time_tangent_fast_recovery_v1_20261130/receipt.json)
and [independent periodic flux audit](../../../Analysis/MasterTests/outputs/rtau_time_tangent_fast_recovery_audit_v1_20261130/receipt.json)
each passed 4/4 and replayed byte for byte. The audit
checks two nonconstant stiffnesses, nonzero integration
constants and the distinction between the clock mean and
the auxiliary weighted mean.

Next derive the actual higher ordinary estimate on the same
branch and compose it with the time-tangent energy and the
moving-inverse margins. The original fixed-charge and range
constraints remain part of that construction.
Physical interval OPEN. Review DEFERRED. physics_pass=false,
gate_effect=NONE.
