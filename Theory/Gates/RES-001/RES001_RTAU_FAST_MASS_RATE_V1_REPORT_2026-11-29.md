# R-tau raw force-mass rate on the prepared enclosure

29 November 2026. A09.2 component. R-tau remains unadopted. The
[contract](RES001_RTAU_FAST_MASS_RATE_V1_SPEC_2026-11-29.md) advances the
[frozen force energy](RES001_RTAU_FROZEN_FAST_GRAPH_ENERGY_V1_REPORT_2026-11-28.md)
by deriving the canonical momentum sensitivity of its inverse mass.
The raw coefficient of \(D^2Z\) in the mass rate is strictly negative on
6 of the 16 prepared cells. The other 10 enclosures contain zero.

## Actual force Legendre chain

At fixed metric, frame, lapse and clock gradient, take the proper clock
rate \(p=w/N\), with \(w\) the Lie-subtracted coordinate clock rate. For
the rest-gradient vector \(G\) of the
[material domain](RES001_RTAU_MATERIAL_SHIFT_DOMAIN_V1_REPORT_2026-11-28.md),
put \(Y=h(G,G)>0\), \(J=h(V,G)\), \(c=h(V,V)\). Then
\(\partial_p G=V\), \(Y_p=2J\), \(J_p=c\). The force density is
\(Nv F\), with \(F=K_Q(\gamma p+V^z D\psi)^2/2-A_{\rm force}Y^{3/2}\).
Therefore its canonical momentum is \(\Pi_\psi=v F_p\),
the temporal mass is \(m=(v/N)F_{pp}>0\), and \(a_\phi=1/m\) obeys

\[
 F_{ppp}=-3A_{\rm force}\frac{J(3cY-J^2)}{Y^{3/2}},\qquad
 \partial_{\Pi_\psi}a_\phi
 =-\frac{v F_{ppp}}{N^2m^3} .
\]

The quadratic \(K_Q\) part drops out of the third derivative and remains
in \(m\). Cauchy–Schwarz gives \(J^2\le cY\), so a nonzero \(J\) on
this branch gives a nonzero susceptibility when the force coefficient is
nonzero. In the raw mass chain the momentum rate includes
\(D(v\kappa D(bNZ))\). The coefficient multiplying \(D^2Z\) from this term is

\[
 \mathcal C=(\partial_{\Pi_\psi}a_\phi)bNv\kappa .
\]

Cell 2, for example, gives
\(\mathcal C\in[-4.893\times10^{-15},-1.84\times10^{-16}]\) in the
registered coordinates. Retaining the small coefficient matters because
the derivative order is independent of the prefactor.

## Sobolev consequence and scope

On a smooth prepared patch where \(\mathcal C\) has a strict bound
away from zero, take a smooth cutoff \(\chi\) supported inside that patch
and \(Z_n=v^{-1}D(\chi\sin(nz))/n^2\). This keeps
\(\langle v Z_n\rangle=0\) and gives uniformly bounded \(H^1\) inputs.
The leading derivative is
\(D^2Z_n=-n(\chi/v)\cos(nz)+O_{L^2}(1)\). Since the squared norm of
\(\mathcal C(\chi/v)\cos(nz)\) tends to half that of \(\mathcal C\chi/v\),
the \(L^2\) norm of the raw second-derivative contribution grows linearly.
The independent Fourier control confirms the derivative-order difference.
This force-only sequence tests the raw operator. No full constraint-
compatible sequence is asserted. A bound on the moving graph energy
must use the lower and mixed rows and differentiated constraints,
or an energy estimate that uses weaker regularity for the mass rate.

## Verification

V1's direct interval evaluation of \(Y\) was too broad to certify
positivity in one or more cells. V2 intersected the direct enclosure with
the positive-metric comparison. V3 uses outward interval arithmetic
throughout the metric lower-bound calculation and reproduces the same
displayed enclosures. The earlier versions and V2 receipt are preserved.
V3 and the separate audit pass 5/5 and 7/7.

The actual reconstructed coefficient and moving norm estimates remain
open. Review DEFERRED. physics_pass=false. gate_effect=NONE.

- [Calculation receipt](../../../Analysis/MasterTests/outputs/rtau_fast_mass_rate_v3_20261129/receipt.json)
- [Separate audit receipt](../../../Analysis/MasterTests/outputs/rtau_fast_mass_rate_audit_v1_20261129/receipt.json)
