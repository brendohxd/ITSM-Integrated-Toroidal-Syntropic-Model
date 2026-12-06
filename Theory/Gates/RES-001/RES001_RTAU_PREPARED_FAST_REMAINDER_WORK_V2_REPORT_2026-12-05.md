# A09.2 prepared fast remainder work in the original mixed energy

5 December 2026. Evaluate the explicit first and second fast source rows
of the [full mixed system](RES001_RTAU_FULL_MIXED_ENERGY_ACTUAL_BALL_V1_REPORT_2026-12-01.md)
at the registered prepared event. The reciprocal divergence and original
principal cross terms remain in the generator. Use the original compatible
tangent, finite partners, fixed charges, and weighted lapse and shift.

## First force row

Write \(T=\partial_t-(S^x+e)D\). Keep
\[
 R_X=(Tj/j)X+j(\sigma DZ+M_v F_*),\qquad
 M_v f=\langle vf\rangle/\langle v\rangle .
\]
The original \(M_v\) costs at most four from \(L^2\) to the
constant \(H^1\) slot since \(v\le2\), \(\langle v\rangle\ge1/2\).
In \(M_vF_*\) the weighted divergence integrates to zero; retain
the mean of the full source as evaluated with the original weight.
The [prepared source estimate](RES001_RTAU_PREPARED_SOURCE_ADVECTION_WORK_V2_REPORT_2026-12-04.md)
gives \(\|F_*\|_2<10^{97}\mathcal D\). The prepared weighted shift
and auxiliary jets give \(\|\sigma\|_{H^1}<10^7\mathcal D\) and
\(\|DZ\|_{H^1}<10^4\). The graph multiplier \(j\) costs at most one.
Use the graph bound \(\|\partial_t\log j\|_{H^1}<9\) and
\(\log j=\log b_{\rm reg}-\beta\psi\). The prepared shift and
force first jets bound \(S^x+e\) as an \(H^1\) multiplier by
\(10^4\). These give \(\|Tj/j\|_{H^1}<10^6\).
The prepared inverse gives \(\|X\|_{H^1}\le8\cdot10^{102}Z_T\)
and the weak lift gives \(\mathcal D<10^{163}Z_T\).
With the periodic \(H^1\) product constant four,
\(\|R_X\|_{H^1}<10^{262}Z_T\).

## Second force row

After the original reverse multiplier is extracted, the
canonical remainder is
\[
\begin{aligned}
 R_\xi={}&(D\pi)\sigma+\pi r_S+(DC_q)\delta q+C_q\widetilde r_q
          +(DC_s-C_s\ell/\kappa)D\chi\\
         &+(C_s/\kappa)(Q_h r_{q,h}+P_h\delta h-\zeta)
          +C_\zeta\zeta+Q_{\rm loc}.
\end{aligned}
\]
Here \(D\sigma=W_So+r_S\) uses the weighted shift constant and
the combined variation of the inverse metric, as in the original
gauge. Use the [prepared shift-tail receipt](../../../Analysis/MasterTests/outputs/rtau_prepared_static_ordinary_work_v1_20261204/receipt.json)
and fixed scalar coordinate cost at most 16 to bound \(\|r_S\|_{H^1}\) by
\(10^{11}\mathcal D\). The remainder \(\widetilde r_q\) includes
its original clock/lapse-gradient partners and fits \(10^6\mathcal D\).
The auxiliary equation has already removed \(D^2\chi\) from this
source. The corrected density \(w\) stays at \(L^2\) order in
its extracted canonical column.

For the [canonical force coefficients](RES001_RTAU_SECOND_FORCE_ROW_V1_REPORT_2026-11-30.md),
take \(C_s=-M(F_{ss}-F_{sp}^2/F_{pp})-2\beta d Z\) and
\(C_q=(DZ-2\beta Zs)d_q-\mathcal F_q\). The force contribution
to \(\mathcal F_q\) uses \(F_{s,q}\) and the \(F_{sp}\) product
with the local proper-clock response. These and \(F_{ss}\)
in \(H^2\) use up to fourth force derivatives. The prepared
positive box, chain rule and measured \(F_{sp},F_{pp}\) first jets
are the same as for the [prepared geometry work](RES001_RTAU_PREPARED_GREEN_GEOMETRY_WORK_V1_REPORT_2026-12-04.md).
The \(H^2\) forces and \(H^1\) geometric products give
\(\|C_s\|_{H^2},\|C_q\|_{H^2}<10^{82}\). In the products
containing a second derivative of a force coefficient, the other
factor is evaluated with its measured lower jets. For the other
geometric multipliers in \(R_\xi\), including \(Q_h,P_h,\ell\)
and \(\kappa^{-1}\), allow \(10^6\) in \(H^1\) from the prepared
clock and metric jets.

Keep every term in \(Q_{\rm loc}\) with the canonical
\(\delta E=p(\xi/v-F_p\delta\log v)-F_q\delta q-F_sD\chi\),
its lapse differential and the \(T_\xi\xi+\alpha D\chi\) compensation.
The prepared \(H^1\) multiplier budget \(10^{76}\) for the individual
force partials and their first jets suffices. The normalized
primitive carries the original mean and maps \(L^2\) to \(H^1\).
All other coefficients in these local products use the prepared
geometry and regulator jets. Thus \(\|Q_{\rm loc}\|_{H^1}\)
and \(\|C_\zeta\zeta\|_{H^1}\) each fit \(10^{89}\mathcal D\).
Together the displayed products give \(\|R_\xi\|_{H^1}<10^{99}\mathcal D\),
allowing the fixed coordinate conversions.

Use the measured graph multiplier of \(a\) and
\(\|\eta\|_{H^1}<10^{143}\) from the prepared Green geometry.
The reaction in the normalized row is \(\eta\widehat Y\), where
\(\|\widehat Y\|_{H^1}\le8\cdot10^{102}Z_T\). The potential part
of the reaction was included already in the
[complete material work](RES001_RTAU_PREPARED_MATERIAL_SOURCE_TIME_WORK_V1_REPORT_2026-12-05.md),
as \((T-\eta)\Phi\). The explicit part thus gives
\(\|\eta\widehat Y+a R_\xi\|_{H^1}<10^{263}Z_T\).

## Work and remaining proof

The work of the two explicit fast remainders together, after
the two original periodic changes and energy test, is below
\(10^{374}\mathcal E\). Adding the complete transported material
potential gives a prepared fast-source bound \(10^{400}\mathcal E\).
It covers the weighted first-force mean and shift and all the
displayed second-force residual work. The ordinary basis and
coordinate terms, full common-domain work, propagated strong
error and first chart transition remain open. The \(t=0.05\)
benchmark is uncertified.

The archived raw ordinary momentum-tail gain is 138576, and the
raw curvature-tail gain is 896. The earlier advection exposition's
rounded \(10^5\) cap was understated for the raw momentum tail.
In that estimate it enters through \(r_U\): the measured gains
still give \(32(138576+896+32)<10^8\). The derivative estimate
uses the sum of the two tails below \(2\cdot10^5\). The previous
work bounds therefore keep their stated slack with these measured
inputs. Review is deferred, \(\texttt{physics\_pass=false}\),
\(\texttt{gate\_effect=NONE}\).

The first version failed the intermediate canonical force budget.
The product allowance for the auxiliary metric and curvature-tail
columns was above the provisional rounding. This revision carries
the larger bound through the work. The first receipt is preserved.
