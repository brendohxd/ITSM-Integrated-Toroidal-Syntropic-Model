# A09.2 nonlinear Galerkin rate and metric-defect estimate

30 November 2026. A nonlinear energy projection in the exact planar
constraint chart has a differentiated rate equation with an explicit
projection-defect term. The actual pulled-back mixed energy admits
the weak-tier metric derivative needed to bound that term. This
gives a cutoff-independent time-rate estimate on a supplied
uniform strong neighborhood. A discrete recovery estimate for
the highest spatial background derivatives remains necessary.
R-tau unadopted. Review deferred, physics_pass=false, gate_effect=NONE.

## Exact constrained trial equation and its derivative

Use the [nonlinear chart](RES001_RTAU_NONLINEAR_CONSTRAINT_CHART_V1_REPORT_2026-11-30.md)
and write \(\Psi(x)\) for the full reconstruction from \(x\) in its
fixed reference kernel. Denote the low source energy space by
\(\mathcal X\) and the ordinary/fast higher background tier by
\(\mathcal Y\). Thus the ordinary free configuration and its derivative
are counted in \(H^1\) and \(L^2\) respectively at the low tier,
with \(L^2\) momentum and corrected density, fast \(H^1\),
and finite partners. Let \(\mathcal F(x)\) be the exact vector
field expressed in this chart, with the autonomous harmonic
convention for this formula. On smooth compatible data it is
given by the actual canonical, density and auxiliary rates and
the original fixed charge and gauge laws. The finite graph and
projected implicit inverses are included in \(\Psi\) and its
differentials. In particular differentiating a reconstructed
curve uses \(D\Psi\,x_{tt}+D^2\Psi[x_t,x_t]\).

Write \(a_x\) for the mixed energy of the corresponding smooth
tangents, pulled back to the fixed reference space by the full
tangent transformation at \(\Psi(x)\) and \(D\Psi(x)\).
Let \(\mathcal V_n\) be fixed smooth finite reference trial spaces
with dense union, constructed from the earlier compatible basis.
The exact root is \(x=0\), in every \(\mathcal V_n\). Set
\(x_n(0)=0,\ v_n=\dot x_n\in\mathcal V_n\) and require
\[
 a_{x_n}(w,v_n-\mathcal F(x_n))=0
 \quad\text{for all }w\in\mathcal V_n .
\]
This uses a positive finite Gram matrix. It defines a smooth
finite local equation while the chart and energy inverses hold.
All nonlinear constraints hold by construction along its
reconstructed curve. Smoothness at the initial root implies
\(v_n(0)\) converges in the mixed norm to \(\mathcal F(0)\)
by energy-orthogonal projection onto the dense reference spaces.

Use real pairings below, or the real part for complex spectral
coordinates. With \(d_n=v_n-\mathcal F(x_n)\), differentiate
against the same fixed trial vector, then test with the value
\(w=v_n(t)\):
\[
 a_x(w,\dot v_n-D\mathcal F(x)v_n)
                  =-Da_x[v_n](w,d_n).
\]
For \(E_n=a_x(v_n,v_n)\) this gives the exact relation
\[
 \begin{split}
 \dot E_n={}&2a_x(v_n,D\mathcal F(x)v_n)
              +Da_x[\mathcal F(x)](v_n,v_n)\\
        &+Da_x[d_n](v_n,v_n)-2Da_x[v_n](v_n,d_n).
 \end{split}
\]
The last line is the projection contribution. It does not vanish
merely because \(a_x(w,d_n)=0\). For a prescribed nonautonomous
harmonic history, the same differentiation also carries
\(\partial_t a_x\) in both rate formulas and the known
\(\partial_t\mathcal F\) term. No estimate below exchanges
the approximate rate \(v_n\) with the continuum rate without the
displayed defect.

## Derivative of the reciprocal graph pairing

In the reciprocal potential coordinates the fixed-field fast
forms of the [graph owner](RES001_RTAU_LOCAL_ENERGY_AND_BACKGROUND_V1_REPORT_2026-11-29.md)
use the positive multipliers \(m,o\) and stiffness \(V\).
For a potential \(p\) and interpolation parameter \(\lambda>0\)
set
\[
 q_\lambda(p)=\min_{p=p_0+p_1}
     \big[\|p_0/m\|_2^2+\lambda^2
        (\|p_1/m\|_2^2+\|oP_Vp_1\|_2^2)\big],
 \qquad P_V=-D(VD).
\]
Integrating \(q_\lambda(p)/\lambda^2\) gives the spectral graph
pairing up to the fixed interpolation constant. The fixed endpoint
spaces in this formula are \(L^2,H^2\).

