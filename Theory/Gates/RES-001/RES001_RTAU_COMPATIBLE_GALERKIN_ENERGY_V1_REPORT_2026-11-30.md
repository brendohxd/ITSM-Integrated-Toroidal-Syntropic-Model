# A09.2 compatible Galerkin trial spaces and mixed tangent energy

30 November 2026. The full original residual map of the projected planar
tangent has rank four at the exact prepared root when the inherited
finite canonical data are included. The two transverse momentum mean
rows vanish identically. Four explicit smooth probes fix an invertible
complement on the full chart, independent of the unresolved rank of
the earlier density-only even block.

On a supplied smooth compatible background in the same inverse and
energy neighborhoods, this gives finite moving trial spaces exactly
in the linear constraint kernel. Testing in the mixed energy metric
keeps the reciprocal cancellation and yields a bound independent of
trial-space dimension. A nonlinear background approximation and
positive physical interval remain open. R-tau remains unadopted.
Review deferred, physics_pass=false, gate_effect=NONE.

## Four pivots from the exact prepared slice

Use the [projected residual owner](RES001_RTAU_PROJECTED_JOINT_SOLVE_V1_REPORT_2026-11-25.md)
with \(R=(R_{\rm aux},R_{m,x},R_{m,y},R_{m,z},R_I,R_Q)\), including
the off-auxiliary correction of the actual \(I\) row. Work in the
fixed adapted spatial coordinate \(x\) with \(dx=J(z)dz\);
\(z\) is the original coordinate of the smooth exact prepared root.
Canonical momenta are coordinate densities. Write \(D=\partial_x\)
in this chart and use normalized periodic averages. The two
transverse momentum rows vanish because the corresponding
generators contain only spatial derivatives and the planar fields
have \(\partial_x^{\rm transverse}q=0\). The local momentum
formula is \(C_i=D(B_i^\mathsf T\pi)-\delta_{iz}\,\pi\cdot Dq\).
The means in question are those of the original integrand before
any extension. Thus their exact vanishing gives two zero rows on
the projected planar chart. It does not erase either local
constraint.

Build probes with \(\delta q_o=\chi=0\) and the prescribed clock
mean zero. Unless stated otherwise set \(\zeta=\xi=0\). To specify
the scalar free momenta below, reconstruct the eliminated mixed
and longitudinal metric momenta by the original normalized
projected primitive. Use its inherited longitudinal defect
profile on an off-range column. The independent eliminated means
are carried as the values of these smooth reconstructions.
Determine the source-coordinate density by the normalized
other-action variation at this prescribed state, with the known
off-auxiliary dictionary. Since the projected trace/clock inverse
is unique, these are actual source-chart vectors returning the
prescribed states. In particular the finite mean choices are part
of the augmented chart, as in the mixed energy setup.

1. For the auxiliary row, choose \(\zeta=1/v\) and zero canonical
   variations. The measure-multiplied auxiliary source is the
   constant one, so its mean-free projection is zero and \(\chi=0\).
   This gives \(R_{\rm aux}=1\), with no longitudinal or phase row.
   The original off-auxiliary clock-charge entry is retained.
2. For the longitudinal row, choose \(\delta\pi_r=-\sin(3z(x))\)
   in the free reservoir momentum slot. The mixed/longitudinal
   metric slots of \(q_o\) are spatially constant in this adapted
   chart, so the reconstructed eliminated momenta do not change
   the longitudinal integrand. Since
   \(r=1+\cos(3z)/23000\), the pivot is exactly
   \[
     R_{m,z}=\langle\delta\pi_r Dr\rangle_x
            =\langle-\sin(3z)\partial_z r\rangle_z=3/46000 .
   \]
   The Jacobian cancels between the derivative and measure.
   The \(I\) entry need not vanish. The phase entry is zero.
