# RES-001 two-mode thermal ordering benchmark

27 November 2026. A16.3/A14 reference calculation COMPLETE_SCOPED.
One driven phase mode becomes more coherent and loses marginal entropy
while the total entropy production is positive. A matched ordinary
gyroscopic oscillator reproduces the whole effect. This benchmark
provides an operational control for the organizing-influence question.
Microscopic ITSM exchange, matter matching and the canonical
thermodynamic gate stay OPEN. Review DEFERRED; Rule9_cleared=false;
physics_pass=false; gate_effect=NONE.

## What is held fixed

In the [frozen specification](RES001_TWO_MODE_THERMAL_ORDERING_V1_SPEC_2026-11-27.md),
two real standing phase modes on a periodic cube have equal stiffness k
and unit moment of inertia in the control units. Each mode has a
separate Markov heat bath at fixed temperature. The drive is the
maintained temperature difference. A prescribed gyroscopic term g J p
mixes the two velocities. Its instantaneous mechanical work is zero
because p dot J p=0. The observation starts with a specified mechanical
covariance at fixed g. Preparing that covariance or maintaining the
external bath temperatures can have costs outside the observation.
The heat exchanged with each bath during the observation is included.

Use phase difference at the specified separation as the order
observable: Delta phi = 2 q_1 (up to an irrelevant overall sign).
The expectation of exp(i Delta phi) for this zero-mean Gaussian
model is exp[-2 Var(q_1)]. The finite-mode truncation and bath contacts
select the axes. Neither the drive nor g is supplied by T^3.

With physical dimensions restored, q is an angle, p has units of
inverse time, k has units of inverse time squared, and gamma and g have
units of inverse time. If the mode inertia is I, the model T_i stands
for k_B T_phys,i/I. Energies and heat rates scale with I, and the
entropy ledger is in units of k_B. No physical temperature, rate or
stiffness is assigned to the ITSM condensate.

## Exact response and heat balance

In coordinate order (q_1,q_2,p_1,p_2), the covariance satisfies
Cdot = A C + C A^T + D. The deterministic energy H has derivative
-gamma p dot p. For a nonzero eigenvector of A, equality in the
corresponding Hermitian energy identity would require its momentum
parts to vanish. The stiffness row then forces its configurations
to vanish when k>0. Hence all eigenvalues have strictly negative
real parts for k,gamma>0. The stationary covariance is unique.

The stationary mixed q,p block vanishes, and the q covariance is P/k
with

    P_11 = T_h - g^2 (T_h-T_c)/(2(gamma^2+g^2))
    P_22 = T_c + g^2 (T_h-T_c)/(2(gamma^2+g^2))
    P_12 = -g gamma (T_h-T_c)/(2(gamma^2+g^2)).

Heat J_i is positive into the modes. Ito's energy identity gives
J_i=gamma(T_i-P_ii), d<E>/dt=J_h+J_c. Gyroscopic mixing transfers
energy between the modes without generating it. At stationarity
J_c=-J_h and total entropy production is

    sigma = J_h (1/T_c-1/T_h)
          = gamma g^2 (T_h-T_c)^2/[2(gamma^2+g^2)T_h T_c].

The fixed parameters give the following.

| Control | Stationary phase coherence | Hot-bath heat into modes | Total entropy production rate |
|---|---:|---:|---:|
| Driven, channel on | 0.416862 | 0.25 | 0.125 |
| Same bath temperatures, channel off | 0.367879 | 0 | 0 |
| Equal cold-bath temperature, channel on | 0.606531 | 0 | 0 |

For transients the Gaussian system entropy change is one half the
log covariance determinant ratio. Add the bath entropy change
-sum_i Q_i/T_i using cumulative heats Q_i. The dissipative probability
current in p_i is -gamma[p_i rho+T_i partial_(p_i)rho]. The Hamiltonian
and gyroscopic terms have zero phase-space divergence. Integrating
the entropy balance by parts gives

    sigma(t) = sum_i (gamma/T_i) integral rho
                 [p_i + T_i partial_(p_i) log rho]^2 >= 0.

For the Gaussian state this square reduces to
gamma[P_ii-2T_i+T_i^2(C^-1)_(p_i,p_i)]/T_i per bath.
The square proves the ensemble sign in continuous time under the
declared assumptions. The sampled heat, entropy and covariance
ledgers are independent numerical consistency controls. A reversed
bath heat sign and a noise/damping mismatch are both rejected.
The heat and ensemble-entropy conventions follow
[Sekimoto](https://academic.oup.com/ptps/article/doi/10.1143/PTPS.130.17/1842313)
and [Seifert](https://arxiv.org/abs/cond-mat/0503686).

## Subsystems and correlations

At stationarity the hot-contact mode has P_11=7/4 rather than its
initial value 2. Its marginal entropy change is log(7/8)=-0.133531.
The other marginal entropy increases by log(5/4)=0.223144. The
correlation between the modes builds mutual information
log(35/34)=0.028988. Subtracting that correlation gain from the sum
of marginal entropy changes gives the joint system change
log(17/16)=0.060625. The continuously driven baths add positive
entropy production even after the mode covariance becomes stationary.
This shows explicitly how local ordering, correlation growth, joint
entropy and bath production can point in different directions.

## Distinctiveness test and scope

Derive an ordinary canonical system with vector potential
A(q)=-g J q/2 and Hamiltonian |Pi-A(q)|^2/2+k|q|^2/2. Put the
same thermal damping and noise on the mechanical velocity
p=Pi-A(q). This recovers the same drift and diffusion exactly.
The independent canonical covariance ODE reproduces the same
phase coherence, heat and entropy ledger through the registered
time t=10. The observed ordering is ordinary thermal transport with
reversible gyroscopic mixing in this model. This is a reference
against which a specified ITSM organizing interaction can be tested.

The [founding motivation](../../Core/ITSM_FOUNDING_SYNTROPY_MOTIVATION_2026-11-05.md)
asks a broader physical question. The existing
[finite-history calculation](RES001_A16_VOLTERRA_EVOLUTION_V2_REPORT_2026-11-19.md)
has a different action and setting. Nothing in this benchmark gives
its eliminated variables a thermal bath interpretation. For a
distinct prediction, identify a matter/plenum or plenum/reservoir
exchange operator and a physical state or drive independently.
Compare its predicted response against the matched ordinary control at
fixed drive and initial data. The finite-reservoir entropy and
backreaction problem remains open.

## Evidence

- [Benchmark executable](../../../Analysis/MasterTests/res001_two_mode_thermal_ordering_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/res001_two_mode_thermal_ordering_v1_20261127/receipt.json),
  26/26 checks and byte-identical replay.
- [Separate exact steady-state and entropy audit](../../../Analysis/MasterTests/audit_res001_two_mode_thermal_ordering_v1.py)
  and [receipt](../../../Analysis/MasterTests/outputs/res001_two_mode_thermal_ordering_audit_v1_20261127/receipt.json),
  9/9 checks and byte-identical replay. Both preserve the pinned source
  and sidecar bytes and timestamps.
