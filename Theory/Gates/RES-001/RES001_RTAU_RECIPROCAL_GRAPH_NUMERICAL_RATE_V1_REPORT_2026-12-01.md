# A09.2 numerical reciprocal graph energy and rate bounds

1 December 2026. On the certified compatible R-tau spatial ball, the
doubled reciprocal graph energy is between \(1/100\) and \(6\) times
the squared physical \(H^1\) norm of its two fields. Its coefficient
rate along the actual background vector field is bounded by
\(5\times10^8\) times the energy, in the registered units.
The differential in arbitrary weak physical input directions has a
separate bound of \(10^4\) times the input norm and the energy.
These estimates concern the reciprocal graph block.

## Actual force partials and spatial neighborhood

Use the same exact prepared root and adapted clock Legendre equation
as the [full compatible chart](RES001_RTAU_FINITE_COMPATIBLE_RADIUS_V1_REPORT_2026-11-30.md).
Set \(T=w^{\mathsf T}hw\), \(L=R^{\mathsf T}hw\) and
\(Y=R^{\mathsf T}hR\) in the original force notation. The rate
calculation uses the full expressions
\[
 F_p=3\gamma(\gamma p+w^z s)-3A\sqrt Y\,L,\qquad
 F_{pp}=3\gamma^2-3A(\sqrt Y\,T+L^2/\sqrt Y).
\]
The prepared interval calculation differentiates these in the six
metric, three frame, slope and proper-rate slots of the adapted
coordinate. It keeps one spatial derivative of each partial. The
metric and frame are pulled back with their original fixed weights
and the slope is \(J D_z\psi\). The original proper rate is a scalar.

The result at the prepared state, in the maximum of the value and
first derivative sup norms, is
\[
 \|F_{pp,*}-3\|_{W^{1,\infty}}\le2^{-24},\qquad
 \max_j\|\partial_j F_{p,*}\|_{W^{1,\infty}}
     \le7772\,2^{-24}\quad(j\ne p),\qquad
 \max_j\|\partial_j F_{pp,*}\|_{W^{1,\infty}}
     \le4911\,2^{-24}.
\]
These are outward bounds on 32 continuum root cells. The first
attempt at the interval norm used a repeated mixed product to form
\(R^{\mathsf T}hR\) and could not certify its positive lower endpoint.
The final version uses squared diagonal terms and retains every
off-diagonal term and derivative. The first setup source, hash and
failed log are preserved locally.

On the compatible graph the strong field displacement is below
\(10^{-340}\) and the proper-rate \(H^3\) displacement below
\(10^{-129}\), by the
[uniform fast rate owner](RES001_RTAU_UNIFORM_FAST_BACKGROUND_RATE_V1_REPORT_2026-12-01.md)
and its pointwise Legendre composition bound. For the original
force, apply Cauchy's estimate through order five on the
\(10^{-13}\) positive branch box, followed by one spatial derivative.
The fields supplying those partials are therefore close enough to
the exact root to transfer the \(W^{1,\infty}\) bounds with an
increment below \(10^{-4}\). It is sufficient to use
\(2.99<F_{pp}<3.01,\ |DF_{pp}|<0.01\) and \(W^{1,\infty}\) cap one
on all the other partials just listed.

## Graph coercivity with its two constant potentials

Use \(j=bN,\ a=N/(vF_{pp}),\ r=\sqrt{j/v},\ s_0=\sqrt{a}\),
\(V=vh^{zz}\). Here \(s_0\) is a graph multiplier, and \(s=D\psi\)
continues to denote the clock slope in the force.
The inherited near-identity geometry and clock bounds give
\(N,v,V\in(0.99,1.01)\) and first derivative magnitudes below 0.02.
In particular \(V=\operatorname{cof}_{zz}(h)/v\) and
\(V^{-1}=v/\operatorname{cof}_{zz}(h)\).
The coefficient caps yield \(j\in(0.4,0.5)\), \(a\in(0.3,0.4)\),
and \(r,s_0\in(0.5,0.8)\). The derivatives of \(j,a\) have magnitude
below 0.02. Their \(H^1\) multiplication norms are at most one,
and the inverse multiplication norms below four. These bounds use
\(\|f\|_\infty\le2\|f\|_{H^1}\) in the product rule.