3. For the clock charge choose \(\delta\pi_r=1\). The longitudinal
   source \(Dr\) has zero mean. Its integrated current is
   \(\delta c_z=r-\langle r\rangle_x\) with the eliminated
   momentum normalized accordingly. On this prepared diagonal
   adapted metric the additional momentum is
   \(\delta\pi_{zz}=\delta c_z/(2h_{zz})\).
   For the physical clock charge the
   [canonical identity](RES001_R4C1_RTAU_SYMPLECTIC_CHARGE_FRAME_V1_REPORT_2026-11-01.md)
   gives \(I=\langle\mathscr L-\pi\cdot U\rangle\). At fixed \(q,Z\)
   the Legendre variation is \(-\langle U\cdot\delta\pi\rangle\).
   Thus
   \[
     R_I=-\left\langle U_r+
           \frac{U_{zz}}{2h_{zz}}(r-\langle r\rangle_x)\right\rangle_x .
   \]
   The material rate \(U_r=r_t-S^z\partial_z r\) exceeds
   \(1/4-1/61000-3/2300000\) up to the stated non-strict input
   bounds. The original-coordinate ratio of material metric rate
   to twice the metric is \(H_*+\lambda_t^{\rm prof}
   -S^z\partial_z\lambda-\partial_z S^z\) in that slot.
   It is a tensor ratio preserved by the fixed adapted chart.
   The exact root correction and frozen Fourier coefficients
   give \(|\partial_z S^z|<0.01\) and \(|H_*|<1\).
   With \(|r-\langle r\rangle_x|\le2/23000\) the resulting
   clock pivot satisfies \(R_I<-0.249\). The phase row is zero.
4. For the phase charge choose \(\delta\pi_{v_c}=1\) in the
   imaginary condensate slot. Its phase pivot is
   \(R_Q=\langle u\rangle_x\ge1-1/17000>0.9999\).
   Its longitudinal and clock entries may mix with earlier columns.

The auxiliary, longitudinal, clock and phase pivots have nonzero
product in the resulting \(4\times4\) determinant. This is a
full-chart statement. It leaves the previous density-only even
rank question in its own scope. It supplies a lower rank bound
using the precise original charge rather than an integral of
the corrected density coordinate.

## Finite trial spaces in the original compatible kernel

Let \(\ell_t\) be the four independent original residuals on the
ambient projected tangent source space with the finite canonical
partners included. Let \(D_0:\mathbb R^4\to\mathcal X_{\rm src}\)
inject the four fixed smooth columns at the prepared event.
The ambient space can use the raw \(L^2_o\oplus H^1_f\)
source coordinates and the finite partners. Retain the
transported measure and reconstruction specified by the
[moving inverse](RES001_RTAU_MOVING_POTENTIAL_INVERSE_V1_REPORT_2026-11-30.md).
On a supplied smooth compatible background, those maps and the
residual functionals are continuous in the corresponding operator
norms, by fixed-space inverse continuity and the smooth coefficients.
On a neighborhood where \(\ell_tD_0\) stays invertible define
\[
 P_t=I-D_0(\ell_tD_0)^{-1}\ell_t.
\]
It has image the original residual kernel and the same fixed
complement \(\operatorname{im}D_0\). The two transverse rows
remain identities on the planar system. The exact relations
\(P_0P_t=P_0,\ P_tP_0=P_t\) identify the two kernels with
bounded inverse. The rate obeys
\(\ell_t\dot P_t=-\dot\ell_t P_t\).
The projection is used here to choose a trial basis and charts.
It does not reset a physical time evolution after a step.

Start with the raw smooth trigonometric vectors including their
finite partners, satisfying the already built-in free-gradient
mean convention. The free scalar gradient coordinates can be
generated from smooth periodic free configurations. Include all
retained zero modes. Apply \(P_0\) to these trial spaces, then
use \(P_t|_{\ker\ell_0}\) to transport them. They are dense in
the original tangent kernel as trial order increases because
of density of the original smooth data and boundedness of
\(P_t\). On a smooth supplied background the basis and its
actual time derivative are available from the projected
reconstruction and finite pivot system. Smooth input lifts are
smooth spatial fields by the original elliptic and periodic
primitive equations. Send these compatible trial vectors through
the *whole* mixed-energy change of variables, including the
clock-lift inverse domain, both periodic changes and the finite
global partners. Denote the resulting moving finite spaces by
\(\mathcal V_n(t)\). Their dimensions are constant by the two
bounded isomorphisms. No pure auxiliary or charge-violating zero
mode is introduced by omitting a row.

