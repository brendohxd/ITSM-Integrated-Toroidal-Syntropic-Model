# A09.2 stronger background norm and balanced fast graph

30 November 2026. The actual frozen mixed principal symbol rules out
a mode-uniform fast estimate in the asymmetric \(H^3_Z\times H^2_\xi\)
state norm. The result includes the full first-order matrix. A
balanced \(H^3\) graph estimate holds for the reciprocal subsystem
with common advection on supplied stronger coefficients.

## Frozen transfer with the complete registered first-order matrix

Use the existing material-frame symbol \(k^2 A_2+k A_1\) with
the original canonical fast pair \((\zeta,\xi)\). The ordinary
rows have no \(k^2\) term. The fast block of \(A_2\) is
\[
 A_{2,f}=\begin{pmatrix}0&\kappa a_\phi\\-d&0\end{pmatrix},
 \qquad \omega=\sqrt{\kappa a_\phi d}.
\]
The certified whole-root intervals imply \(\omega>0.38\) and
\(\sqrt{\kappa a_\phi/d}>0.85\).
In the whole 20-dimensional state use the Euclidean norm on
ordinary slots and weights \(d,\kappa a_\phi\) in the squared
norm of the fast pair. The condition number of this
rescaling is below two and \(A_2\) is skew in this norm.
The interval entries of the complete \(A_1\), including both
cross blocks and all ordinary rows, have summed absolute
real and imaginary bounds below \(34\). This bounds its
ordinary Euclidean operator norm and gives a weighted norm
bound below \(68\). A constant common spatial advection
adds only a scalar complex phase.

At \(t_k=\pi/(2\omega k^2)\) the unperturbed fast block sends
the pure incoming \(\xi\) column to \(\zeta\) with amplitude
\(\sqrt{\kappa a_\phi/d}\). For the full principal system
the interaction representation with the unitary \(k^2 A_2\)
group gives a weighted transfer error of at most
\[
 \exp(|k| t_k \|A_1\|_{\rm weighted})-1 .
\]
This is below \(1/4\) for \(|k|\ge3400\) since
\(t_k<100/(19 k^2)\) and \(e^x-1\le2x\) for \(0\le x\le1/8\).
Thus the physical \(\zeta\) amplitude of the full frozen column
is at least \(0.63\) of the incoming \(\xi\) amplitude. An
additional bounded frozen zeroth-order matrix would only
add \(O(k^{-2})\) to the same exponent.

For input normalized in \(H^2_\xi\) with zero \(\zeta\), its
output \(H^3_\zeta\) norm is at least
\(0.63\sqrt{1+k^2}\) at \(t_k\). This shows why the asymmetric
spatial hypotheses can be sufficient for coefficient estimates
yet fail as a mode-uniform propagating state norm for the frozen
symbol. The calculation concerns the frozen principal comparison.
The column is a symbol input, with no claim that an unrestricted
pure Fourier input meets the finite physical range and charge
conditions in the actual variable coefficients. It establishes
no physical high-mode instability. The threshold is mathematical,
with no physical validity-window interpretation.

## Balanced \(H^3\) graph on supplied evolving coefficients

Use the actual reciprocal potential chart
\(X=j\zeta,\ Y=a_\phi\xi\), \(P_\Delta=-D(V_\Delta D)\), and write
\[
 \mathcal A=C P_\Delta,\qquad
 C=\begin{pmatrix}0&r\\-s&0\end{pmatrix},
 \qquad r=j/v,\quad s=a_\phi .
\]
The coefficients \(r,s,V_\Delta\) are uniformly positive.
On supplied coefficients take \(r,s,V_\Delta\in H^2\),
\(r_t,s_t\in H^1\) and \(V_{\Delta,t}\in H^2\) in this
reciprocal chart. The instantaneous diagonal weight
\(W=\operatorname{diag}(1/r,1/s)\) makes
\(\mathcal A\) skew in the weighted \(L^2\) norm. Equivalently
the bounded positive square-root transform gives the adjoint-pair
representation of the existing frozen graph owner.

