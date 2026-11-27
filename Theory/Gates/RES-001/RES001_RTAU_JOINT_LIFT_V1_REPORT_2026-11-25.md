# A09.2 necessary joint trace/clock reconstruction

25 November 2026. Necessary reconstruction component COMPLETE_SCOPED;
actual ordinary lift, joint inverse and full cross block OPEN.
R-tau UNADOPTED; unchanged action; review DEFERRED;
Rule9_cleared=false; physics_pass=false; gate_effect=NONE.

## Result and coverage

The general-planar auxiliary constraint couples the Schur-trace metric
direction to the clock response. Fixing the fast auxiliary perturbation does
not generally permit fixing the clock perturbation as well. The clock response
must also enter the current equation. This identifies the joint Schur inverse
that remains to be controlled before assembling the requested reduced
ordinary-to-quartic pairing. It does not establish that inverse or a new
physical chart, and does not invalidate the earlier fixed-clock inverse in
its stated scope.

This calculation reuses the actual current coefficient arrays and momentum
reconstruction from the [current owner](RES001_RTAU_PLANAR_CURRENT_OPERATOR_V2_REPORT_2026-11-19.md).
New executable coverage is generic auxiliary variation, periodic inversion,
an off-shell metric example and finite-dimensional block algebra. The separate
audit implements full-metric variation and real-trigonometric integration.
Neither executable independently rederives every current coefficient from the
full action or admits a physical perturbation. Both are same-assistant local
checks, not external scientific review. No omission in an earlier completed
physical calculation is inferred.

## Exact auxiliary coupling

Use the existing spatial gauge, a normalized periodic coordinate z, D=d/dz,
and coordinate mean brackets. Write

    h = [[G + m m^T/c, m], [m^T, c]],  Dm=Dc=0,
    v=sqrt(c det G),  q_m=(m^T G^-1 m)/c^2,
    kappa=h^{zz}=1/c+q_m,  a=v kappa,
    Delta chi = D(a Dchi)/v.

For the trace direction delta G=G f, with delta m=delta c=0,

    delta v/v=f,  delta kappa=-q_m f,  delta a=(v/c) f.

Consequently the metric-only variation of Delta psi is exactly

    C f = D((v/c) f Dpsi)/v - f Delta psi
        = (Dpsi/c) Df
          - [q_m D^2psi + (Dq_m+q_m Dv/v)Dpsi] f.

Let chi=delta psi and zeta=delta Z. Linearizing Z=-Delta psi gives

    zeta = -Delta chi - C f - R_aux,

where R_aux retains the other metric/modulus/free directions. Thus

    C f + Delta chi = r_aux,  r_aux=-zeta-R_aux.

For an ordinary input column with fast zeta=xi=delta pi_psi=0, the right-hand
side still retains the other sources; setting chi=0 additionally would impose
an extra restriction C f+R_aux=0. It is not an automatic constraint solution.

## Periodic inverse and its range

Assume smooth periodic coefficients with v>=v_min>0 and a>=a_min>0 on
the registered slice. Let P=D^-1(I-mean) be the coordinate-mean-zero primitive.
For Delta chi=r, the necessary and sufficient periodic compatibility is
mean(v r)=0. On that range,

    k_flux = -mean(a^-1 P(v r))/mean(a^-1),
    K_Delta r = P[a^-1(P(v r)+k_flux)],
    chi = chi0 + K_Delta r.

The formula follows by integrating D(a Dchi)=v r once, choosing k_flux so
that Dchi has zero mean, and integrating again. Differentiation recovers the
equation. The remaining kernel is constant because a Dchi is constant and
mean(a^-1)>0. chi0 remains a separate global datum, subject to the actual
ensemble and charge constraints; it is not fixed pointwise. An off-range
projected primitive is not a solution of the original equation.

The exact variable-coefficient fixture uses

    v=1+cos(z)/10,  a^-1=2+cos(z)/7,
    flux=cos(z)+(2/3)sin(z),  r=Dflux/v.

It gives k_flux=-1/28. Omitting that constant leaves nonzero mean Dchi and
breaks periodicity. The forcing 1/v fails weighted compatibility. These
coefficients illustrate the scalar inverse, not an exported R-tau background.

## Coupling into the actual current equation

Retain the current owner's canonical arrays C0,C1,C2,D0,D1, weighted
momentum projector P_A,Omega and transported residual primitive P_rho.
Weights and residual profile are held fixed during a tangent at the chosen
background chart; their evolving drift remains owed in continuation work.
At xi=0, a pure clock configuration source contributes

    delta e_chi = P_A,Omega P_rho(e_z pi_psi Dchi),
    S_chi chi = C0_psi chi + C1_psi Dchi + C2_psi D^2chi
                - Rvel_e dot delta e_chi.

