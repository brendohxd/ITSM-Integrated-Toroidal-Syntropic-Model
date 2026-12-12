# A04.3 quadrupole discrimination on a finite shell

12 December 2026. Use the matched static template from A04.2 with
a0=1 as a declared dimensionless input. On r in [1,4] the common
spherical source has g_N=1/r and positive background density. Add
a first-order l=2 source with r^2 times the dimensionless density
coefficient given by the preregistered bump. Compare the P0-B
static interpolation and the two-potential tracking values
lambda=1/2, 2, 8. No parameter is adjusted to the quadrupole.

For the spherical potential gradient g, the one-potential flux
has tangential derivative T=mu(g) and radial derivative
A=mu(g)+g mu'(g). The scalar-gradient map u=g-c*g_N, c=lambda/(1+lambda),
gives scalar coefficients T_s=cT/(1-cT), A_s=cA/(1-cA).
For each field, the differential equation for the potential coefficient p
is (r^2 A p')'-6 T p = r^2 times its rescaled source. The
Newton-like component has A=T=1. Each component of the two-potential
model receives c times the common source. Add their potentials before
taking the radial and angular force coefficients (-p',-p/r).
The scalar and Newton radial inverse derivatives combine to 1/A,
recovering the local monopole relation. The angular differential
equations nevertheless have distinct solutions.

| Comparison | Fixed potential radial | Fixed potential angular | Fixed flux radial | Fixed flux angular |
| --- | ---: | ---: | ---: | ---: |
| P0-B vs lambda=1/2 | 0.003388 | 0.0006774 | 0.001682 | 0.0009663 |
| lambda=1/2 vs 2 | 0.006426 | 0.001217 | 0.002982 | 0.001689 |
| lambda=2 vs 8 | 0.009069 | 0.001609 | 0.003715 | 0.002064 |

The table gives maxima of absolute differences of the two force
coefficients across the readout grid, per unit quadrupole amplitude.
The largest summed finest-grid cross-solver discrepancy is 1.413e-5.
Each listed difference is over 47 times its own summed discrepancy.
The adaptive BVP solution and 256/512/1024-cell conservative flux
solutions agree under refinement. These are numerical diagnostics,
not certified continuum error bounds. Dirichlet and radial-flux closures
are independent finite-shell conditions; neither is an exterior or
torus solution. The component coefficients are measured on separate
angular basis functions and are not local fractional force changes.

This establishes a first-order aspherical discriminator for the
static comparators in the tested domain. It does not select a physical
action or determine a0. To supply MAT-001 matching information,
a candidate still needs a constraint-consistent matter response on a
registered physical domain and an independently normalized nonlinear input.
The next useful comparison would derive a common physical boundary and
observation map before using the quadrupole on data.

[Contract](CONTRACT.md) · [Receipt](receipt.json) ·
[Spherical construction](../MAT001_A04_STATIC_EQUIVALENCE_V1_2026-12-12/REPORT.md).

Both solver checks and immutable replay cover the bounded fixture.
MAT-001 BLOCKED, K_Q NOT_DERIVED, V NOT_COMPUTED, review DEFERRED,
Rule9_cleared=false, physics_pass=false, gate_effect=NONE.
