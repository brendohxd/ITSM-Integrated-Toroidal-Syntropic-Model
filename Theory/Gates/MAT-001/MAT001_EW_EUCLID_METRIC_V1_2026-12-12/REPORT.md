# Euclid metric and shear admissibility checkpoint

12 December 2026. The unchanged P0-B parent has minimally coupled
matter, a condensate foliation and the lapse-gradient operator J(Y).
Use the aligned, shift-free, local static weak-field reduction, in units
c=1, with lapse exp(Phi), spatial metric exp(-2 Psi) delta_ij and
Y=|grad Phi|^2 at leading order. Phi is the force potential. Expanding
the ADM spatial curvature and integrating its total derivative gives the
static reduced gravitational density divided by M_P^2,

    |grad Psi|^2 - 2 grad Phi . grad Psi - J(Y).

The source density contributes -rho_b Phi. The J contribution to spatial
stress is of gradient-squared order in the weak fields; the lapse
divergence of J_Y grad Phi is retained. Condensate response, shift,
background and higher weak-order stresses must be controlled before
using this reduction on a physical domain. The spatial trace gives
Delta(Psi-Phi)=0; regular and decaying homogeneous slip gives Psi=Phi
on the isolated conditional problem. The lapse gives
div[(1+J_Y) grad Phi]=rho_b/(2 M_P^2) in that approximation.
In the J_Y->0 limit this is the Newtonian Poisson equation. Weyl
lensing uses Phi+Psi=2 Phi under these assumptions.

## Same-action domain obstruction at the registered event

The exact parent control has finite condensate amplitude. Its radial
elimination requires k^2 << M_rho^2 and the local Poisson reduction
requires m_K^2/(lambda_stat k^2) << 1, where lambda_stat is the weaker
static ellipticity eigenvalue. At the original radial-balance event
rho=M_P=1 and mu^2=101/80, M_rho^2=11/20 and m_K^2=707/110.
For P0-B the radial and tangential ellipticities at every positive
gradient are below one. Even the weakest strict inequalities
m_K^2/lambda_stat<k^2<M_rho^2 therefore have no common k:
m_K^2/(lambda_stat M_rho^2) is at least 1414/121 (about 11.69).
This is a scoped negative decision for the registered parameter point.
It does not classify other backgrounds or establish a global theory
exclusion. The exact evolving FRW pressure-probe response remains a
different, bounded result.

## Conditional projection control

On the previous isolated Plummer comparator, align the real m=2
quadrupole in the sky plane and project its potential as
P(R)=int_0^infinity dz p(sqrt(R^2+z^2)) R^2/(R^2+z^2).
The polar shear coefficients are
(P'/R-4P/R^2-P'')/2 for tangential cos(2 theta) and
2(P'/R-P/R^2) for cross sin(2 theta). Cartesian potential Hessians
give the same shear convention. Report dimensionless monopole and
unit-amplitude quadrupole with distance normalization factored out.
For a common physical length r0 and potential unit Phi0, multiply
by 4 D_L (D_LS/D_S) Phi0/(c^2 r0), and multiply the quadrupole
by the source amplitude. This uses the existing isolated,
leading weak and thin lens approximations.

| R | Tangential monopole | Tangential cos2 | Cross sin2 |
| ---: | ---: | ---: | ---: |
| 0.5 | 0.375947 | 0.504456 | -0.370598 |
| 1 | 0.511772 | 0.072912 | 0.206241 |
| 2 | 0.395746 | 0.141161 | 0.154141 |
| 4 | 0.213041 | 0.016156 | 0.018112 |

The independent Cartesian check differs by at most 4.79e-7.
The line cutoff doubling changes the quadrupole coefficients by
less than 8.65e-7. The isotropic projection uses convergent radial
derivatives and recovers the GR Plummer shear R^2/(1+R^2)^2
in these units. Both receipts replayed byte for byte. These checks
validate the conditional lens mapping and normalization, not the
asymptotic domain on an observed galaxy.

Euclid reports tangential and cross anisotropic estimators and fits
an elliptical NFW interpretation. A physical window or a solution
retaining the dynamical condensate is required before propagating
this model into Euclid's measured statistics. Source geometry,
alignment, lens selection, redshift, covariance and shear
calibration are also required. No Euclid fit or f_h inference was run.

[Euclid methods](https://arxiv.org/html/2612.06413v1#S2) ·
[Quadrupole and locality receipt](receipt.json) · [Joint shear receipt](shear_receipt.json).
UVIR-003 IN_PROGRESS, MAT-001 BLOCKED, review DEFERRED,
Rule9_cleared=false, physics_pass=false, gate_effect=NONE.