Free momentum means, constraint sources and all other columns remain
separate sources. Compatibility of the full momentum equation still requires

    mean(s f + pi_psi Dchi + other free-source terms)=0,

with s as defined by the current owner, and the transverse mean conditions.
This condition is imposed on the full reconstructed data, not supplied by
the projected solve. In particular the regulator lapse flux contains
F_reg=-b N v Z kappa Dpsi, so C2_psi=-F_Dpsi=b N v Z kappa.
This local coefficient is retained; its nonzero expression alone does not
prove that complete constrained feedback cannot cancel for particular data.

Writing L_trace for the earlier fixed-clock trace operator, the necessary
coupled equations are

    L_trace f + S_chi chi = r_I,
    C f + Delta chi = r_aux.

Only when r_aux-C f satisfies the weighted range condition can one write

    [L_trace - S_chi K_Delta C] f
      = r_I - S_chi K_Delta r_aux - S_chi chi0.

When the individual summands are not separately in the weighted range,
this last notation requires an explicitly declared off-range extension of
K_Delta; only its action on the compatible difference is a physical solve.
All mean/charge conditions remain part of the joint problem. A bound for
L_trace^-1 alone does not bound this new inverse. The finite-matrix control
checks block ordering with noncommuting factors and detects omitted feedback;
its invented matrix entries are not physical operator values.

## Metric control, density map and units

A positive nonconformal off-shell example is

    shear=cos(z)/10,
    G=[[2+3 shear^2,3 shear],[3 shear,3]],
    m=(1/7,0), c=3/2, det h=9,
    q_m=2/441, kappa=296/441,
    f=1, psi=cos(z)/5+sin(2z)/11.

With zero auxiliary source it requires chi=psi/148, up to a constant.
Freezing chi fails the auxiliary tangent equation. The trace datum has
nonzero mean. The example is not claimed to solve the other constraints,
the full background equations or fixed-charge admission.

The physical scalar density remains rho=I/M with M=N v, N=exp(-beta psi):

    delta I=M delta rho + M rho(f-beta chi)

in this trace/clock subproblem. delta I is not the earlier corrected w
coordinate, which also contains the force-energy, Z and momentum terms.
The actual corrected-density dictionary must be composed before naming a
complete ordinary lift or identifying its reduced generator.

In natural units after restoring physical spatial length, take dimensionless
metric, f, v, kappa and N; [D]=1, [psi]=[chi]=d, [beta]=-d,
[Z]=d+2 and [b]=-2d. Then [C f]=[Delta chi]=[r_aux]=d+2;
[C2_psi]=2-d and [C2_psi D^2chi]=4, as for the current density.
Coordinate-normalized fixtures set a length convention and fix no physical
scale or cutoff. No dimensional normalization supplies MAT matching.

## Verification, preservation and remaining work

- [Frozen specification](RES001_RTAU_JOINT_LIFT_V1_SPEC_2026-11-25.md).
- [Main executable](../../../Analysis/MasterTests/rtau_joint_lift_v1.py):
  14/14 checks, 521 pinned sources, byte-identical replay.
  [Receipt](../../../Analysis/MasterTests/outputs/rtau_joint_lift_v1_20261125/receipt.json),
  SHA-256 `a75d3ec3190daaaa1145c0b56cf74aa6392a44f0b4cd9653b17c5548ced4e7b3`.
- [Separate audit](../../../Analysis/MasterTests/audit_rtau_joint_lift_v1.py):
  9/9 checks, 522 pinned sources, byte-identical replay.
  [Receipt](../../../Analysis/MasterTests/outputs/rtau_joint_lift_audit_v1_20261125/receipt.json),
  SHA-256 `be4d1cd617e922e5ea8734a946ef50236c783c26a056cdf20f6d95232cac2d06`.

The runs verify pinned bytes/sidecars and unchanged source mtimes across
calculation; the shared writer contains provenance logic, not calculation
formulas. Exact replay is a computational reproducibility check only.

Next establish the actual joint Schur inverse and its weighted/global range
bounds, and compose the corrected-density input map. Then insert the resulting
ordinary lift into the regulator and other action contributions and compare
the full direct/reduced pairing. Ordinary energy, both reduced cross blocks,
moving reconstruction, full H1 remainder, nonlinear compatible continuation,
physical interactions/window, GR recovery and identifying matching remain OPEN.
No positive-time tube is certified. MAT-001 remains BLOCKED, K_Q NOT_DERIVED,
V NOT_COMPUTED, G1-G6 INCOMPLETE. HYP-T3-CEL-01 remains separately Open;
celestial holography supplied no equation, coefficient or input here.
