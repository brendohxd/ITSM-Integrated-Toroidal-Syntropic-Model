# R-tau moving fast energy coefficient-rate form

29 November 2026. A09.2. The fast graph energy's instantaneous
coefficient-rate contribution is unbounded on the spatial norms
available at the prepared slice, including on compatible momentum
tests. The mass rate is bounded in \(H^{-1}\) along the compatible
variation family, but the graph form applies two derivatives to its
product with a smooth low-frequency mode. The geometry-rate terms
available in \(H^1\) are bounded on these tests. The full coupled
energy and its cancellations remain open.

This is the result of the
[moving-form contract](RES001_RTAU_MOVING_FAST_FORM_V1_SPEC_2026-11-29.md)
on the [frozen energy](RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_REPORT_2026-11-28.md)
and the
[compatible force-mass rate](RES001_RTAU_COMPATIBLE_MASS_RATE_V1_REPORT_2026-11-29.md).

## Exact derivative in the physical momentum coordinate

In the original normalized periodic coordinate write
\(P=-D(V_\Delta D)\), \(B=rPs\), \(r=\sqrt{bNv}/v\),
\(s=\sqrt{a_\phi}\), \(T=(I+B^*B)^{1/2}\). With physical
momentum \(\xi\), let \(y=s\xi\) at the prepared coefficients.
The momentum part of the doubled energy is \(\langle y,Ty\rangle\).
The form norm \(\|y\|_T=\|T^{1/2}y\|_2\) is equivalent to \(H^1\)
and the graph domain of \(T\) is \(s^{-1}H^2\). We keep the identity
in \(T^2\) and all periodic modes.

For an instantaneous relative mass rate \(\varphi=\dot a_\phi/a_\phi\),
freeze the other coefficients and consider \(a_\phi(\epsilon)=a_\phi(1+\epsilon
\varphi)\). At fixed physical momentum the energy matrix in the initial
\(y\) variable is \(M_\epsilon T_\epsilon M_\epsilon\), with
\(M_\epsilon=\sqrt{1+\epsilon\varphi}\) and
\(T_\epsilon^2=I+M_\epsilon(T^2-I)M_\epsilon\).
Use positive spectral values \(t_i,t_j\) of \(T\) and write
\(\varphi_{ij}\) for the matrix element of multiplication by
\(\varphi\). The exact derivative on smooth inputs is

\[
 \left(\frac{t_i+t_j}{2}
       +\frac{t_i^2+t_j^2-2}{2(t_i+t_j)}\right)\varphi_{ij}
 =\left(t_i+\frac{t_j^2-1}{t_i+t_j}\right)\varphi_{ij}.
\]

The first term on the left differentiates both physical normalization
factors. The other differentiates the positive square root. For fixed
smooth \(\varphi\), the variation of the squared graph form is
relatively bounded on \(H^2\), whose domain stays fixed. Differentiating
the quadratic interpolation integral of the frozen-energy proof is
justified by the same relative graph bound on its integrable
integrand. On spectral vectors the differentiated resolvents give
\((2/\pi)\int_0^\infty[(1+\tau^2t_i^2)(1+\tau^2t_j^2)]^{-1}d\tau
=1/(t_i+t_j)\). Polarization gives the displayed identity.

For fixed smooth \(g_0\) the full derivative acting on this input thus
splits into

\[
 T(\varphi g_0)+\mathcal R(\varphi)g_0,\qquad
 \mathcal R(\varphi)g_0
 =\int_0^\infty e^{-tT}\big[\varphi\,e^{-tT}(T^2-I)g_0\big]\,dt.
\]

The integral is bounded in \(H^{-1}\) by \(C(g_0)\|\varphi\|_{H^{-1}}\).
Indeed the semigroup decays at least as \(e^{-t}\) in the \(T\)-form norm
and its dual, and these are equivalent to \(H^1,H^{-1}\).
\((T^2-I)g_0=B^*B g_0\) is smooth. Multiplication \(H^{-1}\times H^1\)
into \(H^{-1}\) follows by duality from the one-dimensional \(H^1\)
product bound. The resulting integrand is bounded by a constant times
\(e^{-2t}\|\varphi\|_{H^{-1}}\).

## Test on the actual compatible momentum range