It suffices to use \(H^1\) coefficient variations of \(m,o,V\).
Indeed \(P_V:H^2\to L^2\), and its variation
\(-D(\delta V Dp_1)\) is bounded there since \(D\delta V\in L^2\)
and \(Dp_1\in H^1\). Conversely the elliptic flux \(V Dp_1\)
is \(H^1\) when \(P_Vp_1\in L^2\), so division by the positive
\(V\in H^1\) gives \(Dp_1\in H^1\). Normalized periodic
Poincaré with the retained constant potential provides the
endpoint equivalence. The two endpoint forms therefore have
first and second variations bounded relative to themselves
on a small positive coefficient neighborhood, uniformly
in the interpolation parameter when combined with
the displayed weights.

For a small coefficient increment \(h\) let \(u\) and
\(u_h\) be the two minimizing pairs on the affine decomposition
of the same \(p\). Their difference lies in the homogeneous
decomposition space. Subtracting the two stationary equations
and testing by that difference gives
\(\|u_h-u\|_{\lambda}\le C\|h\|_{H^1}\|u\|_{\lambda}\)
in the original endpoint-sum norm. Thus the differential of the
infimum is the coefficient derivative at the fixed minimizer,
and its error is
\(O(\|h\|_{H^1}^2 q_\lambda(p))\), uniformly in \(\lambda\).
Integration and polarization give the derivative bound
\[
 |D Q_g[h](r,s)|\le C\|h\|_{H^1}\|r\|_{H^1}\|s\|_{H^1}.
\]
The same comparison of stationary equations gives continuity
of the derivative on the positive neighborhood. This takes a
general coefficient variation, independent of whether it is
an exact evolution rate. The ordinary Ward symmetrizer has the
corresponding \(L^\infty\) coefficient differential on its
positive complement. Both stationary and constant-potential
directions remain in the energies.

## Weak differentiability of the actual pullback

The weak nonlinear spatial chart is smooth into
\(q_o\in H^1,\ \pi_o\in L^2,\ \psi\in H^2,
Z,\pi_\psi\in H^1\). The inverse force Legendre map uses
only \(H^1\) inputs in the clock velocity and slope.
Thus \(m,o,V\) above and the stationary ordinary energy
coefficients have the required coefficient differentiability.
The local ordinary material kinematics and its weighted
shift are smooth at this tier into \(U_o\in L^2,S\in H^1\),
while the clock kinematics is \(H^1\). The corresponding
linearized kinematics has the same weak bounds. Using the
actual moving corrected-density coefficients for the tangent
coordinate also fits the weak norm: its material curvature
multiplier lies in \(L^2\), and it multiplies the bounded
\(H^1\) or better clock primitive. The density chart does
not require a pointwise ordinary material velocity in
\(H^1\) on this weak tier.

The apparent higher derivative in the first-row potential can
be handled at this tier using the
[fixed-coordinate paired flux](RES001_RTAU_DIFFERENTIATED_GEOMETRY_REMAINDER_V1_REPORT_2026-11-30.md).
This is an algebraic regrouping of the same lift used by the
[full mixed tangent](RES001_RTAU_FULL_MIXED_TANGENT_V1_REPORT_2026-11-30.md).
In the fixed-coordinate regrouping keep \(L_t\chi\) in the
paired flux, and keep \([L,bD]\chi+L(c\chi)\) in the clock
piece; the material regrouping combines the same \(S\)
commutator and \(L_t\) into \(L_1\) without adding a term.
Here background coefficient rates in the lift are evaluated
using the actual instantaneous kinematic maps as functions
of the state. Differentiating those functions in an arbitrary
chart direction is distinct from replacing a trial derivative
by a continuum rate.

In the paired flux, \(V_t\) is \(L^2\) and multiplies
\(D\chi\in H^1\). The linearized log-volume and log-stiffness
rates, after the metric and clock shift pairing, use the
\(L^2\) material and normalized gauge variations. They
multiply \(H^1\) factors. Hence the differentiated geometric
flux and \(VDF\) lie in \(L^2\) at the weak tier. The local
remainder can be read in \(H^{-1}\): \(d=D(vb)/v\) is \(L^2\)
so \(Dd\in H^{-1}\) multiplies an \(H^1\) flux, and the
factor \(TZ\) is \(H^{-1}\) by the differentiated original
auxiliary equation using the \(H^1\) clock and \(L^2\)
metric kinematics. These weak products retain the weighted
projection. The derivative commutator \([L,bD]\chi\)
also lies in \(H^{-1}\) for \(b\in H^1\): the terms outside
a divergence contain either \(L^2\)-by-\(L^2\) products
or a weak derivative of an \(L^2\) coefficient times the
\(H^1\) clock gradient. The stationary principal flux
subtraction uses a smooth \(H^1\) coefficient times the
ordinary \(L^2\) input in the flux; its derivative coefficient
times that input is allowed in \(L^1\). Thus the source of the
combined weighted Green potential is a smooth map to
\(H^{-1}\) linear in the input tangent. Green inversion
\(H^{-1}\to H^1\) uses the fixed periodic normalization.
Differentiating it includes the inverse stiffness and the
derivative of the weighted target \(vQ_v\). This proves weak
operator differentiability of the lift into fast \(H^1\);
the stronger \(H^2\) spatial lift is used separately in the
generator proof on the strong tier.

