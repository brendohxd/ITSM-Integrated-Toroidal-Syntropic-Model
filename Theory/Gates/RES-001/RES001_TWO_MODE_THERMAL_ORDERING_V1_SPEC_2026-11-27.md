# RES-001 two-mode thermal ordering benchmark V1

27 November 2026. A16.3/A14 reference calculation. Use a classical
two-mode fluctuation model on a periodic cube as a control for the
organizing-influence question. This is separate from the physical
R-tau/A09.2 action and the MAT-001 matching task.

## Fixed model

Retain only the standing phase modes cos(2*pi*x/L) and cos(2*pi*y/L).
Use angles q_1,q_2, angular velocities p_1,p_2 and unit moment of
inertia in control units. Let dq=p dt and

    dp=(-k*q-gamma*p+g*J*p) dt + sqrt(2 gamma diag(T_h,T_c)) dW,
    J=[[0,1],[-1,0]],   H=(p^T p+k q^T q)/2.

The two independent reservoirs are thermal Markov baths at fixed
positive temperatures, with k_B=1. Their maintained temperature
difference is the drive. The antisymmetric channel g is prescribed,
and the two-mode truncation and bath contacts select the axes. The
topology supplies periodic modes only. Parameters are k=4, gamma=1,
T_h=2 and T_c=1, with g=1 for the candidate. At t=0 initialize the
mechanical covariance to the two uncoupled thermal blocks. Hold all
parameters fixed from t=0; prepare rather than dynamically switch g.
Costs of preparing that covariance and of maintaining the external
baths are outside the modeled slice, while heat delivered to/removed
from each bath is accounted.

The phase observable is the Gaussian ensemble coherence between
(0,0,0) and (L/2,0,0). It is exp[-2 Var(q_1)] for this zero-mean
two-mode model. This definition is fixed before evaluation. It is a
phase observable rather than the system's statistical entropy.

## Controls and acceptance

1. Channel-off control g=0 at the same bath temperatures, damping
   and mechanical initial state. Equal-temperature control uses
   T_h=T_c=1, g=1 with its own uncoupled common-temperature covariance.
   No parameters are fitted to the output.
2. Matched ordinary gyroscopic oscillator control. Derive it
   independently in canonical variables from
   H_can=|Pi-A(q)|^2/2+k|q|^2/2, A(q)=-g*J*q/2, with damping and noise
   on mechanical velocities. Compare the transformed trajectories
   and entropy ledger at fixed observation times t=0,1,2,5,10.
   Interpret equality as ordinary reproducibility. The control is
   an oscillator analogue, not a microscopic superfluid model.
3. Derive exact stationarity and the first-law/sign identities.
   Heat J_i=gamma*(T_i-Var(p_i)) is positive into the modeled system.
   The prescribed channel does zero mechanical work on this interval
   because p dot J p=0. Track system energy, Gaussian system entropy
   changes, each reservoir heat and total entropy production. Prove
   the latter is nonnegative for the continuous Gaussian dynamics
   using the positive reservoir dissipative quadratic form. Reject
   flipped heat signs and a mismatch between damping and bath noise.
4. Compare transient covariance propagation by matrix exponential
   with an independent canonical covariance ODE. Compare stationary
   covariance with a separate Lyapunov solve. Agreement tolerance
   1e-9 in the registered control units. Preserve the contract,
   executables, new receipt and exact replay. Retain all original gate
   statuses.

Interpretation stops here. Ordering above the uncoupled baseline
with positive entropy production is an operational reference. The
ordinary control decides distinctiveness of this benchmark. A
microscopic ITSM exchange, full entropy current, physical acceleration,
matter residue and general finite-reservoir closure remain open.
Review DEFERRED; physics_pass=false; gate_effect=NONE.
