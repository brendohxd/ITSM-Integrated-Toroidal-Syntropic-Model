# A09.2 frequency-split second periodic change

30 November 2026. The exact second force row's rough coefficient rate
fits a modified periodic transformation on the same supplied spatial
background. This controls its reverse time term using \(Z_t\in L^2\).
The physical evolution and compatibility of such a background on a
nonzero interval are separate requirements.

## Actual multiplier and modified transformation

Use the fixed periodic coordinate, normalized mean \(M_0\), and
\(P=D^{-1}(1-M_0)\). After the first cross transformation, the
reverse multiplication row consists of a regular part \(W_s\) and
the rough-rate part
\[
 W_r=(DZ)\,a_\phi d_q L_o
\]
in the second fast row. The regular part includes the earlier
reverse local commutator and all remaining local coefficients of the
second force row. The commutator of the first change with multiplication
by \(W_r\) is bounded into fast \(H^1\), as for the other \(H^1\)
multipliers. Put \(K_s=-A_f^{-1}W_s\) and \(K_r=-A_f^{-1}W_r\)
in the reciprocal potential chart, with fast second-order operator
\(-A_f D^2\). Here \(K_s\in H^1,\ (K_s)_t\in L^2\) retain the
original second-change hypotheses. The supplied \(Z\in H^3\) and
principal \(H^2\) coefficient rows give \(K_r\in H^2\).
The product rule and the \(H^1\) multiplier on \(H^{-1}\) give
\((K_r)_t\in H^{-1}\) from \(Z_t\in L^2\).

For \(j\ge0\), let \(Q_j\) retain \(2^j\le |n|<2^{j+1}\) and let
\(S_j\) retain coefficient modes \(|m|\le s_j=2^{\lfloor 2j/3\rfloor-3}\).
The inequality with the possibly fractional \(s_j\) is applied to
integer modes. Define
\[
 \mathcal B_K o=\sum_{j\ge0}(S_jK)\,Q_j o .
\]
There is no contribution to this sum from the ordinary mean. Since
\(s_j\le2^j/8\), the products are supported in
\((7/8)2^j\le |n|<(17/8)2^j\) with bounded band overlap and
zero ordinary mean. Only the rough-rate coefficient uses this splitting.
The modified second change is
\[
 T_2=I+\mathcal U,\qquad
 \mathcal U(o,f)=(0,P^2(K_s o+\mathcal B_{K_r}o)).
\]
It has exact inverse \(I-\mathcal U\) since \(\mathcal U^2=0\).

## Spatial remainder with all interactions retained

Write periodic \(H^s\) norms with weights \((1+n^2)^s\).
For \(K\in H^2\), uniform \(\|S_jK\|_\infty\lesssim\|K\|_{H^2}\)
and the support estimate give \(\mathcal B_K:H^s\to H^s\) for
\(s=0,-1\). In the remainder \(K o-\mathcal B_K o\), the contribution
\(K M_0 o\) has norm at most \(\|K\|_{H^1}\|o\|_2\).
For the other terms split the omitted coefficient modes in each
input band into \(s_j<|m|<2^{j-3}\) and \(|m|\ge2^{j-3}\).

For the middle bands, Fourier Cauchy-Schwarz bounds the coefficient
tail in \(L^\infty\) by \(C(1+s_j)^{-3/2}\|K\|_{H^2}\).
The \(H^1\) weight of the product costs at most \(C2^j\), with
\(2^j(1+s_j)^{-3/2}\) uniformly bounded. Its output still has band
overlap bounded independently of \(j\), so square summation bounds
this contribution by \(C\|K\|_{H^2}\|o\|_2\).

For the high coefficient bands, a coefficient block \(Q_lK\)
multiplies the sum of the ordinary blocks \(Q_j o\) with \(j\le l+3\).
The product has maximum spatial frequency at most \(C2^l\), and
the ordinary sum has \(L^\infty\) norm at most \(C2^{l/2}\|o\|_2\)
by the finite number of modes. Its product with \(Q_lK\)
therefore has \(H^1\) norm at most
\(C2^{3l/2}\|Q_lK\|_2\|o\|_2\). Summation converges by
Cauchy-Schwarz with the \(2^{-l/2}\) factor left by the \(H^2\)
norm. Together these estimates give
\[
 \|K o-\mathcal B_K o\|_{H^1}\le C\|K\|_{H^2}\|o\|_2 .
\]
All excluded coefficient-input products remain in this spatial
remainder, including their low output frequencies.