The first periodic change uses an \(H^1\) local cross coefficient
and the fixed primitive \(P\). Its weak derivative maps \(L^2\)
to \(H^1\). The second uses \(P^2\) on a regular reverse
coefficient with one spatial derivative and the separate
coefficient \((DZ)a d_q L_o\). At the weak tier the regular
coefficient is \(L^2\): the symmetrizing principal coefficients
and \(C\) are local \(H^1\) functions and \(D C,DV\) are
\(L^2\). The retained canonical reverse multiplier is local
except for the displayed \(DZ\in L^2\) factor. Their variations
have the same \(L^2\) order at this tier. The regular product
with an \(L^2\) ordinary tangent is in \(L^1\), and \(P^2\)
takes it into \(H^1\). The frequency-split correction has its
bounded \(H^{-1}\)-coefficient-to-operator estimate, which
applies also to these \(L^2\) variations. No spatial derivative
of the weak trial rate \(Z\)-slot beyond one is assumed.
Finite complement and physical mean maps are smooth by the
chart calculation. Combining these facts with the graph
derivative proves
\[
 |Da_x[y](u,v)|\le C\|y\|_{\mathcal X}
                            \|u\|_{\mathcal X}\|v\|_{\mathcal X}
\]
on the sufficiently small weak chart with the stipulated
energy equivalences. The analytic statement concerns the
energy pullback; it gives no weak-tier bound on the unbounded
differentiated generator itself.

## Conditional uniform time-rate bound and remaining recovery

On a supplied bounded strong neighborhood with the actual
inverse margins, the first line of the rate identity is
bounded by \(C E_n\) using the exact mixed tangent energy
evaluated with continuum instantaneous coefficient velocity
\(\mathcal F(x)\). The original Ward equations apply to that
formal same-action jet at each smooth compatible state.
The second line is bounded by \(C\|d_n\|_{\mathcal X}E_n\)
using the weak metric derivative. Since the projection is
orthogonal in \(a_x\),
\(\|d_n\|_{a_x}\le\|\mathcal F(x)\|_{a_x}\).
The latter has a uniform bound on the given strong ball by
the local action fluxes and auxiliary derivative. This yields
a dimension-independent time-rate estimate **as long as**
the strong bound and inverse margins hold.

This is a different finite scheme from the raw canonical
Fourier ODE of the [Ward-defect owner](RES001_RTAU_GALERKIN_WARD_DEFECT_V1_REPORT_2026-11-30.md).
Its energy does not imply that the raw Euler defect converges
in the previously derived norms. More importantly, the two
continuum fast elliptic recoveries control high spatial data
from the exact rate \(\mathcal F(x)\), while the finite energy
controls \(v_n\). In general substituting \(v_n\) into that
recovery incurs \(d_n\) in the same fast \(H^1\) target.
Energy orthogonality supplies no small bound on that term.
A uniform lifespan needs a compatible discrete elliptic
recovery from \(v_n\) or a separate spatial estimate that
keeps the strong ball uniformly, as well as a consistency
argument for this nonlinear metric projection.

## Verification and next step

The [frozen contract](RES001_RTAU_NONLINEAR_GALERKIN_RATE_V1_SPEC_2026-11-30.md),
[rate identity receipt](../../../Analysis/MasterTests/outputs/rtau_nonlinear_galerkin_rate_v1_20261130/receipt.json)
and [independent envelope and weighted Green audit](../../../Analysis/MasterTests/outputs/rtau_nonlinear_galerkin_rate_audit_v1_20261130/receipt.json)
passed 6/6 and 4/4 with 879 and 881 pins. Both replayed byte
for byte. The exact fixtures retain a nonzero metric-defect
contraction and the changing minimizing pair. The uniform
metric derivative follows from the analytic estimates above.

Test discrete recovery for the nonlinear finite scheme, starting
with the two actual reciprocal elliptic principal rows. The
deciding estimate must use the projected rate and control the
chart, coefficient and range corrections without a factor
growing with the cutoff.