Keep all configuration variations zero, so \(\zeta=0\). Allow a trial
clock momentum \(\xi=y/s\) and solve for the longitudinal momentum
\(\delta p_{hzz}=W/a\), using the spatial scale \(a=\exp(\lambda)\).
The original equation is \(DW=\psi'\xi/(2a)\). First use the normalized
primitive after subtracting the mean of this source, and keep its
constant chosen to enforce the original momentum mean. Exact
compatibility requires the subtracted source mean to vanish.
The transverse and auxiliary rows vanish with the held slots. The
U(1) variation is zero. The original \(I\) variation is the mean of
\(-Np\,\xi-RV_{hzz} W/a\), in the existing
[canonical partner convention](RES001_RTAU_CONSTRAINED_FAST_TEST_LIFT_V2_REPORT_2026-11-27.md).
This charge and the original mean restrictions are finitely many smooth
linear functionals of \(y\), also bounded on \(H^{-1}\), since the
normalizers and fixed coefficients are smooth and the primitive gains
one derivative. The corrected density coordinate is output by this
lift and may vary.

Write this finite set as \(\Lambda\), use a smooth right inverse \(J\)
on its range, and set \(Q=1-J\Lambda\). Such a choice exists on the
range because smooth inputs are dense and the range is finite
dimensional. A dependent functional requires no separate division.
Then \(Qy\) is a compatible physical momentum input and \(J\Lambda y\)
has \(H^1\) norm bounded by a constant times \(\|y\|_{H^{-1}}\).
The projection retains the chosen physical momentum mean and does not
discard unrelated dynamical modes.

Take \(g_0\) to be the \(y\) of the nonzero smooth canonical partner
from the registered lift, which satisfies these original functionals.
Its clock part is a nonzero finite sine combination. Shrink the support
inside sign-resolved cell 2 so that \(g_0\) stays away from zero there.
Use the earlier compatible configuration-rate family with this cutoff.
Its \(\varphi_n=\delta(\partial_t a_\phi)/a_\phi\) is bounded in
\(H^{-1}\), since \(D^2\zeta_n\) is bounded there and the remainder
is \(L^2\)-bounded. The two-quadrature Gram bound on the cutoff
still gives \(\|\varphi_n g_0\|_2\ge c n-C\) for some \(c>0\).
All functions at finite \(n\) are smooth. Put

\[
 y_n=\frac{Q(\varphi_n g_0)}{\|Q(\varphi_n g_0)\|_T}.
\]

The corrections \(J\Lambda(\varphi_n g_0)\) are bounded in \(H^1\).
The numerator consequently has an unbounded \(T\)-form norm.
Pairing the derivative with the unit compatible input \(y_n\)
gives \(\|Q(\varphi_n g_0)\|_T+O(1)\): the finite correction is
bounded by the form Cauchy–Schwarz inequality and the integral remainder
by the \(H^1,H^{-1}\) pairing. The longitudinal reconstruction adds only
a bounded primitive and weighted mean correction to the input norm.
Polarization yields failure of a uniform quadratic bound on compatible
linear momenta. The argument does not rely on the constant mode being
admitted by the fixed-charge conditions.

## Geometry rates and scope of rejection

For these momentum tests \(x=\sqrt{bNv}\,\zeta=0\). With \(s\) fixed,
the other fast graph variations come from \(r,V_\Delta\) in \(B\).
Their rate variations are bounded in \(H^1\) on the configuration-rate
family by the material Legendre and shift bounds. The perturbation
\(\delta B=(\delta r)Ps-rD((\delta V_\Delta)D)s\) is then bounded
from \(H^2\) to \(L^2\). The divergence term uses the \(L^\infty\)
bound on the first derivative of the \(H^2\) graph input. The graph
norm comparison gives relative changes of size \(O(|\epsilon|)\) in
the squared graph norm. Interpolating with the fixed \(L^2\) metric
gives relative changes of the same order in the squared \(T\)-form
norm. These geometry terms have bounded matrix elements on the
unit compatible tests, so they cannot absorb the unbounded
mass-rate contribution within the fast graph form.

The rejected estimate is a separate instantaneous coefficient-rate
bound for this fast energy at the prepared slice. The calculation
takes variations of the coefficient rates at the fixed prepared
coefficients. The derivatives of the full coupled energy also contain
changing state and map terms, ordinary contributions, cross-block
terms and evolution terms. No assertion here excludes their
cancellation or an energy modified using the action. A stronger spatial
domain would require its own persistence estimate.

The symbolic split and nonflat matrix controls pass 8/8. The separate
nonzero-mode Fourier and range controls pass 7/7. The actual
variable-coefficient conclusion follows from the analytic form and
constraint argument above, with the earlier sign enclosure. R-tau
UNADOPTED. Review DEFERRED. physics_pass=false. gate_effect=NONE.

- [Calculation receipt](../../../Analysis/MasterTests/outputs/rtau_moving_fast_form_v1_20261129/receipt.json)
- [Separate control receipt](../../../Analysis/MasterTests/outputs/rtau_moving_fast_form_audit_v1_20261129/receipt.json)