## Time rate at the existing background order

For a coefficient rate \(G\in H^{-1}\), Fourier Cauchy-Schwarz
gives \(\|S_jG\|_\infty\le C(1+s_j)^{3/2}\|G\|_{H^{-1}}\).
On the retained output band the two primitives have \(L^2\)-to-\(H^1\)
norm at most \(C2^{-j}\). The choice of cutoff gives a uniform
bound on \(2^{-j}(1+s_j)^{3/2}\). Bounded overlap then yields
\[
 \|P^2\mathcal B_G o\|_{H^1}\le C\|G\|_{H^{-1}}\|o\|_2.
\]
The projections are fixed in the periodic coordinate, so this
applies to the coefficient-time term with \(G=(K_r)_t\).
The ordinary input time derivative is treated separately when
conjugating the generator. With \(K_s\) the usual estimate for
\(P^2((K_s)_t o)\) uses the \(L^1\) product.
For both estimates the dense Fourier-polynomial calculation
extends to the stated spaces by their uniform bounds.

The exponent \(2/3\) balances the two requirements of this split.
The retained rate costs the \(3/2\) power of coefficient cutoff
and gains one power of ordinary frequency from the primitives in
the \(H^1\) target. The omitted middle band gains the inverse
\(3/2\) power of cutoff and costs one power of ordinary frequency.
This is an operator splitting, independent of any physical cutoff
or selection of physical torus modes.

## Composition and preserved constraints

In \([\mathcal U,G_{\rm principal}]\), the fast leading term is
\[
 A_f D^2P^2(K_s o+\mathcal B_{K_r}o)
   =A_f\big[(1-M_0)K_s o+\mathcal B_{K_r}o\big] .
\]
The local multiplication cancels \(W_s+W_r\) up to the proved
spatial product remainder and the retained regular mean term.
All fast first-order terms applied to \(\mathcal U\) are \(H^1\)
because \(\mathcal U:L^2_o\to H^2_f\). The ordinary leading
operator maps \(L^2\to H^{-1}\), followed by
\(\mathcal B_{K_r}:H^{-1}\to H^{-1}\) and \(P^2:H^{-1}\to H^1\).
This also handles the ordinary advection term. The regular
coefficient \(K_s\) acts on \(H^{-1}\) by duality.
Multiplication by the variable fast coefficients is kept in this
composition. Already bounded remainder rows stay bounded under
\(I\pm\mathcal U\). The isolated reverse row contributes neither
order of the product with \(\mathcal U\) because both are one-way.
The time change has the same triangular identity
\(\mathcal U_t(I-\mathcal U)=\mathcal U_t\).

The output correction has zero ordinary periodic mean.
The original physical means, weighted constraints and charges
remain the pullbacks of the actual variables under the combined
changes. An inverse on their evolving compatible image and a
physical time interval still require the other bounds in the goal.

## Verification and scope

The [exact normal-form calculation](../../../Analysis/MasterTests/outputs/rtau_frequency_split_second_change_v1_20261130/receipt.json)
and [independent signed Fourier audit](../../../Analysis/MasterTests/outputs/rtau_frequency_split_second_change_audit_v1_20261130/receipt.json)
each passed 5/5 and replayed byte for byte. The audit checks that the
previous full product amplifies the low mode, that the corresponding
spatial tail is retained, and that the modified correction preserves
its mean convention.

This removes the need for \(DZ_t\in L^2\) in this normal-form term
on the supplied stronger background. The remaining work is to
compose the actual weak rates and moving compatible image and
establish stronger-background and inverse persistence. The physical
time window is open. Review DEFERRED. physics_pass=false, gate_effect=NONE.