Let \(Q_1(u)\) be the squared interpolated \(H^1\) graph norm
from this weighted \(L^2\) and the \(\mathcal A\) graph domain.
It is uniformly equivalent to \(\|u\|_{H^1}^2\) under the given
coefficient bounds. It is skew for the instantaneous operator.
Its fixed-argument time drift is bounded by \(C_1 Q_1(u)\).
Indeed the weighted \(L^2\) form varies by the logarithmic weight
rate. The graph form varies by this rate, the coefficient
matrix rate and
\(\|P_{\Delta,t}u\|_2\lesssim\|V_{\Delta,t}\|_{H^1}\|P_\Delta u\|_2\)
from the mean-zero elliptic estimate. Comparing both fixed-domain
forms gives the relative drift of the interpolation form, as in
the supplied \(H^1\) result.

With \(u=(X,Y)\), set \(E_3=\tfrac12[Q_1(u)+Q_1(\mathcal A u)]\).
It controls the balanced \(H^3\) norm. In the forward direction,
\(P_\Delta:H^3\to H^1\) by \(H^2\) multiplication.
Conversely \(\mathcal A u\in H^1\) implies \(P_\Delta u\in H^1\).
Then \(D(V_\Delta Du)=-P_\Delta u\) yields
\(V_\Delta Du\in H^2\) and \(Du\in H^2\) by positive division.
The lower-order \(Q_1(u)\) controls the two periodic constants.

For \(u_t=\mathcal A u+F\), the lifted variable obeys
\[
 (\mathcal A u)_t=\mathcal A(\mathcal A u)+\mathcal A_t u+\mathcal A F .
\]
The generator terms cancel in their instantaneous graph forms.
The coefficient term is \(H^1\): the matrix derivative is an
\(H^1\) multiplier on \(P_\Delta u\), and the differentiated
flux \(-D(V_{\Delta,t}Du)\) is \(H^1\).
The source term is controlled by \(F\in H^3\).
Thus the energy satisfies
\[
 E_3'\le C_3 E_3+C_4\sqrt{E_3}\,\|F\|_{H^3}
\]
with constants from the supplied positive coefficient and rate
bounds. This is an a priori subsystem estimate for smooth evolutions.

## Common advection and its coefficient rates

For \(u_t=\mathcal A u+b_{\rm adv}Du+F\), pull back the
unknowns by the common characteristic flow
\(\phi_t=-b_{\rm adv}(t,\phi)\). With \(J=D\phi>0\),
the reciprocal operator in the flow coordinate is
\[
 \widetilde {\mathcal A}=
 \frac{C\circ\phi}{J}
 \left[-D\left(\frac{V_\Delta\circ\phi}{J}D\right)\right] .
\]
Both Jacobian factors matter. The new weight is \(J(W\circ\phi)\)
and the reciprocal matrix-weight product retains skew symmetry.
For a supplied flow with \(b_{\rm adv}\in H^3\), with
integrable bounds and positive \(J\), the flow is \(H^3\)
and composition preserves the target norms. Starting with
\(V_\Delta\in H^3,\ V_{\Delta,t}\in H^2\) in the fixed chart,
the transported stiffness and its rate are in \(H^2\).
Starting with the fixed-chart \(r,s\in H^2\) and their rates
in \(H^1\), their transported versions and rates retain these
orders. For example
\(\partial_t(V_\Delta\circ\phi)=
(V_{\Delta,t}-b_{\rm adv}D V_\Delta)\circ\phi\) and
\(J_t=-(Db_{\rm adv}\circ\phi)J\).
The same graph proof therefore applies in the flow coordinate.
Original means and charge conditions are transported by the
inverse map. The graph norm keeps its positive kernel weights.

## Verification and remaining coupled problem

The [whole-root coefficient and graph calculation](../../../Analysis/MasterTests/outputs/rtau_balanced_higher_fast_graph_v1_20261130/receipt.json)
passed 7/7. The [separate full-matrix and moving-flux audit](../../../Analysis/MasterTests/outputs/rtau_balanced_higher_fast_graph_audit_v1_20261130/receipt.json)
passed 5/5. The numerical part uses the stored interval matrix
midpoint as an arithmetic control. The exact whole-root bound
comes from the interval majorants and the interaction estimate.
Both receipts replayed byte for byte.

For an actual stronger background, the balanced clock partner
and the common advection derivative must be supplied by the
same-action evolution. The full metric and ordinary forcing
currently has fewer spatial derivatives than the \(H^3\) force
source required by this isolated graph estimate. Its leading
cross terms must be included in a higher-order coupled energy
or removed by a justified coupled change. Raw forcing with
a mismatched norm does not establish a time of residence in
the moving-inverse neighborhood. The nonlinear constraint
domain and physical interval remain open.
Review DEFERRED. physics_pass=false, gate_effect=NONE.
