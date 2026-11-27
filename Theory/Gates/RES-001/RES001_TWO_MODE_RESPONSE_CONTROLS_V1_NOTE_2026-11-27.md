# A16.3/A14 · Ordinary two-mode response controls

27 November 2026. Analytic follow-up to the
[fixed-bath benchmark](RES001_TWO_MODE_THERMAL_ORDERING_V1_REPORT_2026-11-27.md).
Scope is the ordinary control family in the benchmark units. The exchange
operator, physical driven state and cosmological matching remain open.

## Probe and exact discriminator

Let \(q=(q_1,q_2)\) be the same two real phase coordinates as in the
benchmark. Apply external generalized forces conjugate to \(q_1,q_2\),
one at a time, and read both mean displacements. Use \(e^{-i\omega t}\),
the same signed source conventions in both experiments, and the stationary
response after transients. Let \(S_{12}=S_{21}=1\), \(J_{12}=-J_{21}=1\),
and let both matrices have zero diagonal. An ordinary control family is
\[
 (I+\mu S)\ddot q+(\gamma I-gJ)\dot q+(k I+\lambda S)q=f+\eta ,
\]
where \(\eta\) is zero-mean additive noise independent of the applied probe.
Here \(\lambda\) is a symmetric potential mixing coefficient, \(\mu\) a
symmetric inertia mixing coefficient, and \(g\) a gyroscopic rate.
The units in the unit-inertia chart are time\(^{-2}\) for \(k,\lambda\),
time\(^{-1}\) for \(\gamma,g,\omega\), and dimensionless for \(\mu\).
Take \(\gamma>0\), \(k>|\lambda|\) and \(|\mu|<1\). These conditions give
positive stiffness and inertia and dissipative mechanical energy balance.
The mixed-inertia control is an ordinary mechanical control, whose
dictionary is distinct from the mass-current observable of a superfluid.

Write \(\widehat{\langle q\rangle}=\chi(\omega)\hat f\),
where \(D=\chi^{-1}\) for the full, resolved response matrix. Substitution
gives
\[
 D=(k-\omega^2-i\gamma\omega)I
       +(\lambda-\mu\omega^2)S+i\omega gJ.
\]
Thus
\[
 \frac{D_{12}+D_{21}}2=\lambda-\mu\omega^2,\qquad
 \frac{D_{12}-D_{21}}2=i\omega g .
\]
With these source/observable conventions, the potential term is
frequency independent in inverse response, the inertia term is even and
quadratic, and the gyro term is antisymmetric under exchange of the
channels and imaginary and odd in real frequency. They need not have
these simple scalings in \(\chi\) itself because of its denominator.
Reversing the gyroscopic bias transposes \(D\). At the benchmark
\(k=4,\gamma=g=1,\lambda=\mu=0\), both static cross susceptibilities are
zero, while \(\chi_{12}(1)=(6-7i)/85=-\chi_{21}(1)\).
The benchmark's stationary momentum cross-covariance is nevertheless
\(-1/4\). Additive noise can change the covariance without changing this
mean response when the entire deterministic operator is held fixed.

Exact symbolic checks verified the two parts of \(D\), the static limit,
bias reversal and \(p^\mathsf TJp=0\). Solving the original first-order
harmonic equations at the benchmark frequency \(\omega=1\) confirmed the
two probe columns independently of the second-order elimination.

## Use in the candidate test

Freeze the physically conjugate sources, observables, probe frequencies,
signs, drive and units on a candidate background. Match diagonal response,
mode energy and work using independent information. Keep both cross
entries out of that matching. Compare the complex measured response
directly and use the symmetric and antisymmetric parts of its inverse
where the matrix can be inverted with controlled error.
The parity and scaling checks above distinguish members of the stated
ordinary control family. A more general ordinary model with coupled damping,
memory, or further modes can contribute other frequency-dependent terms.
Include applicable alternatives and the heat/entropy ledger before
interpreting a residual. A new candidate with different observables,
such as mass currents, requires the corresponding source and response
dictionary in both arms of the comparison.

The [R4C1 portal](RES001_R4C1_ACTION_FREEZE_2026-09-25.md) supplies
an amplitude–reservoir potential term. Its constrained response should
be compared first with the ordinary potential control. The earlier
[matched preparation](RES001_A16_MATCHED_RESERVOIR_V1_REPORT_2026-11-16.md)
matched frame velocity while leaving the reconstructed matter-current
flux unequal. Future response isolation must check that flux and the
other independent preparation data. An entrainment or nonthermal test
requires its own specified operator and state. These controls supply no
map from \(g\), \(\lambda\), or \(\mu\) to cosmological \(V\).
[MAT-001](../MAT-001/MAT001_NEXT_STAGE_INPUT_SCREEN_V1_2026-10-27.md)
remains BLOCKED. Review DEFERRED. physics_pass=false. gate_effect=NONE.