## Energy-compatible compression of the full tangent

Let \(\mathfrak a_t\) be the positive Hermitian energy pairing
on the transformed mixed space, with the finite partner norm
included. Its infinite-dimensional part is the
[actual full mixed energy](RES001_RTAU_FULL_MIXED_TANGENT_V1_REPORT_2026-11-30.md).
Finite canonical means have bounded linear rates from the actual
Euler, gauge and kinematic rows. Prescribed harmonic rates
can enter as forcing. Write \(\mathcal G_t\) for the full
transformed tangent generator with these finite rates. For
smooth compatible trial vectors the owner gives
\[
 2\operatorname{Re}\mathfrak a_t(v,\mathcal G_tv)
      +\dot{\mathfrak a}_t(v,v)\le C\mathfrak a_t(v,v).
\]
Its reciprocal fast part is skew in the graph pairing. The
ordinary Ward and fast-advection form estimates keep the same
coefficients and the bounded full remainders.

Define the finite tangent equations by requiring
\(v_n(t)\in\mathcal V_n(t)\) and
\[
 \mathfrak a_t(w,\partial_t v_n-\mathcal G_t v_n-f)
    =0 \quad (w\in\mathcal V_n(t)).
\]
For a moving basis \(e_j(t)\), the equation for the coefficients
has the positive mass matrix \(\mathfrak a_t(e_i,e_j)\), with
the term \(\mathfrak a_t(e_i,\partial_t e_j)\) kept on the
time-derivative side. It gives a linear finite ODE on the
supplied smooth compatible interval. The initial datum can be
approximated in the reference kernel with convergence in the
energy norm. Neither the original fixed-charge means nor the
two weighted graph kernels are replaced by zero-mean conditions.

Testing with \(w=v_n\) directly gives
\[
 \frac{d}{dt}\mathfrak a_t(v_n,v_n)
 \le C\mathfrak a_t(v_n,v_n)
     +2\sqrt{\mathfrak a_t(v_n,v_n)}
                  \sqrt{\mathfrak a_t(f,f)}.
\]
The bound has no dependence on trial dimension. The moving
basis term is included in \(\partial_t v_n\), and the form
derivative accounts for the actual changing energy metric.
This proof keeps the reciprocal cancellation inside the
Galerkin test and avoids estimating every omitted fast
spectral edge as external \(H^1\) forcing. The estimate concerns
tangent evolution on an already supplied background.
It does not apply automatically to the nonlinear canonical
Fourier ODE from the Ward-defect calculation.

## Verification and next dependency

The [frozen contract](RES001_RTAU_COMPATIBLE_GALERKIN_ENERGY_V1_SPEC_2026-11-30.md),
[prepared pivot and algebra receipt](../../../Analysis/MasterTests/outputs/rtau_compatible_galerkin_energy_v1_20261130/receipt.json)
and [independent moving-basis control](../../../Analysis/MasterTests/outputs/rtau_compatible_galerkin_energy_audit_v1_20261130/receipt.json)
passed 6/6 and 5/5 with 867 and 869 pins and replayed byte for
byte. The independent control has a changing residual kernel,
a changing energy metric, nonzero compatible finite data and
an arbitrary skew principal amplitude. It detects freezing
the basis. The dimension-independent estimate follows from the
analytic energy test above.

Next use the actual rank witness to test a nonlinear projected
constraint chart and a consistent approximation in it. The
deciding step is a cutoff-independent bound on the background
and its differentiated approximation, including any projection
or equation defects. The present tangent construction does not
supply that bound, nonlinear existence or physical interval
residence.
