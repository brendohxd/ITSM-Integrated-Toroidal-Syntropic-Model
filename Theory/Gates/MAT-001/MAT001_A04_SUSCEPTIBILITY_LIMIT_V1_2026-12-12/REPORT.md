# A04.6 static auxiliary matching and the critical limit

12 December 2026. Extend the earlier PKM1 affine-in-Y obstruction.
The question is whether the positive deep-branch static energy
F(Y)=Y+J(Y) with leading term 2 Y^(3/2)/(3 a0) can emerge from passive
local relaxation in the specified metric normalization.

Let E(Y,z) be the static energy before relaxation, and z0 the reference
minimizer at Y=0. Assume E(Y,z0)=E(0,z0)+L Y+O(Y^2), the competing
relaxed minimum is within a domain where holding z=z0 is admissible,
and compare after subtracting the same constant and linear term.
The variational inequality is

    min_z E(Y,z) - E(0,z0) - L Y <= O(Y^2).

Dividing by Y^(3/2) for Y>0 excludes a strictly positive limiting
coefficient. This argument does not require affine dependence or a
gapped auxiliary. It does require the fixed reference state to remain
admissible with the stated energy expansion and tangent. If a local
branch converges to z0, local minimizing comparison must actually
include z0 for the bound to apply. The result does not cover saddle
elimination, moving constraint domains, nonanalytic fixed-state energy,
or dynamical and nonlocal matching.

As a sign control, the analytic critical potential
b z^6/6-h Y z^2/2, with h,b positive, gives a stable nonzero
stationary branch. Its relaxed correction is
-h^(3/2) Y^(3/2)/(3 sqrt(b)), with the opposite sign from P0-B.

The older engineered positive representation uses
Y^2/(2 a0^2 z)+a0^2 z^3/6. The frozen reference z=0 is singular for Y>0,
so the comparison bound does not apply. Smooth the denominator to
z+epsilon with epsilon>0 and keep z>=0 and the original cubic. The
unique interior solution for Y>0 obeys

    z(z+epsilon)=Y/a0^2,  F_Y=z.

The smoothed model has F_Y proportional to Y at fixed epsilon near zero.
The radial static flux is then proportional to g^3 rather than g^2
for g=sqrt(Y), so the deep spherical law has cube-root scaling rather
than square-root scaling on this diagnostic branch. Taking epsilon to
zero first restores the target. The low-gradient limits do not commute.
The relative ratio to the singular susceptibility is sqrt(z/(z+epsilon)).
For 1% agreement or better, g/(a0 epsilon) must be at least
9900/199, about 49.75. Smoothing also leaves the auxiliary stiffness
zero at Y=0. The calculation determines neither epsilon nor a0.

This rules out one wider class of static microscopic routes and identifies
the precise gap in the existing engineered representation. Advance a
candidate only when it provides an independently justified nonanalytic
fixed-state response, a constraint eliminating the fixed trial state, or
a controlled dynamical mechanism with a calculated coefficient. No
all-action exclusion, regulator adoption or physical cutoff follows.

All 12 symbolic controls passed and replayed byte for byte.
MAT-001 BLOCKED, K_Q NOT_DERIVED, V NOT_COMPUTED, review DEFERRED,
Rule9_cleared=false, physics_pass=false, gate_effect=NONE.

[Receipt](receipt.json) · [Input hashes](inputs.json).
