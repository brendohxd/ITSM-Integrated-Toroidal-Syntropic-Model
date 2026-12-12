# A04.1 conserved dust metric sourcing on PKM1-P0-B

12 December 2026. High-priority MAT-001 calculation on the unchanged
PKM1-P0-B comparator. Reuse the corrected V3 finite-q source gates,
the registered expanding FRW solution and the M4 pole/domain report.
The external source is a nonzero periodic mode of comoving dust,
with energy amplitude E proportional to a^-3 and zero momentum and
stress. Both linear Ward rows are satisfied on the unperturbed
background. The zero mode uses a different constraint block and is outside
this test.

## Event calculation

Write M=M_P^2 and x=(R, delta_rho). The corrected lapse/shear block has
determinant -4 M^2 H^2. A dust source supplies the constraint right-hand
term (-E,0). In the reduced action its velocity and field source rows
are (-E/H,0) and (0,-rho_dot E/(2 M H)). Differentiate before imposing
rho_dot=0 and V_rho=rho mu^2. From E_dot=-3 H E and the FRW Raychaudhuri
equation, the full Euler source at this event is
(E rho^2 mu^2/(2 M H^2),0), which is nonzero. The dust-dust contact in
the reduced action vanishes, while the metric reconstruction has a direct
E-dependent term. These are distinct operations.

The exact event Euler equations and corrected shift reconstruction give

    Phi = Psi = -E/(2 M q^2)
                -rho mu^2 delta_rho/(M q^2)
                +(2 M q^2+rho^2 mu^2) R_dot/(2 H M q^2).

The instantaneous balance sets x_dot=x_ddot=0 in this declared parent
chart, retaining D_dot+3 H D-F in the field equation. Its determinant
is rho^2 mu^2 q^2 (V_rhorho-mu^2+q^2)/H^2. Off this degeneracy locus
the unique balance is R=E/(2 M q^2), delta_rho=0. Both metric potentials
are exactly the Newtonian kernel -E/(2 M q^2) at every such nonzero q.
The hypothesis of an extra instantaneous force in this balance is rejected.
This is a statement about a local prepared jet at one event. Background
evolution and other mode preparations keep a physical frequency-zero
pole and long-time response open.

## Evolving check

For the distinct preparation x=x_dot=0 at the registered initial event,
the exact initial derivative of Psi-Psi_N is
E rho^2 mu^2/(4 H M^2 q^2). For positive E the correction starts positive,
reducing the magnitude of the negative potential in this preparation.
Its fractional rate relative to Psi_N is -rho^2 mu^2/(2 H M).
Canonical and Euler integrations of the same short-time external-source
problem agree at k=1 and 4 on [0,0.05]. The initial canonical momentum
includes the nonzero source shift associated with zero physical velocity.

| Comoving mode | Fractional difference from direct Newtonian potential at t=0.05 | Max canonical/Euler potential difference | Max absolute slip |
| ---: | ---: | ---: | ---: |
| 1 | -0.04560330962 | 1.81e-13 | 6.11e-16 |
| 4 | -0.04559959682 | 1.67e-13 | 4.86e-17 |

These are linear response diagnostics for an externally prescribed,
conserved dust source on the specified background. The result supplies a
metric response to ordinary matter in this model and preparation. A
controlled pole, matter residue and predictive nonlinear force law still
require separate evidence. The earlier slow-frequency hierarchy obstruction
still applies to inferring the physical residue from a frozen kernel.

## Nonlinear matching decision

For the exact declared P0-B function J_B, expand one-sided in u=sqrt(Y).

    J_B = -u^2 + 2 u^3/(3 a0) + O(u^4/a0^2).

The acceleration u and a0 have the same dimensions; J_B has dimensions
of acceleration squared. The coefficient 2/(3 a0) has inverse acceleration
dimension. Since the FLRW background has a_mu=0, u starts at perturbative
first order. Changing a0 therefore leaves this background and its
quadratic action unchanged while changing the first nonlinear coefficient.
No linear matter-source calculation on this background can identify a0.
A nonlinear matching input must select it, or a separately approved parent
must tie it to independently fixed quantities. The coefficient in this
Taylor series supplies no ITSM projection-factor claim.

V1 failed receipt serialization. V2 preserves rejection of the extra
instantaneous-force hypothesis. V3 records the rejection as an outcome and
checks the exact cancellation and initial evolving response. It passes
18 symbolic checks. The separate canonical/Euler evolution passes four
checks per mode. Both receipts replay byte for byte.

Next A04 decision. Seek a concrete identifying input or compare permitted
candidate couplings at the operator level. Retain the same-action M4
physical-domain/residue question if a new window or preparation capable
of testing it is supplied. Additional linear fits of this background
cannot determine the nonlinear coefficient.

[Symbolic receipt](receipt_v3.json) · [Evolution receipt](evolution_receipt.json) ·
[Symbolic input hashes](inputs_v3.json) · [Evolution input hashes](evolution_inputs.json) ·
[Inherited pole/domain report](../MAT001_M4_P0B_POLE_DOMAIN_V1_REPORT_2026-11-05.md).

MAT-001 BLOCKED, K_Q NOT_DERIVED, V NOT_COMPUTED, review DEFERRED,
Rule9_cleared=false, physics_pass=false, gate_effect=NONE.