Apply the [frozen graph equivalence](RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_REPORT_2026-11-28.md)
with the ordered multiplier pair \((m,o)=(r,s_0)\) or \((s_0,r)\).
The periodic elliptic estimate has \(C_P<3\) and the potential graph
norm inequalities have squared-norm constants \(c\ge1/6,\ C\le6\).
The original potentials for the field pair \((Z_1,\xi)\) are \(jZ_1\)
and \(a\xi\). Comparing their multiplication maps gives
\[
 \tfrac1{100}(\|Z_1\|_{H^1}^2+\|\xi\|_{H^1}^2)
 \le 2E_g
 \le 6(\|Z_1\|_{H^1}^2+\|\xi\|_{H^1}^2).
\]
The identity in each graph weight keeps the constant potential
with positive norm. No spatial mean is discarded.

## Rate from the actual background and weak directional derivative

The canonical clock rate and metric volume rate give
\[
 F_{pp}p_t=(\pi_\psi)_t/v-F_p\,v_t/v-F_{p,q}\cdot q_t-F_{ps}D\psi_t .
\]
In this formula the other \(q\) slots are the six metric and three
frame slots. Use the \(H^1\) multiplier cap one on \(1/F_{pp}\),
the cap three on each of the force partials used in the differentiated
equations, and \(\|F_p\|_{H^1}\le2\). From the
[actual background rates](RES001_RTAU_UNIFORM_REFERENCE_BACKGROUND_RATE_V1_REPORT_2026-12-01.md)
one obtains \(\|p_t\|_{H^1}<2\times10^6\),
\(\|(F_{pp})_t\|_{H^1}<7\times10^6\),
\(\|\partial_t\log a\|_{H^1}<8\times10^6\),
and \(\|\partial_t\log j\|_{H^1}<9\).
The determinant and inverse metric rates give
\(\|V_t\|_{H^2}\le14(26+16\cdot521+4\cdot260)\).
The graph multiplier logs are
\(\partial_t\log r=(\partial_t\log j-v_t/v)/2\)
and \(\partial_t\log s_0=(\partial_t\log a)/2\).

In the [graph differential estimate](RES001_RTAU_LOCAL_ENERGY_AND_BACKGROUND_V1_REPORT_2026-11-29.md)
the two endpoint weights use the same positive coefficient variation.
The relative bound passes to the interpolation infimum and its
integral. Insert the \(V_t\) bound, the two multiplier log rates
and \(\sqrt{C/c}\le6\) in that estimate. This bounds the absolute
relative derivative at fixed physical fields by \(5\times10^8\).
For the isolated reciprocal evolution the instantaneous reciprocal
operator is skew in this graph metric, so the same constant bounds
its energy growth on a supplied actual background.

The coefficient differential also has an explicit bound for arbitrary
variations. Let \(d_1\) sum the \(H^1\) norms of the variations in
\(h,w,D\psi,\pi_\psi,\psi\). The same differentiation gives
\(\|\delta\log v\|_{H^1}\le3d_1,\ \|\delta V\|_{H^1}\le14d_1\),
\(\|\delta p\|_{H^1}\le53d_1\),
\(\|\delta F_{pp}\|_{H^1}\le162d_1\), and
\(\|\delta\log a\|_{H^1}\le166d_1\).
Inserting these and \(\|\delta\log j\|_{H^1}\le d_1\) gives
\(|D E_g[\delta]|\le10^4d_1 E_g\) with the physical fields held
fixed in this coefficient differential. This estimate is independent
of Fourier cutoff and can enter the mixed projection work once the
full tangent reconstruction maps are bounded.

The [specification](RES001_RTAU_RECIPROCAL_GRAPH_NUMERICAL_RATE_V1_SPEC_2026-12-01.md),
[calculation](../../../Analysis/MasterTests/outputs/rtau_reciprocal_graph_numerical_rate_v1_20261201/receipt.json)
and [separate cubic and graph audit](../../../Analysis/MasterTests/outputs/rtau_reciprocal_graph_numerical_rate_audit_v1_20261201/receipt.json)
give 5/5 and 5/5 checks with 1001 and 1003 pins.
Both replayed byte for byte. The audit verifies the third proper-rate
derivative of the norm-cubed force, the actual logarithmic weights and
the nonzero constant-potential energy in an exact Fourier fixture.

The full ordinary and mixed tangent metric, its moving maps and
coupled work, and higher finite-cutoff recovery still require
quantitative bounds for a time and a coupling error. Review DEFERRED,
physics_pass=false, gate_effect=NONE.
