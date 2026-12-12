# Evidence Watch virial balance and periodic R4C1 pressure

12 December 2026. Use a spatially flat prescribed FLRW chart with cosmic
time, no metric perturbations in the virial identity, and physical Cartesian
coordinates y=a(t)x. Let rho, j_i and S_ij be the orthonormal energy density,
momentum density and spatial stress. Define e=Q^0 and q_i=a Q^i, where
the coordinate divergence of the stress is Q. The covariant divergence
gives, in comoving coordinates,

    rho_dot+3H rho+H tr(S)+a^(-1) partial_i j_i=e
    j_i_dot+4H j_i+a^(-1) partial_k S_ki=q_i.

In physical coordinates the corresponding conservative fluxes are j+H y rho
and S_ki+H y_k j_i, respectively. The residual non-flux terms in the two
equations are H tr(S) and H j_i. For a region D with normal boundary
speed w_n, define M_ij=int_D y_j j_i and
I_ij=int_D y_i y_j rho. Reynolds transport gives

    dot M_ij = int_D S_ij + int_D y_j q_i
             - surf_D y_j [n_k S_ki + (H y.n-w_n) j_i],

    dot I_ij = 2H I_ij - H int_D y_i y_j tr(S)
             + M_ij+M_ji + int_D y_i y_j e
             - surf_D y_i y_j [j.n+(H y.n-w_n) rho].

The expansion contribution H M_ij from differentiating the moment's weight
cancels the non-flux damping term H M_ij in the momentum equation.
For fixed physical D take w_n=0; for a comoving D take w_n=H y.n.
These equations retain stress traction in both cases.

When the source and surface terms vanish, define J_ij as the moment of the
spacetime trace tr(S)-rho. Then
dot I_ij-H I_ij+H J_ij=M_ij+M_ji. Its derivative equals twice the
orthonormal stress integral, reproducing Avelino and Pinto Eq. 33.
Long-time inference about the stress average also requires boundedness
of the endpoint moment; the paper uses confinement, bounded energy and
the dominant energy condition in its prescribed-background setting.
This use gives no theorem for a full self-gravitating periodic solution.

## Entire periodic cell

Unweighted divergence fluxes cancel between opposite faces. The weight
y_j is not periodic. For homogeneous pressure p on a cube of physical
volume L^3, the two faces perpendicular to direction i give
surf y_i p n_i=p L^3 because their y_i weights differ by L.
That exactly balances the pressure volume integral with M_ii=0.
Periodic stress therefore does not imply zero mean pressure. No physical
edge of the torus is needed; the weighted term is from the coordinate cut.
The correct unweighted energy balance per comoving periodic cell is
dot E+3H a^3 pbar=a^3 ebar, with E=a^3 rhobar for unit coordinate volume.

## Registered B1 control

The full R4C1 variation gives component sources Q_mp,
-Q_mp+Q_syn, and -Q_syn for dust, plenum and reservoir. Their sum
vanishes, including energy and momentum components. The force and frame
terms use the existing conventions. On the homogeneous aligned B1 branch
the spatial currents vanish. Insert the action-derived stored stresses
including the displayed frame stress on the right-hand side for the
sector work checks. Summing and moving the constant aligned frame
normalization to the left of the FLRW equations yields

    ddot a/a = -(2 K_s - 2 U_total + rho_m)/(6 M_cos^2).

Here K_s is the sum of temporal kinetic terms and U_total includes the
condensate and reservoir potentials, portal and vacuum term; the registered
vacuum coefficient is zero. The exchange currents do not appear as a
separate additive pressure in that equation. They can change the fields
and hence K_s and U_total through evolution.

All 801 saved samples on [0,4] have zero spatial winding by construction.
The registered acceleration ranges from -0.13338665 to +0.33928122 in
the model units, with 173 positive samples. These counts are sampled
diagnostics, not certified transition times or a duration fraction.
The integrated periodic work residual is 6.14e-10 for the total and
below 4.67e-10 for each sector. The receipt includes the independent
covariant divergence calculation and moving-cube checks.

This rejects applying the localized stress cancellation to the whole
torus and identifies the terms behind acceleration on this bounded
B1 control. It leaves open sustained acceleration on a physically
admitted branch, perturbation backreaction, and the winding/inhomogeneous
stress problem. No inference about the actual origin of dark energy
follows from this control.

[Receipt](receipt.json) · [Inputs](inputs.json) ·
[Action-derived B1 owner](../RES001_R4C1_INTERACTING_BACKGROUND_REPORT_2026-09-25.md) ·
[Relativistic tensor virial theorem](https://arxiv.org/pdf/2612.04127#page=4).

Review DEFERRED, Rule9_cleared=false, physics_pass=false, gate_effect=NONE.
